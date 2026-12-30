---
description: Resume a paused or interrupted autonomous Spec Kit run after a full drift and authority audit.
---

## User Input

```text
$ARGUMENTS
```

Resume only an existing run. Do not create a new feature when an active run
cannot be identified. `PausedByUser` requires this explicit command;
`speckit.autonomous` must not resume it implicitly.

Before any mutation:

1. Validate `specs/<feature>/autonomous-run-state.json` and reconcile it with
   current branch, feature metadata, Git history, accepted-artifact hashes,
   `tasks.md`, evidence, and owned/unrelated worktree changes.
   If intake review was active at creation, revalidate the accepted review
   result and normalized target hashes. Stale or missing review evidence is
   material drift and blocks resume until a new result is accepted.
2. Re-read constitution, agent guidance, installed preset versions, and current
   feature prerequisites. Compare mandatory correctness, security, permission,
   and evidence-integrity rules in the current preset stack with the accepted
   Plan, Tasks, and checklists. Re-evaluate delivery authority; a recorded
   delivery mode is historical evidence, not current permission.
   Re-resolve every active `model-routing.json`, the selected local runner
   profile, model, reasoning effort, executable, and preflight. Recompute the
   recorded structured result and payload hashes for the last completed routed
   phase. Accept trustworthy completion without repetition only when exit code,
   phase identity, task counts, gates, and both hashes still validate.
3. Classify drift:
   - no drift: continue from `nextExactAction`;
   - non-material governance or preset drift: run the mandatory-rule delta
     audit, then rerun the affected readiness or Analyze gate before
     implementation;
   - uncertain in-flight operation or missing/invalid structured phase result:
     set `NeedsRevalidation`, then rerun only the affected validation or task;
   - invalid routing, profile drift, failed preflight, or a changed handoff
     hash: set `Blocked` and do not start the next phase;
   - material conflict, unknown dirty changes, missing checkpoint, or ambiguous
     feature identity: set `Blocked` and stop.
4. Preserve accepted Specify, Clarify, Plan, Tasks, and checklist phases unless
   their artifacts actually drifted or the delta audit finds a current
   mandatory rule that applies to the accepted scope but has no executable task
   or acceptance check. In that case, amend only the affected Plan, Tasks, or
   checklist entries in place, preserve scope and prior decisions, and rerun
   Analyze. Do not regenerate phases wholesale. New efficiency preferences are
   retrospective input and do not rewrite accepted artifacts automatically.
   Task checkboxes, evidence, and Git history take precedence over a stale state
   index.
5. Record the preset versions compared, applicable mandatory deltas, amendments
   or explicit no-delta result, and rerun gates in the run evidence.
6. Set `status` to `Active`, clear the stop fields, retain
   `authorityRevalidationRequired` until current authority is proven, validate
   the updated state, and continue under `speckit.autonomous` convergence rules.
   Resume a routed phase in a new process; never change models inside a surviving
   process from the interrupted phase.

Finish with reconstructed state, drift disposition, current authority, resumed
action, and any gate that was deliberately rerun. Never start the next feature
implicitly.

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
