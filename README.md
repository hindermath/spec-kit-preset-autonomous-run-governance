# Autonomous Run Governance

<!-- current-package: 0.7.1 -->

[Anleitung auf Deutsch](docs/user-guide.md) · [English overview](README.EN.md) · [English guide](docs/user-guide.EN.md)

Verfolge einen einzelnen Arbeitsablauf von der Planung bis zur Übergabe.

<a id="preset-start"></a>

## Einstieg / Getting started

**v0.7.1** · Spec Kit `>=0.8.3` · Priorität / Priority **70**

1. Öffne den Hauptordner deines Spec-Kit-Projekts mit `.specify`. Prüfe den Pfad mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.
2. Prüfe mit `specify preset list`, was bereits installiert ist. Wenn das Preset aufgelistet ist, vergleiche die Ausgabe von `specify preset info autonomous-run-governance` mit der [Paketbeschreibung](preset.yml).
3. Fehlt das Preset, prüfe die Voraussetzungen und das freigegebene Archiv vor der [Installation](#preset-install). Ist es vorhanden, beginne mit dem [Beispiel](docs/user-guide.md#example).

[Veröffentlichung](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/releases) · [Versionshinweise v0.7.1](docs/release-0.7.1-validation.md) · [Früherer Nachweis v0.4.6](docs/release-0.4.6-validation.md)

Installiere v0.7.1 erst, wenn die Version und ihr geprüftes Archiv auf der Release-Seite verfügbar sind.

Install v0.7.1 only once the release page lists this version and its verified archive.

**English**

Follow one workflow from planning to handoff. Start in the project folder containing `.specify`. Check `specify preset list` before installing. [Follow the English instructions](README.EN.md) or [try the example](docs/user-guide.EN.md#example).

## Technische Referenz / Technical reference

Versionsangaben zu früheren Änderungen gelten für den jeweils genannten Stand. Das Paket und die installierte Version können voneinander abweichen.

Earlier changes apply to the versions named there. Your installation may differ from this package.

[Dokumentation vom Plan bis zum Abschluss prüfen / Review documentation from planning to completion](docs/documentation-impact.md)

[Git-Dateiinventar / Git path inventory](docs/git-path-inventory.md)

[Model-Routing-Ausfuehrung / Model-routing execution](docs/model-routing-execution.md)

[Optionale Laufstatistik / Optional run statistics](templates/autonomous-run-evidence-template.md#optionale-laufstatistik--optional-run-statistics)

Permission-bounded, evidence-first governance for one explicitly delegated
autonomous Spec Kit run.

Version `0.7.1` | Priority `70` | Spec Kit `>=0.8.3`

Version 0.4.10 prueft Git-Dateiinventare NUL-sicher. Dadurch bleiben auch
versionierte Pfade mit Zeilenumbruechen oder anderen ungewoehnlichen Zeichen
Teil der Evidence-Pruefung, statt unbemerkt aus dem Inventar zu fallen.

*Version 0.4.10 parses Git path inventories with NUL delimiters. Tracked paths
containing newlines or other unusual characters therefore remain part of the
evidence check instead of silently disappearing from the inventory.*

Version 0.4.9 bindet den normalen Phasenrunner an die rollenbezogene
Ausfuehrungspolicy aus Model Routing Governance v0.2.4. Lesende Fast-Profile
behalten ihre Schreibsperre; native agy-Ergebnisse speichert der Host nach
strikter JSON-Pruefung.

*Version 0.4.9 binds the normal phase runner to the role-aware execution policy
from Model Routing Governance v0.2.4. Read-only fast profiles retain their write
boundary; the host persists native agy results after strict JSON validation.*

Version 0.4.8 erhaelt historische Leerzeilen am Dateiende nur mit derselben
ausdruecklichen Pfad-/Rohhashbindung wie historische Leerzeichen. Im Staged-
Modus gelten weiterhin die exakten Indexbytes und nur neu hinzugefuegte
Dateien. Andere EOF-Befunde, Hashdrift, Konfliktmarker und unnoetige Ausnahmen
bleiben blockierend. Keine Archivdatei wird umgeschrieben.

*Version 0.4.8 preserves historical blank-at-EOF only under the same explicit
path/raw-hash approval as trailing spaces. Staged mode still requires exact
index bytes and newly added files. Other EOF errors, hash drift, conflict markers
and unnecessary exemptions remain blocking. No archive file is rewritten.*

Version 0.4.4 prueft im Staged-Modus Pfade, regulaere Dateitypen und Bytes direkt
im Git-Index. Umbenennungen werden als geloeschter Quellpfad plus hinzugefuegter
Zielpfad geprueft; Symlinks, Gitlinks und andere nicht regulaere Indexeintraege
bleiben blockierend. Die Begrenzung historischer Whitespace-Ausnahmen aus
v0.4.3 bleibt erhalten.

*Version 0.4.4 validates staged paths, regular-file types, and bytes directly in
the Git index. Renames are checked as a deleted source plus an added target;
symlinks, gitlinks, and other non-regular index entries remain blocking. The
v0.4.3 restriction on historical whitespace allowances remains in force.*

Version 0.4.2 ergaenzt eine fail-closed Ausnahme fuer unveraenderliche
historische Textdateien: Sie muss als exakter repositoryrelativer Pfad plus
Roh-SHA-256 ausdruecklich genehmigt und zugleich Teil der beabsichtigten
Liefermenge sein. Pfad-, Hash- oder Inhaltsdrift sowie eine unnoetige Ausnahme
bleiben blockierend.

*Version 0.4.2 adds a fail-closed exception for immutable historical text
files. It requires an explicitly approved exact repository-relative path plus
raw SHA-256, and the file must also be part of the intended delivery set. Path,
hash, or content drift and unnecessary exceptions remain blocking.*

Version 0.4.1 prueft die ausdrueckliche Liefermenge
einschliesslich benannter unversionierter Dateien, verlangt ein strukturiertes
semantisches Ergebnis fuer jede geroutete Phase und trennt `PreMerge`- von
`PostMerge`-Gate-Evidence. Exitcode 0 allein bedeutet nicht mehr `Completed`.
Der unabhaengige G2B-Feldnachweis und die versionierte ZIP-Pruefung sind
abgeschlossen.

*Version 0.4.1 validates the explicit delivery set, including
named untracked files, requires a structured semantic result for every routed
phase, and separates `PreMerge` from `PostMerge` gate evidence. Exit zero alone
no longer means `Completed`. The independent G2B field proof and versioned ZIP
validation are complete.*

Version 0.3.6 classifies a missing or outdated PowerShell runtime as a bilingual
blocked prerequisite in the model-routing test wrapper. Runtime and authority
semantics are unchanged.

Exit code `3` is limited to this test prerequisite and means `Blocked`. The
autonomous execution scripts retain their existing invocation and runtime exit
contracts.

Version 0.3.4 accepts machine-local runner-profile schema 2.0 and composes with
the published `model-routing.json` catalogs. Unknown or ambiguous bindings
remain blocked.

Version 0.3.3 recognizes optional `intake-review-governance`. Preset 9 remains
`N/A` unless repository policy explicitly activates the gate.

Version 0.3.3 additionally carries the accepted project-specific learner and
accessibility contract through Specify, Plan, Tasks, implementation evidence,
documentation, and retrospective. It does not invent a target audience or
silently assume Spec Kit experience.

## Deutsch

### Vorlagen und Komposition / Templates and Composition

Das [Manifest](preset.yml) liefert eigene autonome Commands, Run-State- und
Readiness-Vorlagen und ergänzt Constitution/Spec/Plan/Tasks per `append`.
Installation füllt keinen Run-State aus und startet keinen Lauf. Nenne
Feature, Scope, aktuelle Autorität und genau einen Delivery-Modus; Vorlagen
sind Hilfsmittel, keine abgeschlossenen Gates.

*The [manifest](preset.yml) provides autonomous commands, state/readiness
templates and append contributions to constitution/spec/plan/tasks.
Installation fills no state and starts no run. Name feature, scope, current
authority and one delivery mode. Templates are aids, not passed gates.*

Feature-Nummern und Aufrufe unten sind Beispiele. Verwende das tatsächlich
freigegebene Feature und die Syntax deiner Integration. Bei fehlendem Profil,
veralteter Evidence oder unklarer Autorität zuerst den Blocker behandeln.
Status/Readiness ist der sichere Einstieg, nicht ein ungeprüfter Start.

*Feature numbers/invocations below are examples. Use the authorized feature
and your integration's syntax. Resolve missing profiles, stale evidence or
unclear authority first. Start with status/readiness, not an unchecked run.*

Kleinere Prioritätszahlen haben höhere Auflösungspriorität. `append` ergänzt,
`wrap` verschachtelt; `replace` oder Overrides können gleichnamige Beiträge
verdrängen. Eigene Reihenfolgen separat prüfen. Priorität ersetzt keine
Phasen-Gates, stärkste deklarierte Routing-Rolle oder Remote-Autorität.
Prüfe `specify preset resolve plan-template` und erzeugte Agentenflächen.

*Lower numbers mean higher precedence. Append adds, wrap nests; replace or
overrides can hide same-name contributions. Check custom orderings separately.
Priority replaces neither phase gates, strongest-role routing nor remote
authority. Inspect plan-template resolution and generated agent surfaces.*

### Wofuer ist dieses Preset gedacht?

Dieses Preset fuehrt **einen** Spec-Kit-Feature-Lauf kontrolliert von der
Vorbereitung bis zum belegbaren Abschluss. Es verbindet:

- ausdrueckliche Berechtigungen statt stiller Annahmen,
- reproduzierbare Specify-, Clarify-, Plan-, Tasks- und Analyze-Phasen,
- ausgewogenes, providerneutrales Modell-Routing an sicheren Phasengrenzen,
- einen maschinenlesbaren Run-State,
- kooperatives Stoppen und idempotentes Fortsetzen,
- pruefbare Acceptance-Gates fuer den exakten aktuellen Head,
- einen kontrollierten lokalen oder remote Closeout,
- retrospektives Lernen ohne automatische Scope-Erweiterung.

Die Installation startet keinen Lauf und erteilt keine Commit-, Push-, Merge-,
Bypass-, Secret- oder Provider-Administrationsrechte.

### Ablauf im Ueberblick

```mermaid
flowchart LR
    A["Expliziter Auftrag"] --> B["Preflight und Berechtigung"]
    B --> C["Spec Kit: Specify bis Analyze"]
    C --> R["SHA-256-gebundene Phasenuebergabe"]
    R --> D["Implementieren und validieren"]
    D --> E{"Delivery-Modus"}
    E -->|LocalImplementation| F["Lokaler Abschluss"]
    E -->|PublishPR| G["Commit, Push und PR"]
    E -->|MergeAndSync| H["Review, Merge und Sync"]
    F --> I["Completed"]
    G --> I
    H --> I
```

**Textalternative DE:** Ein ausdruecklicher Auftrag fuehrt zuerst durch
Preflight und Berechtigungspruefung. Danach folgen die Spec-Kit-Phasen,
Implementierung und Validierung. Der aktuelle Auftrag bestimmt genau einen
Delivery-Modus. Erst wenn dessen Abschlussbedingungen und die finale
Validierung erfuellt sind, ist der Lauf `Completed`.

Eine einzelne autonome Ausfuehrung darf unterschiedliche Modellprofile nutzen.
Der Wechsel erfolgt ausschliesslich zwischen abgeschlossenen Phasen durch einen
neuen Prozess. Rolle, Profil, Modell, Reasoning-Aufwand, Preflight und
Ergebnis-Hash werden im Run-State belegt. Fehlt ein erforderliches lokales
Profil, wird der Lauf `Blocked`; es gibt keinen stillen Fallback.

**Text alternative EN:** An explicit instruction first passes repository and
authority preflight. The Spec Kit phases, implementation, and validation
follow. Current authority selects exactly one delivery mode. The run becomes
`Completed` only after that mode's closeout conditions and final validation
have succeeded.

<a id="preset-install"></a>

### In fuenf Minuten starten

1. Nach Prüfung von Release und Archiv das Preset installieren.

   ```bash
   specify preset add --from https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/archive/refs/tags/v0.7.1.zip --priority 70
   ```

2. Installation pruefen:

   ```bash
   specify preset info autonomous-run-governance
   specify preset resolve autonomous-run-readiness-checklist-template
   bash .specify/scripts/bash/invoke-autonomous-model-phase.sh --help
   ```

3. Einen eindeutig begrenzten lokalen Lauf delegieren:

   ```text
   /speckit.autonomous Implementiere Feature 042 vollstaendig.
   Delivery-Modus: LocalImplementation.
   Keine Commits, Pushes, PRs, Merges oder Bypasses.
   ```

4. Zustand jederzeit read-only abfragen:

   ```text
   /speckit.autonomous-status
   ```

Fuer einen absichtlichen Halt wird `/speckit.autonomous-stop` verwendet. Ein
bewusst pausierter Lauf wird ausschliesslich mit
`/speckit.autonomous-resume` fortgesetzt.

### Wann Preset 7 und wann Preset 8?

Preset 7 ist fuer genau einen autonomen Feature-Lauf zustaendig. Mehrere
isolierte Worker, Kampagnen-DAGs, gemischte Runner-Profile oder eine geordnete
Mehr-PR-Konsolidierung benoetigen zusaetzlich
[`parallel-autonomous-run-governance`](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance).
Preset 8 baut auf diesem Preset auf und ersetzt seine Worker-Governance nicht.

### Handbuch

| Kapitel | Inhalt |
|---|---|
| [Dokumentationsstart](docs/README.md) | Rollenbasierter Wegweiser |
| [Erster Lauf](docs/getting-started.md) | Installation, Readiness und erster sicherer Lauf |
| [Berechtigung und Delivery](docs/authority-and-delivery.md) | Delivery-Modi und Autorisierungsgrenzen |
| [Lebenszyklus und Operationen](docs/lifecycle-and-operations.md) | Status, Stop, Resume und Retrospektive |
| [Evidence und Closeout](docs/evidence-and-closeout.md) | Gates, Exact Head, Review und Abschluss |
| [Recovery und Fehlersuche](docs/recovery-and-troubleshooting.md) | Unterbrechung, Drift und Blocker |
| [Kompatibilitaet](docs/compatibility.md) | Versionen, Schemas und Upgrade-Regeln |

## English

### What is this preset for?

This preset governs **one** Spec Kit feature run from preparation to a
verifiable closeout. It combines:

- explicit authority instead of silent assumptions,
- reproducible Specify, Clarify, Plan, Tasks, and Analyze phases,
- balanced provider-neutral model routing at safe phase boundaries,
- machine-readable run state,
- cooperative stop and idempotent resume,
- acceptance gates bound to the exact current head,
- controlled local or remote closeout,
- retrospective learning without automatic scope expansion.

Installing the preset does not start a run or grant commit, push, merge,
bypass, secret, or provider-administration authority.

### Five-minute start

1. Verify the release and archive before installing the preset.

   ```bash
   specify preset add --from https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/archive/refs/tags/v0.7.1.zip --priority 70
   ```

2. Verify the installation:

   ```bash
   specify preset info autonomous-run-governance
   specify preset resolve autonomous-run-readiness-checklist-template
   ```

3. Delegate one bounded local run:

   ```text
   /speckit.autonomous Implement feature 042 completely.
   Delivery mode: LocalImplementation.
   Do not commit, push, open a PR, merge, or bypass policy.
   ```

4. Inspect state at any time without changing it:

   ```text
   /speckit.autonomous-status
   ```

Use `/speckit.autonomous-stop` for a deliberate pause. Resume a deliberately
paused run only through `/speckit.autonomous-resume`.

One autonomous run may use different local model profiles. A switch is allowed
only between completed phases by starting a new process. The run state records
the role, profile, model, reasoning effort, preflight, and result hash. A
missing required profile blocks the run; no silent fallback is permitted.

### Preset 7 or Preset 8?

Preset 7 governs one autonomous feature run. Multiple isolated workers,
campaign DAGs, mixed runner profiles, or ordered multi-PR consolidation also
require
[`parallel-autonomous-run-governance`](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance).
Preset 8 builds on this preset and does not replace worker governance.

### Manual

| Chapter | Subject |
|---|---|
| [Documentation home](docs/README.md) | Role-based documentation map |
| [First run](docs/getting-started.md) | Installation, readiness, and first safe run |
| [Authority and delivery](docs/authority-and-delivery.md) | Delivery modes and authority boundaries |
| [Lifecycle and operations](docs/lifecycle-and-operations.md) | Status, stop, resume, and retrospective |
| [Evidence and closeout](docs/evidence-and-closeout.md) | Gates, exact head, review, and completion |
| [Recovery and troubleshooting](docs/recovery-and-troubleshooting.md) | Interruption, drift, and blockers |
| [Compatibility](docs/compatibility.md) | Versions, schemas, and upgrade rules |

## Safety summary

- Ambiguous remote authority always falls back to `LocalImplementation`.
- Status is read-only and grants no authority.
- Stop is cooperative and never an implicit process kill.
- A stored delivery mode records history; it is not current permission.
- Missing, stale, or contradictory evidence blocks remote closeout.
- Missing model profiles, failed preflights, or unbound phase handoffs block the
  next routed phase.
- `Completed` requires every applicable closeout field and final validation.

## License

MIT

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

## Einsatz und Feldtests / Practical use and field testing

- **Praktischer Einsatz** — [TinyCalc][practice-1] und [absdd-image-sandbox][practice-2] führen v0.4.12 als aktiviert.
- **Feldtest** — [Szenario A][practice-field] (`Positive`) mit C# auf macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. Alle vier Einzelläufe erreichten Completed.
- **Kontinuierliche Verbesserung** — Nach einer Übergabe mit lokalem Adapter soll der Runner die unveränderte Antwort in beiden Shells prüfen. [Gegenproben im Runbook][practice-next-de]
- **Aussagegrenzen** — Die Register belegen die Installation. Szenario A nennt keine getestete Preset-Version. Remote-Lieferung und alle Abbruchpfade sind hier nicht belegt.

- **Practical use** — [TinyCalc][practice-1] and [absdd-image-sandbox][practice-2] list v0.4.12 as enabled.
- **Field testing** — [Scenario A][practice-field] (`Positive`) with C# on macOS 27.2, .NET SDK 11.0.100, `LocalImplementation`. All four runs reached Completed.
- **Continuous improvement** — After a local adapter was needed, the next check should verify the unchanged response in both shells. [Runbook follow-up checks][practice-next-en]
- **Evidence boundaries** — The registries establish installation. Scenario A does not identify the tested preset version. Remote delivery and full cancellation coverage remain unverified.

[practice-1]: https://github.com/hindermath/TinyCalc/blob/ccdd4c7e485866bc1f71e9214739cac19cf354e2/.specify/presets/.registry
[practice-2]: https://github.com/hindermath/absdd-image-sandbox/blob/6b9d216d52f3e45bab8395c3b4827d6807e79c5e/.specify/presets/.registry
[practice-field]: https://github.com/hindermath/home-baseline/blob/13e2a2aea8d8a602f99ba8fcbbebb72129aa4f6b/docs/runbooks/preset-e2e/evidence/scenario-a-mac-b-csharp.md#evidence-intake-and-series
[practice-next-de]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#gegenproben-aus-dem-gemeinsamen-ac-lauf
[practice-next-en]: https://github.com/hindermath/home-baseline/blob/aee99015dae1104203b55abf166aa67f89993fd1/docs/runbooks/preset-e2e/README.md#follow-up-checks-from-the-joint-ac-run
