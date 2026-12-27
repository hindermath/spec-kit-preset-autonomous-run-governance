"""Cross-platform, local handoff checks. No model or network access."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('core', Path(__file__).parents[1] / 'scripts/autonomous-evidence-core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


class HandoffTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name).resolve() / 'project'
        self.payload = self.repo / '.specify/runtime/autonomous-routing/run/phase.attempt.payload.txt'
        self.payload.parent.mkdir(parents=True)
        self.source = self.repo.parent / 'phase.attempt.result.json'
        self.dest = self.payload.with_name(self.source.name)
        self.args = argparse.Namespace(repo=str(self.repo), result=str(self.source), phase_id='phase',
            attempt_id='attempt', expected_tasks=1, expected_payload=self.payload.relative_to(self.repo).as_posix(),
            gate_exit_code=0, exit_code=0, task_manifest='', publish_result=self.dest.relative_to(self.repo).as_posix())
        self.data = dict(schemaVersion='1.0', phaseId='phase', attemptId='attempt', expectedTasks=1,
            completedTasks=1, gatesSatisfied=True, outcome='Completed', payloadPath=self.args.expected_payload,
            payloadText='evidence\n', payloadSha256=hashlib.sha256(b'evidence\n').hexdigest())
        self.source.write_bytes(json.dumps(self.data).encode() + b'\r\n')

    def test_completed_transport_and_interrupted_retry(self):
        original = self.source.read_bytes()
        core.host_payload(self.args)
        self.assertEqual(self.payload.read_bytes(), b'evidence\n')
        with patch.object(core.os, 'link' if core.os.name == 'posix' else 'rename', side_effect=OSError):
            with self.assertRaises(OSError):
                core.phase_command(self.args)
        self.assertFalse(self.dest.exists())
        self.assertEqual(self.source.read_bytes(), original)
        result = json.loads(core.phase_command(self.args))
        self.assertEqual(self.dest.read_bytes(), original)
        self.assertEqual(result['rawSha256'], hashlib.sha256(original).hexdigest())
        self.assertNotEqual(result['rawSha256'], result['normalizedSha256'])
        self.dest.write_bytes(original + b' ')
        with self.assertRaises(core.EvidenceError):
            core.phase_command(self.args)

    def test_no_copy_for_bad_input(self):
        for changed in [dict(attemptId='wrong'), dict(payloadText='changed'), dict(phaseId='other'),
                        dict(outcome='Blocked'), dict(gatesSatisfied=False)]:
            self.source.write_text(json.dumps({**self.data, **changed}))
            with self.assertRaises(core.EvidenceError):
                core.host_payload(self.args)
            self.assertFalse(self.payload.exists())
            self.assertFalse(self.dest.exists())

    def test_installed_handoff_command_path(self):
        # A bare scripts/ prefix is rewritten by Spec Kit to the core directory.
        root = Path(__file__).parents[1]
        installed = ".specify/presets/autonomous-run-governance/"
        for source in ("commands/speckit.autonomous.md", "commands/speckit.autonomous-resume.md",
                       "templates/autonomous-runbook-template.md"):
            with self.subTest(source=source):
                lines = (root / source).read_text(encoding="utf-8").splitlines()
                calls = [line.split()[1] for line in lines if "autonomous-evidence-core.py handoff " in line]
                self.assertEqual(calls, [installed + "scripts/autonomous-evidence-core.py"])
                self.assertTrue((root / calls[0][len(installed):]).is_file())

    def test_confined_paths(self):
        for invalid in ("../outside", "D:drive", "folder/file", "..", ""):
            with self.assertRaises(core.EvidenceError):
                core.confined_file(self.repo, invalid)
        if core.os.name == "posix":
            self.dest.symlink_to(self.source)
            with self.assertRaises(core.EvidenceError):
                core.checked_copy(self.repo, self.args.publish_result, self.source.read_bytes())

    def test_required_cases(self):
        good = dict(started=True, exitCode=0, executedCaseIds=['one', 'two'], skippedCaseIds=[], failedCaseIds=[])
        core.check_cases(['one', 'two'], good)
        for change in [dict(started=False), dict(exitCode=1), dict(exitCode=False), dict(executedCaseIds=[]),
                       dict(executedCaseIds=['one', 'one']), dict(executedCaseIds=['one']),
                       dict(failedCaseIds=['one']), dict(skippedCaseIds=['two']), dict(skippedCaseIds=None)]:
            with self.assertRaises(core.EvidenceError):
                core.check_cases(['one', 'two'], {**good, **change})
        for wanted in [[], ['one', 'one'], ['one', 'two', 'three']]:
            with self.assertRaises(core.EvidenceError):
                core.check_cases(wanted, good)

    def test_handoff_requires_current_report_and_product(self):
        self.payload.write_bytes(b'current')
        decision = dict(runId='run', featurePath='specs/example', scope='series', decision='Accepted',
                        reportSha256=hashlib.sha256(self.source.read_bytes()).hexdigest(),
                        productSha256=hashlib.sha256(self.payload.read_bytes()).hexdigest())
        args = argparse.Namespace(run_id='run', feature_path='specs/example', scope='series',
                                  report=self.source, product=self.payload, decision=self.repo/'decision.json')
        args.decision.write_text(json.dumps(decision))
        core.handoff_command(args)
        for file in [self.source, self.payload]:
            good = file.read_bytes()
            file.write_bytes(good + b'\r\n')
            with self.assertRaises(core.EvidenceError):
                core.handoff_command(args)
            file.write_bytes(good)
        args.scope = 'other'
        with self.assertRaises(core.EvidenceError):
            core.handoff_command(args)
