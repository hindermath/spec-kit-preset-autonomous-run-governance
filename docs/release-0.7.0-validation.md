# autonomous-run-governance v0.7.0

[Versionsdaten / Version record](release-0.7.0-preparation.json) · [Deutsch](user-guide.md) · [English](user-guide.EN.md)

**Documentation Impact — UpdateRequired**

Der Prüfer trennt betroffene Dokumente von gelesenen Quellen, kontrolliert lokale Ziele und weist ignorierte Pflichtdateien zurück. Der Runner wählt nur bereite Phasen. Wiederholungen gelten ausschließlich für freigegebene, wiederholbare Vorprüfungen mit Exit 75, Frist und maximal drei Wiederholungen. Standard ist null. Der Koordinator steuert die weitere Ausführung.

Verify document ownership and bound transient preflight retries.

## Prüfung / Verification

DE: Der Maintainer prüft Manifest, Installationsbeispiel, Befehle und beide Handbücher mit `tests/test-documentation-closeout.ps1` und `tests/test-release-status.ps1` am PR-Stand. Bei Änderungen diese Prüfungen wiederholen. Die Freigabe von v0.6.0 bleibt auf den damaligen Stand begrenzt. Für v0.7.0 sind Release, Commit und Archivprüfsummen gesondert nachzuweisen. Die Installationsprüfung ersetzt keine persönliche Abnahme.

EN: The maintainer checks the manifest, installation example, commands and both manuals at the PR head with the two scripts above. Rerun after changes. Prior evidence covers v0.6.0 only. Verify the release, commit and archive digests separately for v0.7.0. Personal acceptance remains a separate decision.
