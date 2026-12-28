# Autonomous Run Governance – Anleitung

<!-- current-package: 0.6.0 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.6.0** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/releases/tag/v0.6.0) · [Versionshinweise v0.6.0](release-0.6.0-validation.md) · [Früherer Nachweis v0.4.6](release-0.4.6-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Verfolge einen einzelnen Arbeitsablauf von der Planung bis zur Übergabe.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info autonomous-run-governance
specify preset resolve autonomous-runbook-template
~~~

`info` soll `autonomous-run-governance` in Version v0.6.0 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Die Tests des Imports sind fertig, aber in der Anleitung fehlt der Fehlerfall. Prüfe den nächsten erlaubten Schritt. Ergänze nach Freigabe das Beispiel und vergleiche es mit der tatsächlichen Ausgabe.

Nenne den bestätigten Auftrag (Intake), den erlaubten Lieferumfang, die Einstellungen vor Ort und die offenen Prüfungen.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-autonomous-status — bestehenden Lauf nur prüfen und nächste erlaubte Aktion erklären. Weder starten, fortsetzen noch mergen.
~~~

**Ergebnis prüfen**

Der Status zeigt den aktuellen Schritt, Hindernisse und die nächste Aktion. Frühere Lieferrechte gelten nicht automatisch weiter.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

Neue Läufe verwenden Zustand 1.2. Prüfe für jedes Feature bereits beim Planen,
welche Anleitungen betroffen sind. [Prüfe sie erneut am fertigen Stand](documentation-impact.md),
auch lokal ohne Commit. Fehlt der Nachweis oder ist er veraltet, bleibt der Abschluss gesperrt.
Die frühere Kombination 0.4.6 mit Parallel 0.2.8 bleibt historisch.

<a id="terms"></a>

## Begriffe und Nachweise

- **Phase:** Abgegrenzter Teil des Feature-Laufs mit eigenen Eingaben und Nachweisen.
- **Exact Head:** Genau der geprüfte Commit, nicht eine später geänderte Branchspitze.
- **Handoff:** Gebundene Übergabe zwischen Phasen; kein beliebiger Wechsel im laufenden Prozess.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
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

`script-only` bedeutet, dass ein Skript die Aufgabe ohne Modell erledigt. Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Halte an, wenn das Profil fehlt, die Prüfung veraltet ist oder eine Freigabe fehlt. Kläre den Grund vor der Fortsetzung.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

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

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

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

## Optionale Feature-Prüfung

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
