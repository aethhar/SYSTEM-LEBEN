# SYSTEM LEBEN — ACT IN THE BEST INTEREST OF LIFE

Offenes Forschungsarchiv zu Umwelt, Gesundheit, Biodiversität und überprüfbarer Wirksamkeit von Schutzmaßnahmen. Eigeninitiierte Untersuchung; keine behördliche, medizinische oder rechtliche Begutachtung.

## Forschungsziel: Warum SYSTEM LEBEN?

SYSTEM LEBEN untersucht nicht nur einzelne Umweltmesswerte, sondern die gesamte Wirkungskette zwischen vorhandenem Wissen, industriellen Stoffströmen, Umweltbelastung, Gesundheit und Entwicklung, wirtschaftlichen Interessen, institutioneller Verantwortung und tatsächlicher Schutzwirkung.

Die zentrale Frage lautet: **Wo und warum gehen auf dem Weg vom wissenschaftlichen Wissen über gesetzliche Vorgaben, Finanzierung und Umsetzung bis zur messbaren Wirkung notwendige Informationen oder Schutzmaßnahmen verloren?** Historische Verantwortung, mögliche Interessenkonflikte und diagnostische Lücken werden als konkrete, überprüfbare Forschungsfragen bearbeitet. Die Untersuchung trennt nachgewiesene Zusammenhänge von Hypothesen und berücksichtigt Gegenbelege.

**[STATE OF KNOWING — Forschungsprogramm, Systemkarte und 12 miteinander verbundene Untersuchungsfelder](analysis/STATE_OF_KNOWING.md)**

Das gemeinsame Prinzip ist SOLL – IST – WIRKUNG – KONTROLLE – KORREKTUR, über den gesamten Lebenszyklus einer Maßnahme. Die nachfolgenden Datensätze bilden erste Belegbausteine, nicht den gesamten Forschungsstand.


**[Historische Verantwortung — Menschenversuche, Reichsbahn, Zementindustrie und Nummernregister](analysis/HISTORISCHE_VERANTWORTUNG.md)**: Quellenregister mit Originaldigitalisaten, Archivsignaturen, belegten Verflechtungen und offenen Einzelfallnachweisen.

**[Korrespondenzregister – Anfragen, Antworten und offene Nachweise](correspondence/README.md)**

**[Forschungsethik, Eigentum, institutionelle Verantwortung und Transparenz](analysis/FORSCHUNGSETHIK_RECHTE_TRANSPARENZ.md)** – ergänzende Forschungsfragen zu I.G. Farben, medizinischer Dokumentation, Rotem und Grünem Kreuz, Vermögensentzug und Kontrollmechanismen.

## Urheberschaft und Zitierweise

Initiatorin und Herausgeberin des Forschungsarchivs: Janine Geßner · [ORCID 0009-0000-0017-552X](https://orcid.org/0009-0000-0017-552X). Zusammenstellung und technische Auswertung mit KI-Unterstützung. Die Urheberschaft der Originaldaten verbleibt bei den jeweiligen Quellenautoren (siehe DATA_SOURCES.csv). Zitierinformationen: [CITATION.cff](CITATION.cff).

## Daten herunterladen

- [NRW Staubdeposition 1996–2024: 29 unveränderte Excel-Originale](data/original/nrw-deposition/)
- [Hallmann et al. 2017: drei unveränderte Supplement-Dateien](data/original/hallmann-2017/)
- [Schwebfliegen im Wahnbachtal: sechs Originaldateien zu 1989 und 2014](data/original/hallmann-hoverflies-2020/) (Zenodo, 2020)
- [NRW: vorhandene Auswertungen 2019–2024](data/derived/nrw-deposition/)
- [Quellen, Nutzungsrechte, Prüfsummen](DATA_SOURCES.csv)
- [SHA-256](SHA256SUMS.txt)
- [Methoden und Rechenweg](methods/)

Alle Dateien sind auch über Code → Download ZIP gemeinsam abrufbar. Die Originaldaten wurden nicht umgeschrieben. Die Auswertungsdateien sind davon getrennt.

## Vergleich: SOLL – IST – WIRKUNG

[Erster systemübergreifender Vergleich und Prüfraster](analysis/SOLL_IST_WIRKUNG.md): historische Ausgangslage, Schutzauftrag, Finanzierung, Umsetzung und messbare Wirkung.

## Quellen und Beleggrenzen

Hallmann et al. (2017), PLOS ONE, DOI [10.1371/journal.pone.0185809](https://doi.org/10.1371/journal.pone.0185809), Creative Commons Attribution License. Die Dateien S003–S005 sind Supplemente der Originalstudie. NRW: LANUK NRW, OpenGeodata NRW, Datenlizenz Deutschland Zero 2.0. Quellen und individuelle Hashes stehen im Datenregister.

Die Messreihen erlauben keine unmittelbare Ableitung individueller Krankheitsursachen oder die Feststellung von Rechtsverstößen. Fehlende Werte sind nicht gleich Null. Stationswechsel, Messverfahren, Grenzwertbezug und Exposition müssen gesondert geprüft werden.

## Reproduktion

Python 3, Standardbibliothek: im Repository-Wurzelverzeichnis:

    python3 methods/nrw_standortpanel.py > panel_recomputed.csv
    shasum -a 256 -c SHA256SUMS.txt

Das Standortpanel verwendet nur ortsstabile Stationen und vollständige Reihen je Stoff 2019–2024. Die Parser- und Panel-Dateien wurden für portable Pfade angepasst. Nicht alle archivierten Auswertungen werden durch dieses eine Skript erzeugt.

## Umfang und Rechte

Erster Teilbestand, Stand 17.12.2026. Weitere Themen: industrielle Emissionen, Wasser, Gesundheit und Entwicklung, historische Verantwortung, Finanzströme und Kontrollmechanismen. Weitere Daten werden nach Herkunfts-, Rechte- und Datenschutzprüfung ergänzt. Private Unterlagen, nicht freigegebene Korrespondenz und Dokumente mit ungeklärter Weitergabeberechtigung bleiben außerhalb dieses Archivs. Die Lizenzen der Drittquellen bleiben unverändert. Für eigene Auswertungen ist eine allgemeine Nachnutzungslizenz noch nicht festgelegt. Bitte Quelle und Version nennen.
