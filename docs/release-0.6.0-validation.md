# v0.6.0 · Vorbereitung / Preparation

[Versionsdaten / Version record](release-0.6.0-preparation.json) · [Prüfanleitung / How to verify](documentation-impact.md)

**Documentation Impact — UpdateRequired**

Für neue autonome Features prüft der Validator die Dokumentationsentscheidung
auch ohne Commit. Das betrifft Nutzende, Lernende und Maintainer. Die
maßgeblichen Quellen sind der Zustandsvalidator, die Prüflogik und die
Vorlagen im Preset. Verantwortlich ist der Repository-Maintainer.
README und Handbuch führen jetzt zur zweisprachigen Anleitung. Beide
Sprachfassungen, Befehle und Vorlagen ändern sich zusammen. Diese
Betriebsanleitung gehört zu `sourceOnly`. Kein Home Sync. Bei Änderungen
am Zustand, Diff oder Liefermodus erneut prüfen.

For new autonomous features the validator checks the documentation decision
even without a commit. This affects users, apprentices and maintainers.
The repository maintainer owns the authoritative state validator, review
logic and preset templates. README and manual link to the new bilingual
operating guide. Both language versions, commands and templates change
together. Distribution is `sourceOnly` without Home sync. Reassess on
state, diff or delivery-mode changes.

## Prüfumfang / Verification scope

Die lokalen Tests prüfen Bash und PowerShell auf macOS in temporären
Git-Repositories. Die Textausgabe, Überschriften, Links und Befehle erlauben
Prüfung per Tastatur. Keine neue praktische Screenreader- oder Brailleprüfung,
keine Feldabnahme. CI und PR belegen Ergebnisse für die jeweilige Revision.
Veröffentlichung, Archivprüfung und Verteilung bleiben getrennt.

Local tests exercise Bash and PowerShell on macOS in temporary Git repositories.
Text output, headings, links and commands support keyboard review. No new
practical screen-reader, Braille or field acceptance test. CI and PR supply
revision-specific results. Publication, archive checks and rollout stay separate.

- `python3 -B -m unittest discover -s tests -p 'test_*.py'`
- `bash tests/test-autonomous-evidence-integrity.sh`
- `bash tests/test-model-routing.sh`
- `pwsh -NoProfile -File tests/test-native-read-only-result.ps1`
- `pwsh -NoProfile -File tests/test-documentation-closeout.ps1`
- `pwsh -NoProfile -File tests/test-release-documentation.ps1`
- `pwsh -NoProfile -File tests/test-release-status.ps1`

## Sicherheit / Security

NIST SSDF und CWE Top 25 leiten die Tests für Pfade, manipulierte Belege
und veraltete Daten. Die Vertrauensgrenze liegt zwischen dem unabhängig
gesicherten Commit und den veränderbaren Dateien. Die Lieferprüfung umfasst
SBOM und SLSA-Provenienz. VEX entfällt ohne konkrete Schwachstellenbewertung.
ASVS, Zero Trust, BSI C3A und C5 entfallen für dieses lokale Werkzeug
ohne Netz- oder Cloud-Dienst. AI-SBOM entfällt für die Prüflogik ohne
KI-Komponente. NIS2, CRA, EU AI Act und DORA bleiben für unbekannte
Produkt- und Betreiberkontexte offen.

NIST SSDF and CWE Top 25 guide tests for path handling, tampered evidence
and stale data. The trust boundary separates the independently retained
commit from mutable files. Release checks cover SBOM and SLSA provenance.
VEX is N/A without a specific vulnerability disposition. ASVS, Zero Trust,
BSI C3A and C5 are N/A for this local tool without network or cloud service.
AI-SBOM is N/A for validation logic without AI components. NIS2, CRA,
EU AI Act and DORA remain open for unknown product and operator contexts.
