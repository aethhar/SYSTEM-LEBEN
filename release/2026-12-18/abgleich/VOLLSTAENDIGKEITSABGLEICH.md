# SYSTEM LEBEN — Nachweis- und Vollständigkeitsabgleich · 18. Dezember 2026

**Intention → Quelle → Inhalt → Entscheidung → Wirkung → Rückmeldung.** Eine Veröffentlichung ist nicht vollständig, nur weil sie viele Dateien enthält. Jede Quelle muss auffindbar sein; eine dokumentierte Nichtfreigabe darf nicht mit einem fehlenden oder inhaltlich bereits geprüften Dokument verwechselt werden. Für den Forschungsstand V38 wird daher ein abgegrenzter Bestands- und Zugangsabgleich veröffentlicht.

## 1. Was bereitgestellt wird

| Bestand | Dateien | Bytegleiche öffentliche Kopien | Nicht bytegleich öffentlich |
|---|---:|---:|---:|
| Projekt SYSTEM LEBEN | 279 | 9 | 270 |
| Quellen SYSTEM LEBEN | 736 | 42 | 694 |
| Summe | 1.015 | 51 | 964 |

Abgrenzung: vorhandene LaCie-Projekt- und Quellenordner vor Erstellung dieses Abgleichs; 2.527.854.406 Bytes; 27 Gruppen. Versteckte Systemdateien und neue Audit-Ausgaben ausgeschlossen. Öffentlich versionierte Vergleichsgrundlage: Git-Commit 17a334557736e6c2aad56169e151e1ddcae4a0e0. Exakte Gleichheit über Dateigröße und SHA-256 bei gleichen Größen bestimmt. 51 sind interne Dateien, nicht zwingend 51 unterschiedliche öffentliche Dateien. 964 ohne Bytekopie sind **nicht** 964 unpublizierte Erkenntnisse: darunter Fassungen, Rohdaten, private Unterlagen, Redundanzen und ungesichtete Drittquellen. Ein exakter Dateipfadabgleich ist im privaten Projektarchiv gespeichert. Dieser ersetzt keine Einzelprüfung aller Inhalte und keine Freigabe fremder Dokumente.

[Aggregierter Bestandsabgleich](BESTAND_ABGLEICH_AGGREGIERT.csv) · [V38 Gesamtsynthese](../SYSTEM_LEBEN_Gesamtsynthese_V38.md) · [Erkenntnisregister](../BELEGREGISTER.csv). Die bestehenden öffentlichen Daten und die ursprüngliche Version bleiben erhalten. Bei geschützten Quellen ist statt einer pauschalen Veröffentlichung ein öffentliches, quellenbezogenes Ergebnis mit zulässiger Fundstelle das Ziel.

## 2. Trinkwasserkommission: alle 56 Originale mit Nachweis

**Jetzt für den definierten Bestand vollständig:** 55 Sitzungs-/Ergebnisprotokolle plus eine Geschäftsordnung, 56/56 Original-PDFs mit gespeicherten SHA-256-Werten abgeglichen. Der bisherige Engpass bei der Geschäftsordnung war eine PDF ohne Textschicht. Die Vision-OCR auf dem autorisierten Mac hat sieben Seiten erfasst (327 Zeilen, 21.883 Bytes; OCR kann Erkennungsfehler enthalten). Die 55 Protokolle enthalten auslesbaren Text. Das [Quellenregister](TWK_QUELLENREGISTER.csv) verbindet jedes Dokument mit Original-URL, Archivdatei, Größe und Hash. Originale bleiben im Archiv; keine Zweitveröffentlichung fremder PDFs.

**Erste vollständige Suchklassen-Auswertung über alle 55 Protokolle:** 36 ausdrücklich definierte Suchklassen, 963 Texttreffer mit Dokumentnummer, Seitenmarker und Textzeile. Die folgende Auswahl macht die Dimension sichtbar:

| Suchklasse | Protokolle mit Treffer / 55 | Texttreffer |
|---|---:|---:|
| PFAS | 24 | 220 |
| Chrom | 11 | 38 |
| Blei | 8 | 18 |
| Nickel | 4 | 5 |
| Aluminium | 1 | 1 |
| Quecksilber | 0 | 0 |
| Pestizide/PSM | 12 | 29 |
| Metaboliten | 11 | 31 |
| Mikroplastik | 4 | 7 |
| Arzneimittel | 3 | 17 |
| Legionellen | 37 | 118 |
| Aufbereitungsstoffe | 47 | 74 |
| Nachweis-/Bestimmungsgrenze | 4 | 4 |
| Non-Target | 1 | 1 |

[Alle 36 Suchklassen inkl. Regex](TWK_THEMEN_UEBERSICHT.csv) · [963 Fundstellen](TWK_SUCHMATRIX.csv) · [56 Originalquellen](TWK_QUELLENREGISTER.csv).

**Leseregel:** Ein Treffer zählt eine explizite Textnennung nach definiertem Suchmuster, nicht eine Probe, Konzentration, eine unterschiedliche chemische Substanz oder einen Beschluss. Keine Treffer bedeuten nicht, dass die Substanz nicht im Trinkwasser vorkommt bzw. nie gemessen oder beraten wurde. Die Suche ist nicht semantisch vollständig; Wortvarianten, verwandte Bezeichnungen, Trennungszeichen und Textauslesefehler können Treffer verändern. Seitennummern aus Formfeed sind Extraktionsseiten; Papier-/PDF-Seiten können abweichen. Suchklassen überschneiden sich. Prozentwerte können nicht addiert werden.

### Inhaltliche Rückkopplung — konkretes Beispiel
- Geschäftsordnung 2018/2019, OCR § 1: fachliche Beratung/Empfehlungen und Transparenz; § 7: Angaben zu möglichen Interessenkonflikten, Mitwirkungsentscheidung durch Geschäftsstelle im Einvernehmen mit Vorsitz; Veröffentlichung mit Einwilligung nach § 7 Abs. 7; § 8 Abs. 7: Veröffentlichung bestimmter Empfehlungen; § 9 Abs. 2 verlangt u. a. Angaben zu Teilnehmenden, wesentlichem Beratungsinhalt, Ergebnissen und Beschlüssen; § 9 Abs. 6 sieht einen öffentlichen Sitzungsbericht mit Zustimmung des BMG vor. Das ist eine dokumentierte Differenz zwischen vollständiger Niederschrift und öffentlichem Bericht, keine Feststellung eines rechtswidrigen Ausschlusses. Die OCR ist an Originalscans nachzuprüfen. [Original-Geschäftsordnung](https://www.umweltbundesamt.de/system/files/medien/374/dokumente/geschaeftsordnung_twk_vom_21.9.2018.pdf).
- Protokoll 09.12.2025, Nr. 002, TOP 6: Empfehlung zum Umgang mit Abweichungen für PFAS-20 und PFAS-4 nach Änderungsabstimmung verabschiedet; vollständiges Vollzugsdokument laut Protokoll noch zur juristischen Freigabe beim BMG. TOP 7: zwei PFAS-Schadensfälle einschließlich HBM-Monitoring in NRW erörtert. TOP 3: erweiterte Wirksamkeitsprüfungen für Methoden der Aufbereitung. Formaler Beschluss, Wirksamkeitsprüfung und unabhängige tatsächliche Messung sind drei verschiedene Ebenen. Das Original weist einen Datumswiderspruch zwischen Kopfzeile (2026) und Sitzungsdatum im Fließtext (2025) auf; Zuordnung nach UBA-Index und Fließtext. [Originalprotokoll](https://www.umweltbundesamt.de/system/files/document/Sitzungsprotokoll%2009.12.2025.pdf).
- V35-Chrom-Chronologie bleibt erhalten. Der gerade vollständige Quellenzugang und lexikalische Erstabgleich sind noch keine lückenlose stoffbezogene Bewertung aller Entscheidungen und realen Ergebnisse.

**Erfolgskriterium:** aus jedem Protokoll relevante Empfehlung, Antrag, Beschluss, Wiedervorlage, verantwortliche Stelle und dokumentierte Umsetzung in ein strukturiertes Entscheidungsregister übernehmen, zusätzlich verbindliche Parameter und lokale Labormessung einschließlich Nachweisgrenze, Methode und Stoffform verknüpfen. Die chemische Zusammensetzung einer konkreten Wasserprobe kann aus den Protokollen allein nicht berechnet werden.

## 3. Frequenz-/Sonifikationsforschung
Die frühere zehnminütige Vollkarten-Sonifikation (EMD3741) ist bytegenau aus der Chat-Anlage wiederbeschafft und privat dauerhaft als WAV gesichert. Physikalischer Datei-Check: 26.460.044 Bytes, PCM 16 Bit, mono, 22.050 Hz, 600 s; Welch-Spektrum mit Peaks bei rund 140, 155, 185, 200, 170 und 215 Hz sowie weiteren Komponenten. Keine klinische Wirkung oder Organheilung abgeleitet. Original- und Erzeugungscodeprüfung bleiben getrennt. Es handelt sich nicht um den Nachweis, dass jede frühere Frequenzdatei wiedererlangt ist. Die persönliche Audiodatei wird hier nicht öffentlich gespiegelt; die überprüften technischen Eigenschaften werden bereitgestellt.

## 4. Schluss eines Prüfschritts ist nicht Abschluss des gesamten Systems

| Prüfschritt | Nachweis | Verantwortlicher Folgepunkt |
|---|---|---|
| Definierter Archivbestand | 1.015 Dateieinträge; 51 bytegleiche öffentliche Treffer | Publikationsfreigabe/inhaltliche Zuordnung für verbleibende Dateien; keine privaten Rohdaten publizieren |
| TWK Quelldokumente | 56/56 Hashes, Original-Links | Entscheidungs-, Mess- und Wirkungsregister aufbauen |
| TWK Textzugang | 55 Textauslesungen + OCR für siebenseitige Geschäftsordnung | OCR-Originalvergleich, semantische Prüfung |
| TWK Erstscreening | 55/55 Protokolle, 36 Suchklassen, 963 Treffer | vollständige stoffbezogene Auswertung und lokale Messdaten |
| Frequenzdatei | Original wiederbeschafft; stabile private Kopie | Erzeugungsverfahren, zusätzliche Dateien und Rechteprüfung; klinische Forschung getrennt |
| Rosenburg-/RKI-Versand | aktuelle Suchabfragen in erreichbaren Mailkonten ohne eindeutigen eigenen Versandbeleg | Entwürfe und Adressaten in geschütztem Vorgang prüfen; kein Versand behauptet oder ausgelöst |
| Gesprächsbestand | ein konkreter früherer Dateiverweis erfolgreich genutzt | vollständige Export-/Chat-/Anlagen- und Speicherabdeckung noch nicht bestätigt |
| FIN-01/FIN-02 | vorhandene Finanzgrundarbeit und Vier-Spalten-Modell in V38 | kausale reale Kosten- und Empfängerzuordnung, keine neue Grundrecherche |
| Raspberry/STA | eigener autorisierter Arbeitsstrang | Solver-/Datentransfer-Nachweis getrennt, kein erfolgreicher Komplettlauf behauptet |

Fortführung: jede Lücke mit genauem Prüfgegenstand, Beleg, tatsächlich erreichbarem nächsten Schritt und Zuständigkeit; erfolgreiche Prüfungen nicht neu beginnen; fehlgeschlagene Abrufe mit einer alternativen autorisierten Quelle versuchen. Keine Garantie vollständiger Information außerhalb des abgegrenzten, erreichbaren Bestands; kein Schluss auf Absicht allein aus Unvollständigkeit.
