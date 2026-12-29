# User guide: autonomous-run-governance

<!-- current-package: 0.7.0 -->

Package identity: **v0.7.0**. [Preparation and publication boundary](release-0.7.0-validation.md). The release page, not this preparation snapshot, proves publication and the external archive hash. Earlier version records below remain historical.

[Release-Abschluss und Verbesserungsprofil / Publication closeout and improvement profile](release-0.4.6-validation.md).

The linked base-package evidence remains historical; this package includes the source corrections as a new version.

[Deutsch](user-guide.md) · [Preset reference](../README.md)

Historical base package **v0.4.6**. Verify the actually published version on the [release page](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/releases). This guide grants no merge, release or project authority.

Contents: [Start](#start) · [Example](#example) · [Terms](#terms) · [Routing](#routing) · [Troubleshooting](#help) · [References](#references)

<a id="start"></a>

## Start and audience

Guide one explicitly authorized feature run through controlled phases.

For apprentices in all four IHK IT occupations: IT specialists (application development, systems integration, data/process analysis, digital networking), IT systems electronics technicians, digitalisation management specialists and IT systems management specialists. Also for developers without specialist governance knowledge. You do not need to edit hashes or invent model IDs to ask for the next step. Ask the maintainer to check technical bindings.

Use an already initialized Spec Kit target repository. Read the prerequisites and installation instructions in the preset reference first; replace example paths. A template is a starter, not completed evidence. Installation adds instructions and files; it does not start a feature or grant approval.

Input: Name the accepted intake, delivery mode, local profiles and outstanding human checks.

<a id="example"></a>

## One complete example

1. Describe the bounded task and existing files. Do not silently widen scope.
2. Use the following example in the agent chat. It is a prompt, not a shell command:

~~~text
$speckit-autonomous-status — inspect the existing run and explain the next authorized action only. Do not start, resume or merge.
~~~

3. Run state, phase, blockers and next action remain traceable. A stored delivery mode is historical evidence, not current authority.
4. Check the result and recorded next action. Changes, repair, feature execution and delivery each need their applicable authority. A passing technical check is not human acceptance.

Read-only installation check in the initialized target repository:

~~~text
specify preset info autonomous-run-governance
specify preset resolve autonomous-runbook-template
~~~

Resolve reports the selected template source; it does not fill in or execute that template.

<a id="terms"></a>

## Terms and evidence

- **Phase:** Bounded part of a feature run with its own inputs and evidence.
- **Exact Head:** The exact reviewed commit, not a later changed branch tip.
- **Handoff:** Bound handoff between phases, not an arbitrary switch inside a running process.

Where the existing contract uses these values: Applicable means relevant, not passed; N/A needs a reason; Open needs the recorded next action and responsible person. This explanation adds no fields to existing schemas. Keep genuine historical evidence; never edit a hash or approval just to make a check pass.

<a id="routing"></a>

## Stable routing and explicit actions

| Command | Declared role |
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

Roles describe tasks, not a model name or quality guarantee. Read the actual model-routing.json contract; generic examples such as coding-review do not override a stronger command requirement. The existing autonomous runner retains the strongest overlapping role, independently of installation priority. Merely installing a role contract does not switch a live chat or configure personal profiles.

A model-free script check and an agent assessment are different activities. Model calls, including model-access preflights, can consume quota even when they are read-only. No probe or provider switch is authorized by this documentation. No new dynamic-routing implementation is included.

New runs use state 1.2. For each feature identify affected instructions during planning.
[Review them again against the final changes](documentation-impact.md), including
local work without a commit. Missing or stale evidence blocks completion.
The earlier 0.4.6 and Parallel 0.2.8 combination is historical.

<a id="help"></a>

## Troubleshooting and safe next action

Stop for missing profiles, review drift or missing delivery authority. A blocked run does not justify bypass or an alternative model choice.

If a command or template is missing, inspect preset info and the manifest below. Check the documented minimum tools and enabled installation. Resolve ambiguity with the maintainer; do not change policy, disable validators or claim an unperformed test. A safety blocker remains a blocker.

This language/accessibility pass targets CEFR B2 and applicable WCAG 2.2 AA. Static tests do not certify that target. Screen-reader, Braille and representative-user tests not actually performed remain unverified.

<a id="references"></a>

## Templates and deeper reference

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
