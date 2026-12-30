---
description: Inspect the active autonomous Spec Kit run without changing repository state.
---

## User Input

```text
$ARGUMENTS
```

Inspect only. Do not create, modify, stage, commit, push, merge, or regenerate
files. Do not start or resume a feature.

Locate the current feature through repository metadata and the active branch.
When present, read `specs/<feature>/autonomous-run-state.json`, `tasks.md`, run
evidence, Git status, and the accepted feature artifacts. Run the installed
state validator through `bash <validator.sh>` or
`pwsh -NoProfile -File <validator.ps1>`.

Report:

- feature path, branch, delivery mode, stage, and status
- state-schema validity and whether feature metadata agrees
- checkpoint commit and whether it exists in current history
- accepted-artifact and task hashes, completed task count, and detected drift
- last passing gate, last operation, and next exact action
- current routed phase, resolved role, profile, model, reasoning effort,
  preflight result, and persisted result hash when routing is declared
- owned, unrelated, staged, unstaged, and untracked worktree boundaries
- whether authority must be revalidated before local or remote continuation
- one of `ReadyToStart`, `ReadyToResume`, `PausedByUser`, `Interrupted`,
  `Blocked`, `Completed`, or `NoActiveRun`

Treat missing or contradictory state as a finding, not permission to recreate a
feature. A status pass grants no implementation or remote authority.

## Fortschritt / Progress

DE: Lies den Status ohne Start, Schreibzugriff oder Bestätigung. Ergänze den gespeicherten
Zustand um die belegte Aktivität im Bericht. `Pending` wartet auf Abhängigkeiten, `Running`
arbeitet, `AwaitingEvidence` erwartet Nachweise, `AwaitingReview` eine unabhängige Prüfung
und `AwaitingApproval` eine konkrete Entscheidung. `Retrying` verlangt eine laufende
befristete Wiederholung. Trenne `PausedByUser`, `Blocked` und `Failed`. Bei technisch
`Completed` bleibt die persönliche Abnahme gegebenenfalls `AwaitingAcceptance`. Benenne
Beleg, letzte Aktion, Ursache und nächsten zulässigen Schritt. Der abgeleitete Wert erteilt
keine Rechte.

EN: Read status without launching, writing or approving. Report evidenced activity alongside
stored state. `Pending` waits for prerequisites, `Running` executes, `AwaitingEvidence`
needs evidence, `AwaitingReview` needs independent review and `AwaitingApproval` needs a
specific decision. Use `Retrying` only during a bounded retry. Distinguish `PausedByUser`,
`Blocked` and `Failed`. Technical `Completed` can still mean `AwaitingAcceptance` for
personal acceptance. Give evidence, last action, cause and next permitted step. Derived
progress grants no authority.

## Nutzungshilfe / Reader help

DE: Genau einen ausdrücklich beauftragten Feature-Lauf kontrolliert durch seine Phasen führen. Diese Command-Erklärung ändert keine Berechtigungen oder Voraussetzungen.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Guide one explicitly authorized feature run through controlled phases. This command explanation changes no authority or prerequisites.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Dokumentationsstand / Documentation status

DE: Prüfe für neue Läufe Zustand 1.2 mit `--base-commit` oder `-BaseCommit`
aus dem unabhängigen Startnachweis. Melde `documentationImpact.status` und
den Pfad zu `documentation-impact.json`. Fehlende Pflichtangaben, Widersprüche
oder veraltete Prüfsummen bedeuten `Blocked`. Nichts ändern oder neu bestätigen.

EN: For new runs validate state 1.2 with `--base-commit` or `-BaseCommit`
from the independent starting evidence. Report `documentationImpact.status`
and the path to `documentation-impact.json`. Report `Blocked` on missing
required data, contradictions or stale digests. Never modify or reapprove.
