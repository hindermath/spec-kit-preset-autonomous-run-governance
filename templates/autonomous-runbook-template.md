# Autonomous Spec Kit Runbook

## Authority

| Mode | Authorized outcome | Forbidden without new authority |
|---|---|---|
| `LocalImplementation` | Local artifacts, implementation, and validation | Commit, push, PR, merge, provider changes |
| `PublishPR` | Local outcome plus commit, push, and PR work | Merge, bypass, provider administration |
| `MergeAndSync` | Publish, converge reviews/checks, policy-compliant merge, cleanup, local sync | Undelegated bypass, destructive provider actions, next feature |

Default: `LocalImplementation`.

## Preflight

- clean or explicitly owned working tree
- current feature identity and accepted artifacts
- constitution and agent guidance
- installed preset stack and repository prerequisites
- complete feature checklists
- explicit delivery mode and hard stop conditions
- validated feature-local autonomous-run state and safe stop boundary
- complete command-role catalog and exactly one validated local runner profile
  for every routed phase

## Stage Order

1. Specify
2. Clarify to convergence
3. requirements and feature checklists
4. Plan
5. plan review and remediation
6. Tasks
7. Analyze and remediation to convergence
8. Implement and task-state updates
9. triggered local validation and evidence completion
10. authorized delivery closeout
11. retrospective and portable handoff

At every routed boundary, resolve the strongest role across active presets.
Finish the current process, persist its profile/model/effort metadata and
SHA-256 result, then start a new process for the dependent phase. Missing or
ambiguous configuration fails closed. `script-only` work runs directly.

The word `Deliver` may appear as a generated skill heading, but it is not a
machine-state stage. Persist `Publish` while publishing, `Review` while
converging provider checks and review threads, and `MergeAndSync` during the
authorized merge and default-branch synchronization.

## Convergence

- Clarify: no answer would materially alter plan, tasks, validation, acceptance,
  or scope.
- Checklists: every item passes or has an accepted disposition.
- Analyze: no Critical/High issue; every Medium is fixed or accepted with owner.
- Implement: every task is complete or conditionally evidenced.
- Remote: required checks pass and no actionable thread remains.

## Proof and Validation

Validate the explicit delivery set read-only before staging. Name each intended
untracked path; never infer unrelated files as delivery. Require a structured
phase result before `Completed`. Generate schema-2.0 `PreMerge` evidence for the
exact reviewed head and a separate `PostMerge` snapshot that binds its hash.
If immutable historical whitespace must be retained, record current explicit
authority and pass only its exact intended path plus unchanged raw SHA-256.

Create evidence before implementation. Deliver one representative vertical
slice with failing and green proof. Group negative cases only when each
expected failure and ownership boundary remains visible.

Use repository-defined validation. Pass the repository root explicitly to
helpers. A successful result needs the expected exit status, required output,
and no fatal structured/error-channel signal. When a mutable token is required,
one transition covers exactly one invocation.

Do not classify a Markdown, status, schema, or evidence change as test-free
from its file type alone. Search the repository for executable validators that
read changed paths, markers, schemas, or state values. Update and run every
affected validator before recording a skipped executable gate.

Before an authorized commit, stage only the intended candidate and run the
delivery-set validator with `--staged`/`-Staged`, naming every staged path and
repeating each approved path/hash allowance. This closes the untracked-file gap
without absorbing unrelated work and binds historical bytes in the index. In
`LocalImplementation`, use a temporary index and restore the prior index state.

## Delivery and Closeout

Unavailable reviewers remain missing. Equivalent push and review-event checks
may be classified as duplicate noise; do not cancel without an explicit safe
concurrency contract.

Map every acceptance-specific gate to the workflow, job, runner or platform,
and command that executed it. Green status and platform-shaped names are not
evidence for commands the job did not run. Missing required scope blocks merge;
a permission or ruleset bypass cannot supply technical proof.

Before implementation, create a reviewed gate-requirements JSON artifact from
the installed template. Use stable gate IDs and declare Applicable gates with
required command tokens plus any runner or platform tokens. `N/A` gates require
a rationale and re-evaluation trigger.

After final checks, inspect workflow definitions or job logs and create the
provider-neutral evidence JSON in a temporary location. Hash the accepted
requirements, bind every row to the full current reviewed head, and run the
installed validator through `bash <validator.sh>` or
`pwsh -NoProfile -File <validator.ps1>`. Preset installation may not preserve
executable mode bits. Exactly one Primary row is required per gate; explicitly
linked Supplemental rows are allowed. Missing, stale,
contradictory, empty, or token-mismatched evidence blocks merge.

Do not commit the temporary exact-head evidence before merge: that commit would
create a different head and invalidate its own claim. Record the immutable run
and validator result through the causal-closeout boundary when a durable
post-delivery record is required.

Use one pre-named causal closeout only when committing current-head facts would
invalidate them or when facts exist only after merge. Keep it evidence-only and
single-commit-capable. Do not require the closeout to write its own provider URL,
reviewed result, or merge fact into itself.

## Resume

Persist `specs/<feature>/autonomous-run-state.json` at logical phase boundaries,
graceful stops, hard gates, and completion. The state index records task and
accepted-artifact hashes, checkpoint commit, last passing gate, last operation,
next exact action, routed phase dependencies, runner metadata, preflight, and
result hashes. Tasks, evidence, and Git remain authoritative.

Use `speckit.autonomous-status` for a read-only inspection. A deliberate stop
uses `speckit.autonomous-stop`, records `PausedByUser`, preserves all work, and
performs no implicit commit or remote action. It takes effect at the next safe
agent or command boundary; it is not an atomic process-manager kill.

Use `speckit.autonomous-resume` for `PausedByUser`. After an unexpected
interruption, `speckit.autonomous` may continue only after reconciling state,
Git, feature metadata, accepted-artifact hashes, tasks, evidence, governance,
current authority, and any operation marked `NeedsRevalidation`. Do not
regenerate accepted phases unless drift is proven.

When installed preset or governance versions changed, compare their current
mandatory correctness, security, permission, and evidence-integrity rules with
the accepted Plan, Tasks, and checklists. If an applicable rule is missing,
amend only those affected entries in place and rerun readiness plus Analyze
before implementation. Preserve accepted scope and decisions; a new efficiency
preference is retrospective input, not authority for retroactive task churn.
Record the compared versions and delta disposition in evidence. Material
conflict, unknown dirty changes, or ambiguous feature identity sets `Blocked`
and stops.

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

DE: Genau einen ausdrücklich beauftragten Feature-Lauf kontrolliert durch seine Phasen führen. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Guide one explicitly authorized feature run through controlled phases. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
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
