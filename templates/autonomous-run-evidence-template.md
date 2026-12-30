# Autonomous Run Evidence

## Identity and Authority

| Field | Value |
|---|---|
| Feature | `[feature]` |
| Accepted inputs | `[paths]` |
| Delivery mode | `[LocalImplementation/PublishPR/MergeAndSync]` |
| Authority source | `[current request or N/A]` |
| Evidence owner | `[owner]` |
| Run-state path | `specs/[feature]/autonomous-run-state.json` |
| Run-state status | `[Active/StopRequested/PausedByUser/Interrupted/Blocked/Completed]` |

## Model Routing

| Phase | Command | Role | Profile | Model | Effort | Preflight | Result SHA-256 |
|---|---|---|---|---|---|---|---|
| `[phase]` | `[command]` | `[stable role/script-only]` | `[local profile/N/A]` | `[resolved model/N/A]` | `[effort/N/A]` | `[Pass/Blocked/N/A]` | `[hash/N/A]` |

Model identifiers are execution evidence, not feature requirements. A model
change requires a completed process boundary and a validated handoff hash.

## Scope and Convergence

| Gate | State | Evidence or disposition |
|---|---|---|
| Preflight | Open | `[path/result]` |
| Clarify | Open | `[questions or no-material-ambiguity result]` |
| Checklists | Open | `[counts]` |
| Plan review | Open | `[result]` |
| Analyze | Open | `[severity counts and accepted findings]` |
| Implementation | Open | `[task counts]` |

## Validation

| Invocation | Trigger | Mutable token/value | Explicit root | Exit | Error channel | Result and proof boundary |
|---|---|---|---|---:|---|---|
| `[command]` | `[trigger]` | `[value/N/A]` | `[path]` | `[code]` | `[clean/failure]` | `[Pass/Fail/N/A and evidence]` |

One mutable-token transition covers one explicit invocation. A nominal zero
exit cannot override a fatal structured or error-channel signal.

## Delivery Candidate Integrity

- Delivery-set validator and exact intended untracked paths:
- Index/worktree before and after evidence:
- Unrelated or ignored paths and disposition:
- Structured phase-result paths and normalized hashes:

| Check | Result | Evidence |
|---|---|---|
| Intended paths | `[Pass/Open]` | `[path inventory]` |
| Tracked worktree diff | `[Pass/Open]` | `git diff --check` |
| Exact staged candidate | `[Pass/N/A/Open]` | `delivery-set validator --staged/-Staged or temporary-index equivalent` |
| Status reconciliation | `[Pass/Open]` | `[staged/untracked/unstaged boundary]` |
| Index preservation | `[Pass/N/A/Open]` | `[restored prior state or authorized staged candidate]` |

## Acceptance Gate Contract

- Lifecycle snapshot type (`PreMerge` or `PostMerge`):
- Accepted PreMerge path and normalized hash, when PostMerge:
- Historical schema-1.0 evidence, if any, and audit-only rationale:

| Item | Value |
|---|---|
| Requirements artifact | `[reviewed feature path]` |
| Requirements SHA-256 | `[lowercase hash]` |
| Temporary evidence snapshot | `[local/provider-artifact path; do not commit before merge]` |
| Reviewed head | `[full 40- or 64-character Git object ID]` |
| Validator | `[installed Bash/PowerShell command]` |
| Validator result | `[Pass/Fail/Open plus exact output]` |

The requirements artifact is declared before implementation. Generate the
provider evidence after final checks, derive commands and runners from workflow
definitions or logs, and keep the exact-head snapshot temporary so recording it
does not create a new, unvalidated head.

## Remote Delivery

| Item | Result | Evidence |
|---|---|---|
| Push | `[Pass/N/A/Open]` | `[branch/path]` |
| Pull request | `[Pass/N/A/Open]` | `[URL or rationale]` |
| Required checks | `[Pass/N/A/Open]` | `[review-context gate]` |
| Acceptance execution map | `[Pass/N/A/Open]` | `[requirements hash + validated temporary exact-head evidence]` |
| Actionable threads | `[count/N/A/Open]` | `[provider evidence]` |
| Unavailable reviews | `[None/limitation]` | `[provider evidence]` |
| Merge | `[Pass/N/A/Open]` | `[authority and result]` |
| Default-branch sync | `[Pass/N/A/Open]` | `[local and remote revision]` |
| Causal closeout | `[Required/N/A/Open]` | `[pre-named path and reason]` |
| Duplicate events | `[Observed/N/A]` | `[classification; no implicit cancellation]` |

## Closeout State

| Step | State | Evidence |
|---|---|---|
| Merge or publication | `[N/A/Pending/Completed/Failed/NeedsRevalidation]` | `[proof]` |
| Default-branch synchronization | `[N/A/Pending/Completed/Failed/NeedsRevalidation]` | `[proof]` |
| Manifest-declared post-merge actions | `[N/A/Pending/Completed/Failed/NeedsRevalidation]` | `[proof]` |
| Final validation | `[Pending/Completed/Failed/NeedsRevalidation]` | `[proof]` |

## Resume and Follow-up

- Checkpoint commit: `[full object ID or N/A]`
- Last operation: `[kind and Completed/Failed/NeedsRevalidation/N/A]`
- Last passing gate: `[gate]`
- Next exact action: `[action]`
- Stop reason and safe boundary: `[reason/boundary or N/A]`
- Authority revalidation required: `[true/false]`
- Residual risk: `[risk]`
- Out-of-scope follow-up: `[owner/path/trigger]`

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

DE: Genau einen ausdrücklich beauftragten Feature-Lauf kontrolliert durch seine Phasen führen. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.md).

EN: Guide one explicitly authorized feature run through controlled phases. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-autonomous-run-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

## Übergabe / Handoff

- Auftrag, Repo, Feature, Versuch / Request, repository, feature, attempt
- Vorgänger und Eingabeprüfung / Predecessor and input digest
- Werkzeug und beobachtete Version / Tool and actual version
- Ergebnis, Nutzdatei, Roh- und normalisierter SHA-256 / Result, payload, raw and normalized SHA-256
- Sollfälle, Start, Exitcode, Istfälle, Auslassungen, Fehler / Expected cases, start, exit code, executed cases, skips, failures
- Technischer Abschluss und ggf. persönliche Entscheidung / Technical completion and any separately required human decision
- Veröffentlichung und Bereinigung jeweils separat / Publication and cleanup separately

## Optionale Laufstatistik / Optional run statistics

DE: Bei aktivierter Laufstatistik pro Feature die stabile Lauf-, Serien- und
Feature-ID, den erreichten Stand (gestartet, ausgeführt, abgeschlossen)
und die SHA-256 des jeweiligen Nachweises sichern. Belege die Ausführung
außerhalb einer Kampagne durch den geprüften Einzellauf. Bei Wiederaufnahme
die Identität beibehalten. Ohne eindeutigen Modusbeleg bleibt der Modus offen.

EN: When run statistics are enabled, retain stable run, series and feature IDs,
the highest evidenced stage (started, executed, completed) and the SHA-256 of
the supporting record. Document standalone execution outside a campaign with
the reviewed individual run. Reuse the identity on resume. Leave the mode
unknown if execution evidence is inconclusive.

DE: Bei bloßem Start bleibt der Modus `unknown`. Ein geprüfter autonomer
Einzellauf erhält `serial`, auch wenn ein unabhängiger Lauf zeitgleich
arbeitet. Ein Abschluss nach Wiederaufnahme zählt für dieselbe Identität
je einmal als `started`, `executed` und `completed`. Prüfe vor dem Aufräumen
den Beleg am Original. Die Vorlage startet keine Messung.

EN: Use `unknown` for a start alone. Use `serial` for a reviewed standalone
autonomous execution, even if an independent run overlaps. Completion after
resume contributes once each to `started`, `executed` and `completed` under
the same identity. Verify the original evidence before cleanup. This template
does not start measurement.

## Dokumentation / Documentation

Ausgangscommit, Planprüfung, Aufgaben, Entscheidung je Änderung, Endprüfung und Prüfsumme verknüpfen. Link starting commit, planning review, tasks, decision per change, final review and digest.

`specs/<feature>/documentation-impact.json` · `documentationImpact` · `Verified`
