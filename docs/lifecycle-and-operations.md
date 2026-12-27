# Lebenszyklus und Operationen / Lifecycle and Operations

[Dokumentation vom Plan bis zum Abschluss prüfen / Review documentation from planning to completion](documentation-impact.md)

[Handbuch / Manual](README.md) | [Evidence und Closeout / Evidence and closeout](evidence-and-closeout.md)

## Zustandsmodell / State model

```mermaid
stateDiagram-v2
    [*] --> ReadyToStart
    ReadyToStart --> Active: Start accepted
    Active --> PausedByUser: Cooperative stop
    Active --> Interrupted: Process result uncertain
    Active --> Blocked: Hard gate
    Active --> Completed: All closeout fields terminal
    PausedByUser --> Active: Explicit resume
    Interrupted --> Active: Revalidated resume
    Interrupted --> Blocked: Drift or ambiguity
    Blocked --> Active: Blocker resolved and revalidated
    Completed --> [*]
```

**Textalternative DE:** Ein startbereiter Lauf wird nach akzeptiertem Auftrag
`Active`. Ein kooperativer Stop fuehrt zu `PausedByUser`; ein unklar beendeter
Prozess zu `Interrupted`; ein Hard Gate zu `Blocked`. Nur ein ausdrueckliches
Resume nach vollstaendiger Revalidierung fuehrt zurueck zu `Active`.
`Completed` ist erst nach terminalem Closeout und finaler Validierung erlaubt.

**Text alternative EN:** An accepted start moves a ready run to `Active`. A
cooperative stop produces `PausedByUser`; an uncertain process result produces
`Interrupted`; a hard gate produces `Blocked`. Only explicit resume after full
revalidation returns the run to `Active`. `Completed` requires terminal
closeout and final validation.

## Status, Stop und Resume / Status, stop, and resume

```mermaid
sequenceDiagram
    participant U as User
    participant S as Status
    participant R as Run coordinator
    participant V as Validator
    U->>S: autonomous-status
    S-->>U: Read-only state and next action
    U->>R: autonomous-stop
    R->>R: Finish current safe boundary
    R->>V: Persist and validate PausedByUser
    V-->>U: Exact resume command
    U->>R: autonomous-resume
    R->>V: Revalidate Git, tasks, evidence, drift, authority
    V-->>R: Continue existing attempt
    U->>R: autonomous-resume again
    R-->>U: No duplicate work when already terminal
```

**Textalternative DE:** Status liest nur. Stop verhindert neue Arbeit und
wartet auf einen sicheren Grenzpunkt. Danach wird `PausedByUser` validiert.
Resume prueft Git, Tasks, Evidence, Drift und aktuelle Berechtigung und setzt
den bestehenden Versuch fort. Ein erneutes Resume wiederholt keine bereits
belegte terminale Operation.

**Text alternative EN:** Status only reads. Stop prevents new work and waits
for a safe boundary, then validates `PausedByUser`. Resume revalidates Git,
tasks, evidence, drift, and current authority before continuing the existing
attempt. A second resume does not repeat an already proven terminal operation.

## Phasen-Routing / Phase routing

Ein Prozessende mit Code 0 ist notwendig, aber nicht hinreichend. Der Wrapper
setzt die Operation vor dem Start auf `NeedsRevalidation`. Erst ein passendes
strukturiertes Resultat mit Outcome `Completed`, vollstaendigen Taskzahlen,
erfuellten Gates und gueltigem Payload-Hash schliesst die Phase ab. Fehlende
oder widerspruechliche Evidence fuehrt zu `Blocked` und verlangt einen
expliziten Resume-Audit.

Vor dem Modelllauf legt die akzeptierte Routing-Phase `expectedTasks` (> 0)
und `expectedPayloadPath` (repository-relativ; Platzhalter `{runId}`,
`{phaseId}`, `{attemptId}`) fest. Bei `speckit.implement` stammt die Zahl aus
`state.tasks.total`; die Checkliste in `state.tasks.path` muss vor dem Modelllauf
zum akzeptierten SHA-256 passen und genau diese Aufgaben enthalten. Danach
muessen dieselben Aufgaben erledigt sein. Das lokale Runner-Profil muss
einen unabhaengigen, lesenden `postflight` mit `executable` und `arguments`
enthalten. Erst dessen Exitcode 0 und der Vergleich mit dem akzeptierten
Artefakt erlauben `Completed`. Bestehende Profile und Phasen ohne diese
Angaben muessen vor dem naechsten Lauf ergaenzt werden.
Das Postflight-Programm muss ausserhalb des beschreibbaren Worker-Worktrees
liegen; der Worker darf es nicht veraendern koennen. Interpreter-Profile
verwenden einen festen Skriptpfad (`pwsh -File`, beziehungsweise ein direktes
Bash-, Python- oder Node-Skript); dynamische Interpreter-Befehle gelten nicht
als unabhaengiger Gate-Nachweis.

*A zero process exit is necessary but insufficient. Before launch the wrapper
sets the operation to `NeedsRevalidation`. Only a matching structured result
with completed tasks, satisfied gates, and a valid payload hash closes the
phase. Missing or contradictory evidence becomes `Blocked` and requires an
explicit resume audit.*

*Before the model runs, the accepted routing phase fixes `expectedTasks` (> 0)
and a repository-relative `expectedPayloadPath` (supporting `{runId}`,
`{phaseId}`, `{attemptId}`). For `speckit.implement`, the task count comes
from `state.tasks.total`; before the model runs, the checklist at
`state.tasks.path` must match the accepted SHA-256 and contain exactly those
tasks. The same task identities must be complete afterward. The local runner profile needs an
independent read-only `postflight` command. Only its successful exit and a
match with the accepted artifact allow `Completed`. Existing profiles and
phases need these fields before their next run. The postflight program must
reside outside the worker-writable worktree. Interpreter profiles use a fixed
script path (`pwsh -File`, or a direct Bash, Python, or Node script); dynamic
interpreter commands are not independent gate evidence.*

`model-routing.json` ordnet Preset-Kommandos stabilen Rollen zu. Wenn mehrere
aktive Presets dasselbe Kommando klassifizieren, gewinnt die staerkste Rolle:
`frontier-reasoning`, `coding-review`, `long-running-implementation`,
`fast-mechanical`, danach `script-only`. Konkrete Provider- und Modellnamen
stehen nur in einer lokalen Runner-Konfiguration.

Ein Modellwechsel ist nur an einer persistierten Phasengrenze erlaubt. Der
vorherige Prozess muss erfolgreich beendet sein; seine Metadaten und das
SHA-256-gebundene Ergebnis werden im Run-State gespeichert. Erst danach startet
`invoke-autonomous-model-phase.*` einen neuen Prozess fuer die naechste Phase.
`script-only` wird direkt deterministisch ausgefuehrt und darf keinen
Modellprozess starten. Ein fehlendes oder mehrdeutiges Profil, ein fehlendes
Modell beziehungsweise Reasoning-Level oder ein fehlschlagender Preflight setzt
den Lauf auf `Blocked`.

`model-routing.json` maps preset commands to stable roles. If several active
presets classify the same command, the strongest role wins:
`frontier-reasoning`, `coding-review`, `long-running-implementation`,
`fast-mechanical`, then `script-only`. Concrete provider and model names exist
only in local runner configuration.

A model switch is allowed only at a persisted phase boundary. The previous
process must have completed successfully, and its metadata plus SHA-256-bound
result are stored in run state before `invoke-autonomous-model-phase.*` starts
a new process for the next phase. `script-only` runs deterministically without
a model process. A missing or ambiguous profile, missing model or reasoning
effort, or failed preflight sets the run to `Blocked`.

## Deutsch

### Status

`/speckit.autonomous-status` ist immer read-only. Er darf keine Datei erzeugen,
keinen Branch wechseln und keinen Lauf starten. Er rekonstruiert den Zustand
aus Run-State, Git, Tasks und Evidence.

Moegliche Ergebnisbegriffe:

| Begriff | Bedeutung |
|---|---|
| `ReadyToStart` | Kein aktiver Lauf; Voraussetzungen sind erfuellt |
| `ReadyToResume` | Unterbrochener Lauf ist identifiziert |
| `PausedByUser` | Bewusster Stop; explizites Resume erforderlich |
| `Interrupted` | Prozess oder Operation ohne belastbares Ergebnis |
| `Blocked` | Drift, Konflikt, fehlende Evidence oder Hard Gate |
| `Completed` | Alle anwendbaren Abschlussbedingungen erfuellt |
| `NoActiveRun` | Kein eindeutiger Lauf vorhanden |

### Kooperativer Stop

`/speckit.autonomous-stop` ist kein Prozess-Kill. Nach Eingang der Anforderung
wird keine neue Aufgabe, Validierung oder Remote-Aktion gestartet. Am naechsten
sicheren Grenzpunkt werden Arbeitsbaum, letzte belastbare Operation, unsichere
Operation und naechster exakter Schritt gespeichert.

### Resume

`/speckit.autonomous-resume` setzt nur einen vorhandenen Lauf fort. Vor jeder
Mutation prueft es:

1. Feature- und Branch-Identitaet,
2. State-Schema und akzeptierte Artefakt-Hashes,
3. Tasks und Git-Historie,
4. eigene und fremde Arbeitsbaum-Aenderungen,
5. Preset- und Governance-Drift,
6. aktuelle lokale und Remote-Berechtigung,
7. letzte belastbare beziehungsweise unsichere Operation.
8. Routing-Katalog, lokales Runner-Profil, Modell-Preflight und Hash der letzten
   abgeschlossenen gerouteten Phase.

Bereits belegte Arbeit wird wiederverwendet. Nur unbewiesene oder
unvollstaendige Operationen werden erneut ausgefuehrt.

### Retrospektive

`/speckit.autonomous-retrospective` liest einen abgeschlossenen Lauf und
klassifiziert Erkenntnisse als `Promote`, `ObserveAgain`,
`RejectProjectSpecific`, `Superseded` oder `NoPromotion`. Eine Retrospektive
erteilt keine Berechtigung, ein anderes Repository oder Preset zu aendern.

## English

### Status

`/speckit.autonomous-status` is always read-only. It must not create a file,
switch a branch, or start a run. It reconstructs effective state from run
state, Git, tasks, and evidence.

| Term | Meaning |
|---|---|
| `ReadyToStart` | No active run and prerequisites are satisfied |
| `ReadyToResume` | An interrupted run is identified |
| `PausedByUser` | Deliberate stop; explicit resume required |
| `Interrupted` | Process or operation has no trustworthy result |
| `Blocked` | Drift, conflict, missing evidence, or hard gate |
| `Completed` | Every applicable completion condition is satisfied |
| `NoActiveRun` | No unambiguous run exists |

### Cooperative stop

`/speckit.autonomous-stop` is not a process kill. After the request, no new
task, validation, or remote action starts. At the next safe boundary, it stores
worktree ownership, last trustworthy operation, uncertain operation, and next
exact action.

### Resume

`/speckit.autonomous-resume` continues only an existing run. Before mutation it
checks feature and branch identity, schema and hashes, tasks and Git history,
owned and unrelated changes, preset and governance drift, current authority,
the last trustworthy or uncertain operation, routing catalog, local runner
profile, model preflight, and the last completed routed-phase hash.

Verified work is reused. Only an unproven or incomplete operation is retried.

### Retrospective

`/speckit.autonomous-retrospective` reads a completed run and classifies
learning as `Promote`, `ObserveAgain`, `RejectProjectSpecific`, `Superseded`,
or `NoPromotion`. It does not authorize changes to another repository or
preset.
