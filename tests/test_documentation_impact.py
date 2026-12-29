"""Exercise the installed state validators against a real temporary Git worktree."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


class DocumentationImpact(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name).resolve()
        self.git("init", "-q")
        self.git("config", "core.autocrlf", "false")
        (self.repo / "README.md").write_bytes(b"Example")
        (self.repo / "src.txt").write_bytes(b"before")
        self.git("add", ".")
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD")
        (self.repo / "src.txt").write_bytes(b"after")
        self.feature = self.repo / "specs/fixture"
        self.feature.mkdir(parents=True)
        self.state = self.feature / "autonomous-run-state.json"
        self.record = self.feature / "documentation-impact.json"
        self.data = self.template("run-state")
        self.data.update(schemaVersion="1.2", runId=str(uuid.uuid4()), stage="Validate",
                         featurePath="specs/fixture", status="Completed", nextExactAction="N/A",
                         authorityRevalidationRequired=False)
        self.data["closeout"]["finalValidation"] = "Completed"
        self.review = self.template("documentation-impact")
        self.review["changeSetSha256"] = digest(json.dumps(
            [["src.txt", digest(b"before"), digest(b"after")]], separators=(",", ":")).encode())
        self.bind()

    def template(self, name):
        return json.loads((ROOT / f"templates/autonomous-{name}-template.json").read_bytes())

    def bind(self):
        self.record.write_bytes(json.dumps(self.review).encode())
        self.data["documentationImpact"] = dict(baseCommit=self.base, status="Verified",
                                                 sha256=digest(self.record.read_bytes()))

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def validate(self, expected, base=True):
        self.state.write_bytes(json.dumps(self.data).encode())
        script = ROOT / "scripts/validate-autonomous-run-state"
        commands = [["pwsh", "-NoProfile", "-File", str(script) + ".ps1", "-State",
                     str(self.state), "-BaseCommit", self.base]]
        if os.name != "nt":
            commands.append(["bash", str(script) + ".sh", "--state", str(self.state),
                             "--base-commit", self.base])
        before = self.git("status", "--porcelain", "--untracked-files=all")
        for cmd in commands:
            with self.subTest(shell=cmd[0], expected=expected):
                check = subprocess.run(cmd if base else cmd[:-2], cwd=self.repo,
                                       capture_output=True, text=True)
                self.assertEqual(check.returncode == 0, expected, check.stdout + check.stderr)
        self.assertEqual(before, self.git("status", "--porcelain", "--untracked-files=all"))

    def test_completed_and_stale(self):
        self.validate(True)
        self.git("add", "src.txt")
        self.validate(True)
        (self.repo / "src.txt").write_bytes(b"stale")
        self.validate(False)
        (self.repo / "src.txt").write_bytes(b"after")
        extra = self.repo / "untracked.txt"
        extra.write_bytes(b"new")
        self.validate(False)
        extra.unlink()
        (self.repo / "README.md").unlink()
        self.validate(False)

    def test_binding_and_legacy(self):
        self.validate(False, base=False)
        self.record.write_bytes(self.record.read_bytes() + b" ")
        self.validate(False)
        self.bind()
        self.data["documentationImpact"]["baseCommit"] = "0"*40
        self.validate(False)
        self.data.pop("documentationImpact")
        self.validate(False)
        self.data["schemaVersion"] = "1.1"
        self.validate(False)
        self.validate(True, base=False)

    def test_invalid_review(self):
        self.review["feature"] = "other"
        self.bind()
        self.validate(False)
        self.review["feature"] = "fixture"
        self.review["entries"][0]["rationale"] = ""
        self.bind()
        self.validate(False)
        self.record.unlink()
        self.validate(False)

    def test_planning_and_resume(self):
        self.data.update(stage="Plan", status="Active", nextExactAction="Review the plan.")
        self.data["closeout"]["finalValidation"] = "Pending"
        impact = self.data["documentationImpact"]
        impact.update(status="Pending", sha256="N/A")
        self.validate(True)
        self.data["stage"] = "Implement"
        self.validate(False)
        impact.update(status="Planned", planningReview="Review CLI documentation.",
                      reviewedDocuments=["README.md"])
        self.validate(True)
        self.data["stage"] = "Publish"
        self.validate(False)
        self.data["stage"] = "Validate"
        self.data["closeout"]["finalValidation"] = "Completed"
        self.validate(False)
        self.bind()
        self.validate(True)
        (self.repo / "src.txt").write_bytes(b"drift")
        self.validate(False)

    def snapshot(self):
        self.state.write_bytes(json.dumps(self.data).encode())
        result = subprocess.check_output([sys.executable, "-B", ROOT / "scripts/autonomous-evidence-core.py",
            "documentation-diff", "--state", self.state, "--base-commit", self.base], cwd=self.repo)
        return json.loads(result)

    def test_source_reference_is_not_a_second_owner(self):
        for name in ("guide.typ", "guide.pdf"):
            (self.repo / name).write_bytes(b"content")
        self.review.update(self.snapshot())
        original = self.review["entries"][0]
        original.update(decision="UpdateRequired", documents=["guide.typ"],
                        affectedDocuments=["guide.typ"], reviewedDocuments=["guide.typ"])
        generated = dict(original, changeId="CHG002", decision="GeneratedUpdate",
                         documents=["guide.pdf"], affectedDocuments=["guide.pdf"],
                         reviewedDocuments=["guide.typ", "guide.pdf"],
                         generatedSource=dict(path="guide.typ", renderer="test",
                                              outputs={"guide.pdf": digest(b"content")}))
        for entry in (original, generated):
            entry["changedPaths"] = self.review["changedPaths"]
        self.review["entries"].append(generated)
        self.bind()
        self.validate(True)
        self.review["entries"].append(dict(original, changeId="CHG003"))
        self.bind()
        self.validate(False)
        self.review["entries"] = [generated]
        self.bind()
        self.validate(False)
        generated["generatedSource"]["path"] = "guide.pdf"
        self.bind()
        self.validate(False)

    def test_relative_targets_and_ignored_documents(self):
        doc = self.repo / "README.md"
        doc.write_bytes(b"[see][x]\n[x]: <folder/a%20(b).txt>\n[folder](folder/)")
        entry = self.review["entries"][0]
        entry.update(decision="UpdateRequired", documents=["README.md"],
                     affectedDocuments=["README.md"])
        self.review.update(self.snapshot())
        self.bind()
        self.validate(False)
        (self.repo / "folder").mkdir()
        (self.repo / "folder/a (b).txt").write_bytes(b"ok")
        self.review.update(self.snapshot())
        self.bind()
        self.validate(True)
        (self.repo / ".git/info/exclude").write_text("folder/\n")
        self.review.update(self.snapshot())
        self.bind()
        self.validate(False)

    def test_inventory(self):
        report = self.snapshot()
        self.assertEqual(report["changedPaths"], ["src.txt"])
        self.assertEqual(report["changeSetSha256"], self.review["changeSetSha256"])

    def test_committed_documentation_update(self):
        (self.repo / "README.md").write_bytes(b"Updated usage")
        self.git("add", "src.txt", "README.md")
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "-qm", "implementation")
        self.review.update(self.snapshot())
        self.review["entries"][0].update(decision="UpdateRequired", affectedDocuments=["README.md"],
                                         documents=["README.md"], rationale="Usage changed.")
        self.bind()
        self.validate(True)
        self.review["entries"][0]["documents"] = []
        self.bind()
        self.validate(False)

    def test_routing_status(self):
        self.state.write_bytes(json.dumps(self.data).encode())
        command = ["pwsh", "-NoProfile", "-File", ROOT / "scripts/invoke-autonomous-model-phase.ps1",
                   "-Action", "Status", "-State", self.state, "-RoutingRoot", ROOT,
                   "-BaseCommit", self.base]
        status = subprocess.run(command, cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(status.returncode, 0, status.stderr)
        (self.repo / "src.txt").write_bytes(b"changed")
        self.assertNotEqual(subprocess.run(command, cwd=self.repo, capture_output=True).returncode, 0)

    @unittest.skipIf(os.name == "nt", "Symlink creation requires Windows privileges")
    def test_linked_review_rejected(self):
        alternate = self.repo / "review.json"
        self.record.rename(alternate)
        self.record.symlink_to(alternate)
        self.validate(False)
