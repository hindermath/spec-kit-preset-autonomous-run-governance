---
description: Execute a complete Spec Kit feature under explicit delivery authority and convergence gates.
---

## User Input

```text
$ARGUMENTS
```

Use the request, repository constitution, agent guidance, current feature
metadata, and accepted feature artifacts as binding input.

Resolve the project's learner and accessibility policy before Specify. Carry
its declared audience, language order, readability target, first-use
terminology, assumed prior knowledge, and text-first dependency/status/decision
rules through Spec, Plan, Tasks, implementation evidence, documentation, and
retrospective. This preset does not invent a project-specific audience.

Before creating a feature, inspect repository metadata and
`specs/<feature>/autonomous-run-state.json`. A valid `PausedByUser` state MUST
stop this command and direct the user to `speckit.autonomous-resume`. A valid
`Interrupted` state may resume only after the full drift, operation, governance,
and authority audit defined by that command. Never overwrite an active run with
a new feature.

Before branch or feature creation, inspect whether `intake-review-governance`
is installed and repository policy marks intake review as required. If absent
or inactive, record `N/A`; Preset 9 is not a hidden dependency. If active,
require exactly one current result for the binding intake and validate its
normalized SHA-256. Only `Ready` or human-approved
`ReadyWithAcceptedRisks` passes. Missing evidence, drift, ambiguity, open
blocking findings, or unanswered questions stops before Specify. Add the
accepted result and target hashes to `acceptedArtifacts`.

## Authority Gate

Determine exactly one delivery mode from explicit current authority:

- `LocalImplementation`: implement and validate locally; no remote writes.
- `PublishPR`: additionally commit, push, and create or update a pull request.
- `MergeAndSync`: additionally converge remote checks/reviews, merge under the
  repository policy, clean branches, and synchronize local default branch.

Default to `LocalImplementation` when remote authority is absent or ambiguous.
Never infer merge, bypass, cancellation, secret access, or provider-admin
authority from general autonomy.

## Orchestration

1. Preflight repository state, feature identity, governance, prerequisites, and
   checklists. Stop for a material conflict, destructive ambiguity, missing
   required authority, or failed hard gate.
2. Resolve every active preset's `model-routing.json` before semantic work.
   Classify each command by the strongest applicable role and resolve exactly
   one matching local runner profile. Concrete model names belong only to that
   local configuration. Missing or ambiguous profiles, models, reasoning
   effort, executables, or failed preflights set the run to `Blocked`; never
   fall back silently. Execute `script-only` work directly without a model.
3. Execute Specify, repeated Clarify, requirements checklists, Plan,
   plan-review remediation, Tasks, repeated Analyze, Implement, validation, and
   the authorized delivery closeout in dependency order. A routed phase starts
   in a new process only after every dependency phase completed and its result
   plus execution metadata were SHA-256-bound in run state. Never change the
   model inside a running process. Exit code zero is necessary but not
   sufficient: validate the structured phase result, task counts, gates, phase
   identity, and bound payload hash before persisting `Completed`.
4. Converge by outcome, not repetition count. Clarification has no material
   planning ambiguity; checklists pass or carry accepted dispositions; Analyze
   has no Critical/High finding and every Medium is fixed or accepted with an
   owner; implementation tasks are complete or conditionally evidenced.
5. Create evidence before the first implementation edit. Name exact evidence
   paths for remote and delivery tasks. Keep scope, decisions, commands,
   results, skipped triggers, residual risk, permissions, and resume state
   current.
   Create `specs/<feature>/autonomous-run-state.json` from the installed state
   template and update it at logical phase boundaries, graceful stops, hard
   gates, and completion. Validate every persisted transition.
   The generated skill heading `Deliver` is a workflow section, not a valid
   machine-state stage. During remote closeout record `Publish`, `Review`, or
   `MergeAndSync` according to the current operation; never persist `Deliver`.
   Schema `1.2` retains the 1.1 fields and records merge or publication, default-branch synchronization,
   manifest-declared post-merge actions, and final validation separately.
6. Prove one representative vertical slice and its failing/green contract
   before broad repetition. Group negative cases only when every expected
   failure and ownership boundary remains explicit.
7. Serialize shared evidence, version, workflow, statistics, and agent-guidance
   writers. If a mutable validation token is required, one transition covers
   exactly one explicit invocation.
8. Pass repository roots explicitly to validation helpers. A pass needs the
   expected exit status, required output, and a clean structured/error channel.
9. Before classifying a change as documentation- or evidence-only and skipping
   executable tests, search for validators that read the changed paths, markers,
   schemas, or status values. Update and run every affected validator in the
   same change.
10. Validate the explicit intended delivery set read-only before every
   authorized commit. Pass every intended untracked file to
   `validate-autonomous-delivery-set.*`; the validator also covers changed
   tracked files, reports unrelated untracked paths, and proves index/worktree
   immutability. A historical-whitespace allowance requires separate explicit
   authority and binds one exact intended path plus its unchanged raw SHA-256;
   never infer, generalize, or reuse it after content drift. Then stage only
   intended paths and rerun `validate-autonomous-delivery-set.*` with
   `--staged`/`-Staged`, naming every staged path with `--intended`/`-Intended`
   and repeating the same approved allowance. Preserve unrelated work. In
   `LocalImplementation`, use a temporary index and restore the original index
   state.
11. Route out-of-scope findings to named follow-up evidence instead of silently
   expanding the feature.
12. Before implementation, resolve the preset's gate-requirements template and
   declare every acceptance gate in a reviewed feature artifact. Applicable
   gates name required command tokens and any runner or platform tokens; `N/A`
   gates name their rationale and re-evaluation trigger.
13. Before merge, generate a provider-neutral schema-2.0 `PreMerge` snapshot
   for the exact current reviewed head in a temporary location and run the installed validator through
   `bash <validator.sh>` or `pwsh -NoProfile -File <validator.ps1>`; installers
   may not preserve executable mode bits. Every gate needs exactly one Primary row;
   supplemental rows must point to that primary evidence. Missing, stale,
   contradictory, empty, token-mismatched, or premature merge evidence blocks
   merge. Schema-1.0 evidence is accepted only with explicit historical mode
   and never authorizes a new delivery decision.

## Remote Closeout

Remote review converges only when required checks pass and no actionable thread
remains. An unavailable reviewer is missing, never approval. Equivalent push
and review-request check sets may be classified as duplicate noise, but must
not be cancelled without an explicit safe concurrency contract.

Before merge, map every acceptance-specific gate to the workflow, job, runner
or platform, and command that actually executed it. A green aggregate or a
platform-named job proves only its executed scope. Missing required proof
blocks merge and cannot be replaced by a permission or ruleset bypass.

Derive `executedCommand` and `runnerOrPlatform` from the workflow definition or
job log, not from a check, workflow, or job name. The read-only validator checks
the accepted requirements hash, full reviewed head, gate completeness,
Applicable/N/A boundaries, required command and runner tokens, and Primary versus
Supplemental evidence. Its successful exit grants no remote authority.

Keep the `PreMerge` snapshot temporary during the merge decision. Committing it
would create a new head and invalidate its own reviewed-head claim. After merge,
create a separate causal schema-2.0 `PostMerge` snapshot that binds the accepted
PreMerge normalized hash and actual merge commit and adds no product delta.

Use one pre-named causal closeout only when current-head or post-merge facts
cannot be committed without invalidating themselves. Keep it evidence-only and
single-commit-capable; verify its own terminal provider facts externally.
Never create an empty feature, retrospective, or closeout pull request. If no
eligible diff exists, record that no remote delivery action is required.

On unexpected interruption, reconstruct the run from state, Git, tasks, and
evidence. Mark an operation without a trustworthy result `NeedsRevalidation`.
Recheck repository state, feature identity, governance, current authority,
completed tasks, evidence, and the last passing gate. Continue from the next
exact action without regenerating accepted phases unless drift exists. A
deliberate `PausedByUser` state never resumes through this command; it requires
`speckit.autonomous-resume`.

A user stop or pause request has priority over orchestration. Do not start new
work after it. At the next safe boundary, follow `speckit.autonomous-stop`; do
not treat a prompt command as an atomic external-process kill.

Finish with task and artifact counts, validation, skipped conditions, review
state, follow-ups, remote identifiers when authorized, and exact local/remote
synchronization. Set `Completed` only when every applicable schema-1.2 closeout
field is terminal and final validation is `Completed`. Do not start the next
feature implicitly.

## Auftrag und Fortsetzung / Authority and continuation

DE: Binde vor Start und Wiederaufnahme Projekt, Schreibpfade, erlaubte Korrekturen und
lokale Commits, Prüfverfahren, Empfänger, Datenarten, Modelle, Kosten-, Zeit- und
Versuchslimit sowie Stoppgrenze an den Auftrag. Prüfe Modellzugriff, Werkzeuge,
Ausgabeverzeichnis und Berechtigungen im tatsächlichen Ausführungskontext. Fehlende
Befugnisse nur für den betroffenen Schritt anfordern. Bei Stopp keine neue Arbeit beginnen.

Nach jedem Ergebnis zuerst Basis, Eingaben, Abhängigkeiten, Ablaufzeiten und Ergebnis-Hashes
erneut prüfen. Gültige Ergebnisse wiederverwenden. Bei bestandenem Gate den nächsten
zulässigen Schritt im laufenden Auftrag sofort selbst aufrufen. Vor einem neuen Feature
dessen eigene Freigabe und Übergabe prüfen. Bei ausstehender Prüfung den bestehenden Auftrag
bis zur vereinbarten Frist beobachten, keine zweite Ausführung starten.

Trenne Produkt, Umgebung, Steuerung und Berechtigung als Ursachen. Nur vorübergehende,
nachweislich wiederholbare Fehler innerhalb beider Limits mit wachsendem Abstand erneut
versuchen. Ohne Budget kein Versuch. Vorher Nebenwirkungen ausschließen. Bei unbekanntem
Ergebnis abgleichen, bei Änderung nur betroffene Abhängigkeiten neu prüfen. Pro Versuch
Ursache, Dauer, Wartezeit und Ergebnis sichern. Bei ausgeschöpftem Budget mit konkreter
nächster Aktion anhalten.

EN: Before start and resume bind the project, write paths, permitted repairs and local
commits, checks, recipients, data classes, models, cost, deadline, retry budget and stop
boundary to the order. Verify model access, tools, output directory and permissions in the
execution context. Request missing authority only for the affected step. Start no work after
a stop.

After each result recheck base, inputs, dependencies, expiry and result hashes. Reuse valid
results. On a passing gate invoke the next eligible step immediately within the active
order. Check separate feature authority and handoff before a new feature. Monitor an
outstanding review until the agreed deadline without launching a duplicate.

Classify product, environment, controller and authority causes separately. Retry only
transient, demonstrably repeatable operations with increasing delays within both limits. No
budget means no retries. Exclude side effects first. Reconcile unknown outcomes and recheck
affected dependencies on change. Save cause, duration, waiting time and result per attempt.
On exhaustion stop with a precise next action.

## Dokumente vor der Übergabe / Documents before handoff

DE: Vergleiche bei Planung und Abschluss alle Leserwege mit dem Gesamtdiff seit dem
gebundenen Start. Je betroffenem Pfad genau ein Eigentümer in `affectedDocuments`. Ein
Eintrag in `reviewedDocuments` ist nur eine Prüfung. Geänderte Quelle separat als
`UpdateRequired` führen. Für `GeneratedUpdate` nur Ausgaben angeben, die Quelle in
`generatedSource.path` referenzieren. Nach dem Rendern Ausgabe neu lesen, Hash und relative
Ziele prüfen. Fehlende, ignorierte oder doppelt zugeordnete Pflichtdateien sperren die
Übergabe.

Prüfe Beispiele vom dokumentierten Startordner aus mit den ausgelieferten Dateien.
Vergleiche Ergebnis, Fehler, Korrektur und Ende. Protokolliere die beobachteten Werte. Nutze
vor jeder Übergabe dieselbe vertrauenswürdige 1.2-Prüfung wie beim Abschluss. Bei Korrektur
nur betroffene Prüfungen und Abhängigkeiten in einer neuen, separat autorisierten Kopie
unabhängig wiederholen. Originalstatus und Quittungen erhalten. Neue ID mit Vorgänger-ID,
Hash, Basis, Umfang und Anlass verknüpfen.

EN: At planning and closeout check reader paths against the cumulative diff from the bound
base. Assign one owner per affected path in `affectedDocuments`. Listing a file in
`reviewedDocuments` only records inspection. Give each edited source its own
`UpdateRequired` decision. List only outputs under `GeneratedUpdate` and reference the
source in `generatedSource.path`. Reopen rendered files, verify hashes and relative targets.
Missing, ignored or multiply assigned required files block handoff.

Exercise examples from the documented starting directory against shipped files. Record
observed success, error, correction and exit. Before each handoff use the same trusted 1.2
check as at closeout. For corrections independently repeat affected checks and their
dependants in a fresh, separately authorized copy. Preserve the original status and
receipts. Link the new ID to the former ID, digest, base, scope and reason.

## Nutzungshilfe / Reader help

DE: Genau einen ausdrücklich beauftragten Feature-Lauf kontrolliert durch seine Phasen führen. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Guide one explicitly authorized feature run through controlled phases. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Übergabe und Wiederaufnahme ab 0.5.0

1. Binde Auftrag, Repo, Feature, Eingabeprüfung, tatsächliches Werkzeug und
   Versuch an den Lauf. Pro Arbeitsstand darf nur ein Bearbeiter schreiben.
   Für schreibfreie Phasen kann das lokale Profil `resultTransport: StdoutJson`
   wählen. Der Prozess gibt genau ein JSON-Objekt zurück. Mit
   `payloadTransport: InlineText` in der Phase liefert er auch `payloadText`
   mit dem normalisierten SHA-256-Prüfwert `payloadSha256`. Verwende als
   `expectedPayloadPath` etwa
   `.specify/runtime/autonomous-routing/{runId}/{phaseId}.{attemptId}.payload.txt`.
   Der Runner speichert den Text. Die unabhängige Nachprüfung entscheidet,
   ob er verwendbar ist. Keine zusätzlichen Schreibrechte für Prüfer.
2. Externe Ergebnisse bleiben im gewählten Ordner erhalten. Nur die geprüfte
   Ergebnisdatei wird atomar im lokalen Laufverzeichnis gebunden. State 1.1
   und Ergebnis 1.0 bleiben gültig. Neue Versuche binden zusätzlich
   `resultRawSha256` und `payloadRawSha256` nach dem letzten Schreibvorgang.
   `resultSha256` und `payloadSha256` verwenden UTF-8 ohne BOM und LF.
   Bei fehlenden oder veränderten Bytes anhalten. Nach einem Abbruch
   fehlgeschlagene Versuche aufbewahren und nur betroffene Schritte mit
   neuer Versuchskennung erneut prüfen.
3. Definiere für jedes Pflicht-Testgate vorab `expectedCaseIds` im
   Anforderungseintrag. Erfasse in der zugehörigen Nachweiszeile
   `caseExecution` mit `started`, `exitCode`, `executedCaseIds`,
   `skippedCaseIds` und `failedCaseIds`. Nur ein gestarteter Prozess mit
   Code 0, vollständiger eindeutiger Fallmenge und leeren Fehler- und
   Auslassungslisten besteht. Andere Prüfarten können beide Felder weglassen.
4. `Completed` bezeichnet den technischen Abschluss. Nur bei ausdrücklich
   vereinbarter persönlicher Übergabe am Ende des gewählten Umfangs anhalten.
   Lege die bedienbare Fassung und den aktuellen Bericht vor. Die separate
   Entscheidung muss vom zuständigen Menschen stammen. Bei Änderungswunsch
   betroffene Prüfungen und Freigabe wiederholen. Keine Veröffentlichung oder
   Löschung ohne eigenen Auftrag. Für eine Serie je Schritt Vorgänger, Inhalt
   und dessen Prüfsumme getrennt verzeichnen.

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

DE: Vergleiche die vertrauenswürdig übergebene Entscheidung mit den aktuellen
Dateien. Die JSON-Datei enthält `runId`, `scope`, `featurePath`, die Rohwerte
`productSha256` und `reportSha256` sowie `decision` mit dem Wert `Accepted`.
Der Vergleich authentifiziert die Person nicht. Niemals selbst ausfüllen.

EN: Compare the independently supplied decision with the current files.
Its JSON contains `runId`, `scope`, `featurePath`, raw `productSha256` and
`reportSha256`, and `decision` set to `Accepted`. The match does not authenticate
the person. Never generate the decision on their behalf.

```text
python3 .specify/presets/autonomous-run-governance/scripts/autonomous-evidence-core.py handoff --run-id ID --feature-path FEATURE --scope SCOPE --report REPORT --product PRODUCT --decision DECISION
```

## Optionale Feature-Prüfung / Optional feature gate

Falls das vertrauenswürdige Projektprofil `security-scan-governance` aktiviert,
vor der Implementierung `speckit.security-scan-status` aufrufen. Bei fehlendem
Preset anhalten. Nach den Funktionstests jedes Features, auch bei
`LocalImplementation`, den aktuellen Stand über `speckit.security-scan` erfassen.
Den Befehl `speckit.security-scan-review` als Pflichtprüfung mit den Tokens
`Test-FeatureEvidence` und `review` deklarieren. Nur ein aktuelles `Pass`
erlaubt Abschluss und abhängige Übergabe. Ergebnis außerhalb des Prüfumfangs
unveränderlich ablegen und über `handoffPath` und `handoffSha256` referenzieren.
Vor Fortsetzung Vorgänger, Prüfsumme, Gültigkeit und Ausgangsstand prüfen.
Bei Änderungen und vor dem Merge den gemeinsamen PR-Stand neu bewerten.
Kein Admin-Bypass für technische Befunde. Ohne aktiviertes Profil bleiben
bestehende Regeln unverändert.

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

## Pflichtprüfung der Dokumentation / Mandatory documentation review

DE: Für jedes neue Feature, auch `LocalImplementation`, vor der Arbeit den
vollständigen Ausgangscommit unabhängig sichern. Verwende Zustand 1.2 mit
`documentationImpact.baseCommit`, `status: Pending` und `sha256: N/A`.
Prüfe ab Specify Leserwege von README bis zu Beispielen, Vorlagen und
Sprachpartnern. Widersprüche in Clarify klären. Vor PlanReview `Planned` mit
`planningReview` und `reviewedDocuments` erfassen. Lege in Tasks konkrete
Änderungs- und Prüfaufgaben an. Nach der Umsetzung die tatsächlichen Änderungen
erneut prüfen. Pro Änderung genau eine Entscheidung samt Belegen in
`specs/<feature>/documentation-impact.json` nach der installierten Vorlage
`autonomous-documentation-impact-template` erfassen. Bei `Verified` dessen
SHA-256 über die Rohbytes in `documentationImpact.sha256` binden.
Für Status, Wiederaufnahme und vor Lieferung und `Completed` den Zustand
mit dem unabhängig gesicherten Commit wie unten prüfen. Fehlende, veraltete
oder widersprüchliche Belege blockieren. Betroffene Prüfungen erneut durchführen.
Der optionale Security Scan bleibt unabhängig.

EN: For every new feature, including `LocalImplementation`, independently
retain the full starting commit before work. Use state 1.2 with
`documentationImpact.baseCommit`, `status: Pending` and `sha256: N/A`.
From Specify trace reader paths from README to examples, templates and
language partners. Resolve conflicts in Clarify. Before PlanReview record
`Planned` with `planningReview` and `reviewedDocuments`. Add concrete update
and verification tasks. Review the actual final changes again. Record one
decision per change with evidence in `specs/<feature>/documentation-impact.json`
using the installed `autonomous-documentation-impact-template`. For `Verified`
bind its raw SHA-256 in `documentationImpact.sha256`. For status, resume,
before delivery and before `Completed` validate against the independently
retained commit as below. Missing, stale or inconsistent evidence blocks
progress. Repeat affected checks. Optional security scanning stays separate.

```bash
python3 -B .specify/presets/autonomous-run-governance/scripts/autonomous-evidence-core.py documentation-diff --state "$state" --base-commit "$base"
bash .specify/presets/autonomous-run-governance/scripts/validate-autonomous-run-state.sh --state "$state" --base-commit "$base"
```

```powershell
python -B .specify/presets/autonomous-run-governance/scripts/autonomous-evidence-core.py documentation-diff --state $State --base-commit $Base
pwsh -NoProfile -File .specify/presets/autonomous-run-governance/scripts/validate-autonomous-run-state.ps1 -State $State -BaseCommit $Base
```
