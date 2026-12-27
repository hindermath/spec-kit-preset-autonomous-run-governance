# Übergaben / Handoffs 0.5.0

<!-- current-package: 0.5.0 -->

DE: Die [Vorbereitung](release-0.5.0-preparation.json) dokumentiert additive
Schnittstellen. Tag, Archivprüfung, Release und Profiländerungen bleiben
separat. Prüfe neue Beispiele erst nach der Veröffentlichung.

EN: The [preparation](release-0.5.0-preparation.json) records additive
interfaces. Tag, archive verification, release and profile changes are
separate. Use new installation examples only after publication.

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

Documentation Impact: UpdateRequired.

DE: Die [Nachweisvorlage](../templates/autonomous-run-evidence-template.md) erklärt
die optionale Zählung je Feature. Diese Ergänzung ändert weder Befehle
noch Datenformate und aktiviert keine Datenerfassung.

EN: The [evidence template](../templates/autonomous-run-evidence-template.md) describes
optional per-feature counts. This addition leaves commands and data formats
unchanged and does not enable data collection.
