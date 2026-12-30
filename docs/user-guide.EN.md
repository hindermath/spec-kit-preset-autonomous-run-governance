# Autonomous Run Governance – User guide

<!-- current-package: 0.7.0 -->

[Deutsch](user-guide.md) · [English overview](../README.EN.md) · [Technical reference](../README.md)

**v0.7.0** · [Release](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/releases/tag/v0.7.0) · [Version notes v0.7.0](release-0.7.0-validation.md) · [Earlier record v0.4.6](release-0.4.6-validation.md)

[Start](#start) · [Example](#example) · [Terms](#terms) · [Roles](#routing) · [Troubleshooting](#help) · [Sources](#references)

<a id="start"></a>

## First steps

Follow one workflow from planning to handoff.

For first-year apprentices and above in all four IHK IT occupations. No Spec Kit experience is needed. A preset adds templates or rules to your project.

For IT specialists (application development, systems integration, data and process analysis, digital networking), IT systems electronics technicians, IT systems management trainees and digitalisation management trainees.

Open the root of your initialized Spec Kit project, the folder containing `.specify`. Check the path with `Get-Location` in PowerShell 7 or `pwd` in Bash.

Check the installation with these two terminal commands first. If the preset is missing, see [installation](../README.EN.md).

~~~text
specify preset info autonomous-run-governance
specify preset resolve autonomous-runbook-template
~~~

Expect `info` to show `autonomous-run-governance` at v0.7.0. `resolve` shows which source provides the template. Check that source before use. If it differs, check the project profile first.

<a id="example"></a>

## Worked example

Import tests are complete, but the guide omits the error case. Check the next permitted step. Once approved, add the example and compare it with the actual output.

Name the accepted intake, delivery mode, local profiles and outstanding human checks.

Example for your AI assistant chat. Replace sample paths and use only approved data.

~~~text
$speckit-autonomous-status — inspect the existing run and explain the next authorized action only. Do not start, resume or merge.
~~~

**Check the result**

Run state, phase, blockers and next action remain traceable. A stored delivery mode is historical evidence, not current authority.

Discuss open questions. Get the required approval before making changes or delivering work.

New runs use state 1.2. For each feature identify affected instructions during planning.
[Review them again against the final changes](documentation-impact.md), including
local work without a commit. Missing or stale evidence blocks completion.
The earlier 0.4.6 and Parallel 0.2.8 combination is historical.

<a id="terms"></a>

## Terms and evidence

- **Phase:** Bounded part of a feature run with its own inputs and evidence.
- **Exact Head:** The exact reviewed commit, not a later changed branch tip.
- **Handoff:** Bound handoff between phases, not an arbitrary switch inside a running process.

A checksum (hash) helps you detect changes to a file. Keep the original evidence. Where used, `Applicable` means relevant, `N/A` needs a reason and `Open` means unresolved. Record who will follow up and what they should do.

<a id="routing"></a>

## Commands and roles

A role describes the type of task. The table shows the assignments in [model-routing.json](../model-routing.json).

| Command | Role |
|---|---|
| `speckit.specify` | `frontier-reasoning` |
| `speckit.clarify` | `frontier-reasoning` |
| `speckit.checklist` | `frontier-reasoning` |
| `speckit.plan` | `frontier-reasoning` |
| `speckit.tasks` | `frontier-reasoning` |
| `speckit.analyze` | `frontier-reasoning` |
| `speckit.implement` | `long-running-implementation` |
| `speckit.autonomous` | `frontier-reasoning` |
| `speckit.autonomous-retrospective` | `coding-review` |
| `speckit.autonomous-status` | `fast-mechanical` |
| `speckit.autonomous-stop` | `script-only` |
| `speckit.autonomous-resume` | `frontier-reasoning` |

`script-only` means a script handles the task without a model. Installation leaves the model unchanged. Where roles overlap, the autonomous workflow uses the strongest required role. Priority orders templates. Even an access check can use quota and needs separate approval.

<a id="help"></a>

## Troubleshooting

Stop for missing profiles, review drift or missing delivery authority. A blocked run does not justify bypass or an alternative model choice.

If a command is missing, compare the installed version with the package details. Ask your mentor if unsure. Keep the checks enabled.

The goals are clear language at CEFR B2 and the applicable WCAG 2.2 AA criteria. Check keyboard navigation and screen reader output. List any tests you could not perform.

<a id="references"></a>

## Sources and templates

- [`autonomous-runbook-template`](../templates/autonomous-runbook-template.md)
- [`autonomous-run-evidence-template`](../templates/autonomous-run-evidence-template.md)
- [`autonomous-run-state-template`](../templates/autonomous-run-state-template.json)
- [`autonomous-runner-profiles-template`](../templates/autonomous-runner-profiles-template.json)
- [`autonomous-run-gate-requirements-template`](../templates/autonomous-run-gate-requirements-template.json)
- [`autonomous-run-gate-evidence-template`](../templates/autonomous-run-gate-evidence-template.json)
- [`autonomous-phase-result-template`](../templates/autonomous-phase-result-template.json)
- [`autonomous-run-retrospective-template`](../templates/autonomous-run-retrospective-template.md)
- [`autonomous-run-readiness-checklist-template`](../templates/autonomous-run-readiness-checklist-template.md)
- [`autonomous-run-field-validation-summary`](../templates/field-validation-summary.md)

These names identify available starters; they are not an instruction to create every file. Reuse existing suitable evidence. JSON field names remain technical identifiers, not translated keys.

- [Manifest and prerequisites](../preset.yml)
- [Stable command-role contract](../model-routing.json)
- [Documentation scope, review and test limits](documentation-closeout.md)

## Handoff and resume from 0.5.0

1. Bind request, repository, feature, input snapshot, actual tool and attempt.
   Only one worker may write to a worktree. A local read-only profile may
   select `resultTransport: StdoutJson` to return exactly one JSON object.
   A phase with `payloadTransport: InlineText` includes `payloadText` with
   normalized `payloadSha256`. Example `expectedPayloadPath` is
   `.specify/runtime/autonomous-routing/{runId}/{phaseId}.{attemptId}.payload.txt`.
   The runner saves it for independent postflight without granting the
   reviewer additional write permissions.
2. Keep external originals. Atomically bind only the validated result file
   under the local run directory. State 1.1 and result 1.0 stay compatible.
   New attempts also bind final `resultRawSha256` and `payloadRawSha256`.
   `resultSha256` and `payloadSha256` use UTF-8 without BOM and LF.
   Stop on missing or changed bytes. Preserve interrupted attempts and
   repeat affected checks only under a new attempt ID.
3. Declare `expectedCaseIds` before running each mandatory test gate.
   Record `caseExecution` with `started`, `exitCode`, `executedCaseIds`,
   `skippedCaseIds` and `failedCaseIds`. Require a launched process,
   exit 0, a complete unique inventory and empty skip and failure lists.
   Other gate types can omit both fields.
4. `Completed` is technical completion. Stop for personal handoff only
   when explicitly required and only at the agreed scope boundary.
   Present the usable product and current report. The separate decision
   must come from the designated person. Repeat affected checks and obtain
   a new decision on changes. Publication and deletion require separate
   requests. Record predecessor, content and digest for each series step.

## Optional feature gate

When the trusted project profile enables `security-scan-governance`, run
`speckit.security-scan-status` before implementation. Stop if the preset is
missing. After functional tests for every feature, including
`LocalImplementation`, request the current subject via `speckit.security-scan`.
Declare `speckit.security-scan-review` as a required gate with command tokens
`Test-FeatureEvidence` and `review`. Only a current `Pass` permits completion
and dependent handoff. Store the immutable review outside the subject and
reference it through `handoffPath` and `handoffSha256`. On resume check
predecessor, digest, expiry and starting state. Reassess the combined PR
head after changes and before merge. No admin bypass for technical findings.
Existing rules remain unchanged without this profile.
