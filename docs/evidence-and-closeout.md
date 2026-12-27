# Evidence und Closeout / Evidence and Closeout

[Dokumentation vom Plan bis zum Abschluss prüfen / Review documentation from planning to completion](documentation-impact.md)

[Handbuch / Manual](README.md) | [Recovery / Recovery](recovery-and-troubleshooting.md)

## Evidence-Kette / Evidence chain

Vor einem positiven Liefergate wird die beabsichtigte Liefermenge read-only
geprueft. Dazu gehoeren getrackte Aenderungen und ausdruecklich benannte
unversionierte Dateien. Fremde unversionierte Dateien werden gemeldet, aber nie
still aufgenommen. Eine geroutete Phase benoetigt neben Exitcode 0 ein
strukturiertes Ergebnis mit vollstaendigen Tasks, erfuellten Gates und
Hashbindungen.

*Before a delivery gate passes, validate the intended delivery set read-only,
including tracked changes and explicitly named untracked files. Report but do
not silently include unrelated files. A routed phase needs a structured result
with complete tasks, satisfied gates, and hash bindings in addition to exit
zero.*

Historische Whitespace-Bytes duerfen nur mit aktueller ausdruecklicher
Genehmigung als wiederholtes `--allow-historical-whitespace PATH=RAW_SHA256`
beziehungsweise `-AllowHistoricalWhitespace PATH=RAW_SHA256` passieren. Der
Pfad muss zugleich mit `--intended`/`-Intended` benannt sein. Vor dem Staging
muss er tatsaechlich unversioniert sein. Danach prueft `--staged`/`-Staged` die
vollstaendige Indexmenge und bindet die Ausnahme an eine neu hinzugefuegte
Datei mit identischen Indexbytes. Ein abweichender, unnoetiger oder nicht
verwendeter Eintrag blockiert.

*Historical whitespace bytes pass only with current explicit authority as a
repeated exact `PATH=RAW_SHA256` allowance. The path must also be named as an
intended file and be genuinely untracked before staging. Afterwards,
`--staged`/`-Staged` validates the complete index set and binds the allowance to
a newly added file with identical index bytes. A mismatched, unnecessary, or
unused entry blocks.*

```mermaid
flowchart LR
    A["Gate-Anforderungen"] --> B["Akzeptierte Artefakte"]
    B --> C["Implementierung"]
    C --> D["Ausgefuehrte Checks"]
    D --> E["Exact reviewed head"]
    E --> F["Aktuelle Reviews"]
    F --> G["Merge oder lokaler Abschluss"]
    G --> H["Sync und finale Validierung"]
    H --> I["Completed"]
```

**Textalternative DE:** Acceptance-Gates werden vor der Implementierung
deklariert und an akzeptierte Artefakte gebunden. Ausgefuehrte Checks muessen
den exakten reviewten Head, den realen Befehl und Runner belegen. Danach folgen
aktuelle Reviews, der erlaubte Delivery-Abschluss, Synchronisation und finale
Validierung. Fehlende oder widerspruechliche Evidence unterbricht die Kette.

**Text alternative EN:** Acceptance gates are declared before implementation
and bound to accepted artifacts. Executed checks must prove the exact reviewed
head, actual command, and runner. Current reviews, authorized delivery,
synchronization, and final validation follow. Missing or contradictory
evidence breaks the chain.

## Deutsch

### Anforderungen vor Implementierung

Das Gate-Requirements-Artefakt beschreibt fuer jedes Gate:

- `Applicable` oder `N/A`,
- erwartete Befehls- und Runner-Tokens,
- Begruendung und Re-Evaluierungs-Trigger bei `N/A`,
- Besitzer und Evidence-Pfad.

Fuer jedes `Applicable`-Gate ist mindestens ein nichtleeres Befehls-Token
Pflicht. Runner-/Plattform-Tokens sind eine Liste nichtleerer Texte und koennen
leer sein, wenn keine zusaetzliche Bindung erforderlich ist.

```bash
bash .specify/presets/autonomous-run-governance/scripts/validate-autonomous-gate-evidence.sh \
  --requirements specs/042-feature/autonomous-run-gate-requirements.json \
  --evidence /tmp/042-gate-evidence.json \
  --head '<reviewed-head-sha>'
```

```powershell
pwsh -NoProfile -File `
  .specify/presets/autonomous-run-governance/scripts/validate-autonomous-gate-evidence.ps1 `
  -Requirements specs/042-feature/autonomous-run-gate-requirements.json `
  -Evidence /tmp/042-gate-evidence.json `
  -Head '<reviewed-head-sha>'
```

### Exact-Head-Evidence

Neue Laeufe verwenden Schema 2.0. `PreMerge` bindet den geprueften Head und die
Anforderungen, enthaelt aber keine Merge-Behauptung. `PostMerge` bindet den
normalisierten PreMerge-Hash und den tatsaechlichen Merge-Commit; seine
`changedPaths` bleiben leer. Fuer `PostMerge` muss der erwartete Merge-Commit
zusaetzlich als `--merge-commit` beziehungsweise `-MergeCommit` uebergeben
werden. Historisches Schema 1.0 ist nur im expliziten
Auditmodus gueltig.

Vor einem Merge muss jede Primary-Evidence-Zeile zum vollstaendigen aktuellen
reviewten Head passen. Supplemental-Zeilen verweisen auf ihre Primary-Zeile.
Check-, Workflow- oder Job-Namen allein beweisen weder ausgefuehrte Befehle
noch Plattformen.

Exact-Head-Evidence bleibt waehrend der Merge-Entscheidung temporaer. Ein
Commit dieser Evidence wuerde einen neuen Head erzeugen und die eigene Aussage
ungueltig machen.

### Review-Grenze

Remote Closeout ist nur konvergiert, wenn:

- alle erforderlichen Checks fuer den exakten Head erfolgreich sind,
- keine aktuelle Change Request vorliegt,
- kein handlungsrelevanter Review-Thread offen ist,
- ein nicht verfuegbarer Reviewer als fehlend und nicht als Zustimmung gilt,
- die aktuelle Merge-Berechtigung erneut bestaetigt ist.

### Abschluss

`Completed` ist erst zulaessig, wenn der gewaehlte Delivery-Modus terminal ist,
der Default-Branch bei Remote-Delivery synchronisiert wurde, deklarierte
Post-Merge-Arbeiten abgeschlossen sind und die finale Validierung `Completed`
meldet.

## English

### Requirements before implementation

The gate-requirements artifact records `Applicable` or `N/A`, required command
and runner tokens, rationale and re-evaluation trigger for `N/A`, owner, and
evidence path for every gate.
Every `Applicable` gate requires at least one nonblank command token.
Runner or platform tokens form an array of nonblank strings, which may be
empty when no additional binding is required.

Use the installed Bash or PowerShell validator before remote closeout. A
successful validator exit proves contract consistency, but grants no remote
authority.

### Exact-head evidence

New runs use schema 2.0. `PreMerge` binds the reviewed head and requirements but
contains no merge claim. `PostMerge` binds the normalized pre-merge hash and the
actual merge commit, with empty `changedPaths`. Historical schema 1.0 is valid
only in explicit audit mode. PostMerge requires the expected merge commit as
`--merge-commit` or `-MergeCommit`.

Before merge, every primary evidence row must match the full current reviewed
head. Supplemental rows reference their primary row. Check, workflow, or job
names alone do not prove executed commands or platforms.

Keep exact-head evidence temporary during the merge decision. Committing it
would create a new head and invalidate its own claim.

### Review boundary

Remote closeout converges only when all required checks pass for the exact
head, no current change request or actionable review thread remains, an
unavailable reviewer is treated as missing rather than approval, and current
merge authority is confirmed.

### Completion

`Completed` is valid only when the selected delivery mode is terminal, the
default branch is synchronized after remote delivery, declared post-merge work
is complete, and final validation reports `Completed`.
