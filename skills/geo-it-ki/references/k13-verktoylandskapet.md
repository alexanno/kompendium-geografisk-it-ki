<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 13. Verktøylandskapet

*Del IV · Verktøy og arkitektur*

> **Kort sagt:**
> - Fem kategorier: desktop-GIS, web-GIS/plattformer, kartservere, databaser, kommandolinje og biblioteker. De overlapper.
> - Velg kategori ut fra oppgaven. Tre spørsmål: hvor store er dataene, hvor ofte skal det gjøres, hvem skal bruke resultatet?
> - Velg det enkleste verktøyet som løser oppgaven. Åpen kildekode ≠ gratis drift.

## 13.1 Velg kategori ut fra oppgaven

| Jeg vil … | Start med | Fordi |
|---|---|---|
| undersøke et ukjent datasett visuelt | Desktop-GIS | Raskt og visuelt, uten kode |
| lage et kart å dele | Web-GIS-plattform | Enkel deling via web |
| gjøre data tilgjengelig som tjeneste | Kartserver | Standardiserte grensesnitt |
| kjøre samme analyse på millioner av objekter eller gjenta den ukentlig | Database (SQL) | Skalerer, spørringen dokumenterer analysen |
| konvertere mange filer / automatisere | Kommandolinje (GDAL) | Kan gjentas og skriptes |
| lage egen kartapp | JavaScript-bibliotek (MapLibre) | Full kontroll |
| analysere stedfestede data sammen med tabeller og statistikk | Python (geopandas, DuckDB) | Kombineres med øvrig dataanalyse |

**Tre spørsmål:** (1) *Størrelse*: tusenvis av objekter går i nesten alt, millioner peker mot database eller GeoParquet. (2) *Hyppighet*: én gang = klikk i GIS, gjentatt = skript/SQL. (3) *Brukere*: bare deg, kolleger eller bredt publikum?

## 13.2 Desktop-GIS

| Programvare | Lisens | Hovedbruk |
|---|---|---|
| [QGIS](https://qgis.org/) | Åpen (GPL) | Fullverdig GIS med plugins og Python. Standardverktøyet i dette kompendiet. |
| [ArcGIS Pro](https://www.esri.com/en-us/arcgis/products/arcgis-pro/overview) | Kommersiell (Esri) | Esri-økosystemet. I Norge selges og støttes av Geodata AS. |
| [Norkart GISLINE](https://www.norkart.no/) | Kommersiell | Kommunal kart- og planforvaltning, ofte koblet til Matrikkelen |
| [Norconsult WinMap](https://www.norconsult.no/) | Kommersiell | Teknisk infrastruktur (vann/avløp, veg, eiendom) |
| [AutoCAD Map 3D](https://www.autodesk.com/products/autocad/included-toolsets/autocad-map-3d) | Kommersiell (Autodesk) | CAD-basert GIS |

## 13.3 Web-GIS og kartplattformer

| Programvare | Lisens | Hovedbruk |
|---|---|---|
| [GeoLibre](https://geolibre.app/) | Åpen | Nettleserbasert GIS; leser skybaserte formater og kjører spatial SQL i nettleseren |
| [ArcGIS Online](https://www.arcgis.com/) | Kommersiell | Kart, apper og dashboards uten egen serverdrift |
| [Felt](https://felt.com/) | Kommersiell, gratisnivå | Samarbeidskart |
| [Mapbox](https://www.mapbox.com/) | Kommersiell, gratisnivå | Utviklerplattform: fliser, stiler, søk, ruting |
| [CARTO](https://carto.com/) | Kommersiell | Analyse/visualisering oppå skydatabaser (BigQuery, Snowflake, Databricks) |
| [Kepler.gl](https://kepler.gl/) | Åpen (MIT) | Store punkt- og bevegelsesdata i nettleseren |

## 13.4 Kartservere og tjenester

| Programvare | Lisens | Hovedbruk |
|---|---|---|
| [GeoServer](https://geoserver.org/) | GPL | Java-kartserver; WMS, WFS, WCS, WMTS fra filer og databaser |
| [MapServer](https://mapserver.org/) | MIT-stil | Rask kartserver (C), tekstfilkonfig; WMS og WFS |
| [QGIS Server](https://docs.qgis.org/latest/en/docs/server_manual/) | GPL | Publiserer QGIS-prosjekt som WMS/WFS/OGC API med samme symbolikk |
| [MapProxy](https://mapproxy.org/) | Apache | Cache/proxy foran andre tjenester; gjør en treg WMS rask som WMTS |
| [pygeoapi](https://pygeoapi.io/) | MIT | Python-server for OGC API (Features, Tiles, Records, Processes) |
| [pg_featureserv](https://github.com/CrunchyData/pg_featureserv) / [pg_tileserv](https://github.com/CrunchyData/pg_tileserv) | Apache | PostGIS-tabell til OGC API Features / vektorfliser |
| [Martin](https://maplibre.org/martin/) | Apache | Vektorfliser fra PostGIS, PMTiles, MBTiles |
| [TiTiler](https://developmentseed.org/titiler/) | MIT | Rasterfliser on-demand fra COG |
| [ArcGIS Enterprise](https://www.esri.com/en-us/arcgis/products/arcgis-enterprise/overview) | Kommersiell | Esris serverplattform for egen drift |

## 13.5 Slik velger du

- Åpen kildekode er ikke det samme som gratis drift: du sparer lisens, men betaler med tid til installasjon, oppdatering og sikkerhet.
- Kommersielle plattformer gir mindre drift og støtte, men binder deg til en leverandør. Sjekk prisnivå og hvilke formater du kan ta med ut igjen.
- Mange norske virksomheter har allerede en plattform (Geodata AS/Esri, Norkart). Undersøk hva dere har før dere velger nytt.

*Priser, gratisnivåer og funksjoner endres raskt; sjekk leverandørens egne sider.*

> **Oppgaver:** se [vedlegg A, kapittel 13](vedlegg-a-oppgaver.md) (velg kategori for dine egne oppgaver, GeoLibre, WMTS i QGIS).

> **Kilder:** [QGIS User Guide](https://docs.qgis.org/latest/en/docs/user_manual/index.html), [GeoLibre Tutorials](https://geolibre.app/tutorials/), [OSGeo: Software projects](https://www.osgeo.org/projects/), [GeoServer](https://docs.geoserver.org/), [QGIS Server](https://docs.qgis.org/latest/en/docs/server_manual/) og [pygeoapi](https://docs.pygeoapi.io/)-dokumentasjon, [Awesome Geospatial](https://github.com/sacridini/Awesome-Geospatial), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/). Rød (2023).
