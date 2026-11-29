<!-- Generert fra docs/index.html. Ikke rediger her. -->
# Eksperimenter og eksempler

*Vedlegg B*

Dette er demoene og eksperimentene kompendiet viser til. De ligger i to åpne repoer. [is930-demoer](https://github.com/alexanno/is930-demoer) inneholder små, frittstående nettsider som kjører rett i nettleseren ([publisert her](https://alexanno.github.io/is930-demoer/)). [IS930-forelesningsdev](https://github.com/alexanno/IS930-forelesningsdev/) inneholder eksempeldata, notebooks og samtaler med en KI-agent.

## B.1 Demoer (is930-demoer)

| Demo | Viser | Kapittel |
|---|---|---|
| [Tabell eller kart?](https://alexanno.github.io/is930-demoer/Tabell%20eller%20kart/index.html) | Samme 59 punkter som WKT-tabell og som kart (smiley) | 1 |
| [AIS-animasjon](https://alexanno.github.io/is930-demoer/AIS-eksempel/ais_animasjon.html) | AIS-signaler time for time, og hull i sporet | 1 |
| [Projeksjonsinstrumentet](https://alexanno.github.io/Projeksjonsinstrumentet/) og [EPSG-guessr](https://alexanno.github.io/Projeksjonsinstrumentet/epsg-guessr.html) | Katalog over projeksjoner, Tissots indikatriks, gjettespill | 2 |
| [Tematisk kartografi](https://alexanno.github.io/is930-demoer/Tematisk%20kartografi/index.html) | Fem metoder (choropleth, proporsjonale sirkler, dot density, kartogram, heatmap) med ekte data | 3 |
| [Fargeskalaer for tematiske kart](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) | Fargeskalaer, klassetall, fargesynssimulering, eksport, og en nedlastbar `Skill.md` | 3, 17 |
| [Økosystemet: gamle kartet](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-gammelt-kart.html) og [soner og kort](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-soner-og-kort.html) | Aktørene i norsk geodataforvaltning | 4 |
| [Ulike bakgrunnskart](https://alexanno.github.io/is930-demoer/Ulike%20bakgrunnskart/index.html) | Ni bakgrunnskart side om side med synkronisert zoom | 3, 5 |
| [Frontend-only kartapp](https://alexanno.github.io/is930-demoer/Frontend-only%20kartapp/index.html) | Én HTML-fil mot Kartverket, Geonorge og OSM, uten backend | 15 |

## B.2 Eksperimenter og eksempeldata (IS930-forelesningsdev)

| Mappe | Innhold | Kapittel |
|---|---|---|
| [`eksempeldata/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) | Syntetiske GeoPackage-filer i EPSG:25833 rundt Kristiansand: bygg, vassdrag, kommuner, grunnkrets, brannstasjon, eiendom, faresone | 6, 10, 14 |
| [`claude-code-eksempler/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/claude-code-eksempler) | Tre samtaler med Claude Code (ogr2ogr, DuckDB, QGIS-prosjekt) som HTML | 17 |
| [`resultater/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/resultater) | Skriptene og SQL-spørringene fra samtalene, og et ferdig QGIS-prosjekt | 10, 17 |
| [`klyngeanalyse/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/klyngeanalyse) | Notebook: kNN, rutetelling, KDE, DBSCAN og k-means på serveringssteder, med PostGIS-ekvivalenter | 12 |
| [`osmnx-demo/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/osmnx-demo) | Notebook: gatenett, vekter, A-til-B, flerstopp, isokroner, betweenness og gateorientering | 11 |
| [`SunRun/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/SunRun) | Notebook: løpeturer med sol som kriterium (solposisjon, bygningsskygge, kostnadsfunksjon) | 11 |

Notebookene har hver sin `pyproject.toml` og `uv.lock`. Kjør dem med `uv` (kapittel 14.5), eller åpne `.ipynb`-filen i VS Code eller Jupyter. Første kjøring henter data fra OpenStreetMap og kan ta flere minutter; svarene lagres lokalt (cache). Data fra OpenStreetMap er © OpenStreetMap-bidragsytere (ODbL), og bakgrunnskart fra Kartverket er CC BY 4.0.
