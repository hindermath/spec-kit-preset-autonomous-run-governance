# Dokumentation je Feature / Documentation for each feature

[Handbuch / Manual](README.md) · [Vorlage / Template](../templates/autonomous-documentation-impact-template.json) · [Laufzustand / Run state](../templates/autonomous-run-state-template.json)

## Deutsch

Bei jedem neuen autonomen Feature prüfst du die Dokumentation zweimal.
Die erste Prüfung liefert Aufgaben. Die zweite belegt, ob die Anleitung
zum fertigen Produkt passt. Das gilt auch lokal ohne Commit. Ein Prüfergebnis
erteilt keine Lieferfreigabe. Der optionale Security Scan bleibt unabhängig.

1. Sichere vor der ersten Änderung die vollständige Ausgabe von
   `git rev-parse HEAD` außerhalb der veränderbaren Laufdateien. Verwende
   einen abgegrenzten Arbeitsbaum. Setze im Zustand 1.2
   `documentationImpact.baseCommit` auf diesen Wert. Beginne mit `Pending`
   und `sha256: N/A`. Die Kennung darf bei einer Fortsetzung nicht mit
   dem inzwischen aktuellen Commit überschrieben werden.
2. Folge ab Specify den Verweisen vom Einstieg zu Anleitungen, Beispielen,
   Übersetzungen, Vorlagen und generierten Ausgaben. Kläre widersprüchliche
   Angaben in Clarify. Lege vor PlanReview in `documentationImpact` den
   Status `Planned`, das Prüfergebnis `planningReview` und die Liste der
   gelesenen Pfade `reviewedDocuments` ab. Plane für jede betroffene Datei
   eine Aufgabe mit Prüfmethode. Prüfe bei Analyze die Vollständigkeit.
3. Aktualisiere die betroffenen Dokumente im selben Schritt wie die Funktion.
   Prüfe beide Sprachen, Verweise, Beispiele und textbasierte Bedienung erneut.
   Schreibe `specs/<feature>/documentation-impact.json` anhand der Vorlage.
   Setze `feature` auf den Ordnernamen unter `specs`. Ersetze sämtliche
   Beispieldaten. Halte in `finalReview` die tatsächliche Abweichung vom
   Plan fest. Erfasse in `validationResults` erfolgreich ausgeführte
   Prüfungen mit dem Präfix `PASS`. Fehlende oder fehlgeschlagene
   Pflichtprüfungen sperren den Abschluss.
4. Übernimm aus `documentation-diff` die sortierten Pfade `changedPaths`
   und die Prüfsumme `changeSetSha256`. Die Prüfsumme bindet die Dateiinhalte
   vor und nach der Änderung. Berechne über die fertige JSON-Datei die
   SHA-256-Prüfsumme der unveränderten Bytes als kleine Hexadezimalzeichen.
   Setze `documentationImpact.sha256` darauf und `status` auf `Verified`.
   Validiere den Zustand mit dem unabhängigen Ausgangscommit.
5. Status liest nur. Bei fehlenden oder veralteten Belegen `Blocked` melden.
   Vor Wiederaufnahme, Lieferung und `Completed` erneut prüfen. Bei Abweichungen
   die betroffenen Aufgaben und Prüfungen wiederholen. Keine alte Entscheidung
   allein durch Austauschen einer Prüfsumme bestätigen.

## English

Review documentation twice for every new autonomous feature. The first review
creates tasks. The second checks the instructions against the finished product.
This includes local work without a commit. Verification grants no delivery
authority. Optional security scanning remains independent.

1. Before editing, retain the full output of `git rev-parse HEAD` independently
   of mutable run files. Use an isolated worktree. In state 1.2 set
   `documentationImpact.baseCommit` to that value. Start with `Pending` and
   `sha256: N/A`. Never replace the starting commit with the current one on resume.
2. From Specify follow references from entry points to guides, examples,
   translations, templates and generated output. Resolve conflicts in Clarify.
   Before PlanReview set `documentationImpact.status` to `Planned` and record
   `planningReview` and the list of paths read in `reviewedDocuments`.
   Create a task and verification method per affected file. Check coverage in Analyze.
3. Update affected documents alongside the feature. Retest both languages,
   links, examples and text-based interaction. Use the template to create
   `specs/<feature>/documentation-impact.json`. Set `feature` to the directory
   name under `specs`. Replace all examples. Record deviations from the plan
   in `finalReview`. In `validationResults` list successful checks starting with
   `PASS`. Missing or failed mandatory checks block completion.
4. Copy the sorted `changedPaths` and `changeSetSha256` from `documentation-diff`.
   This digest binds each file before and after the change. Set
   `documentationImpact.sha256` to the lowercase SHA-256 digest of the final
   JSON file's raw bytes. Set `status` to `Verified`. Validate the state
   against the independently saved start commit.
5. Status only reads. Report `Blocked` for missing or stale evidence. Revalidate
   before resume, delivery and `Completed`. Repeat affected tasks and checks
   on drift. Replacing a digest alone cannot renew an old decision.

## Entscheidung je Änderung / One decision per change

Mehrere Einträge benötigen je eine eindeutige `changeId` und eigene
`changedPaths`. Zusammen müssen sie alle geänderten Pfade abdecken.
Prüfe alle Sprachpartner. `reviewedDocuments` enthält auch betroffene
und gelöschte Dokumente. Die fachliche Richtigkeit muss ein Mensch prüfen.

Multiple entries need individual `changeId` values and `changedPaths` lists.
Together they must cover every changed path. Review every language partner.
Include affected and deleted documents in `reviewedDocuments`. A person
must assess semantic accuracy.

| Entscheidung / Decision | Deutsch | English |
|---|---|---|
| `UpdateRequired` | Alle betroffenen Dateien im selben Diff aktualisieren. `affectedDocuments` und `documents` stimmen überein. | Update every affected file in the same diff. Match `affectedDocuments` to `documents`. |
| `NoUpdateRequired` | Geprüfte Pfade und Begründung angeben. Beide Änderungslisten bleiben leer. | Identify reviewed paths and explain why they remain accurate. Both update lists stay empty. |
| `GeneratedUpdate` | Quelle ändern, Generator ausführen und in `generatedSource` Quelle (`path`), Befehl (`renderer`) und Rohprüfsummen je Ausgabepfad (`outputs`) festhalten. | Change the source and run the generator. Record `path`, `renderer` and raw digests by output path in `generatedSource.outputs`. |
| `FollowUp` | Nur außerhalb des Umfangs. Grund, Verantwortung, Risiko, Frist, Auslöser und Belege nennen. Für Nutzung, Sicherheit und inkompatible Änderungen ausdrückliche Risikoannahme belegen. | Only outside scope. Record `scopeReason`, owner, risk, `dueDate`, trigger and evidence. Usage, security and breaking changes require explicit `acceptedRiskEvidence`. |

## Nur lesen / Read only

Voraussetzung sind Git und Python 3. Setze die Variablen für die Zustandsdatei
und den unabhängig gesicherten Commit. Der erste Aufruf liefert das Inventar.
Der zweite prüft nach dem Ausfüllen des Nachweises den Zustand. Ein Fehler
stoppt die Übergabe. Ohne Commit-Parameter nur historische Zustände 1.0/1.1 prüfen.

Git and Python 3 are required. Set the state file and independently retained
commit variables. The first call prints the inventory. After filling in the
review use the second to validate the state. An error stops handoff.
Omit the commit argument only for historical state 1.0/1.1 inspection.

```bash
scripts=.specify/presets/autonomous-run-governance/scripts
python3 -B "$scripts/autonomous-evidence-core.py" documentation-diff --state "$state" --base-commit "$base"
bash "$scripts/validate-autonomous-run-state.sh" --state "$state" --base-commit "$base"
```

```powershell
$Scripts = '.specify/presets/autonomous-run-governance/scripts'
python -B "$Scripts/autonomous-evidence-core.py" documentation-diff --state $State --base-commit $Base
pwsh -NoProfile -File "$Scripts/validate-autonomous-run-state.ps1" -State $State -BaseCommit $Base
```

Der Vergleich umfasst Commits seit Beginn, Änderungen im Git-Index und im
Arbeitsbaum, Löschungen und neue nicht ignorierte Dateien. Ausgenommen sind
nur die aktuelle Zustands- und Nachweisdatei. Bei unterschiedlichen Versionen
derselben vorgemerkten Datei erst den Stand klären. Der Prüfpunkt ersetzt
weder den Test des exakten Index noch die fachliche Prüfung der Inhalte.

The inventory covers commits since the start, index and worktree changes,
deletions and new non-ignored files. Only the current state and review files
are excluded. Resolve differing copies of a staged file first. The review
complements exact-index validation and human assessment of the content.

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
