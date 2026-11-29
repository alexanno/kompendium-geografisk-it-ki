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

> **Oppgaver:** se vedlegg A, kapittel 13 (velg kategori for dine egne oppgaver, GeoLibre, WMTS i QGIS).

> **Kilder:** [QGIS User Guide](https://docs.qgis.org/latest/en/docs/user_manual/index.html), [GeoLibre Tutorials](https://geolibre.app/tutorials/), [OSGeo: Software projects](https://www.osgeo.org/projects/), [GeoServer](https://docs.geoserver.org/), [QGIS Server](https://docs.qgis.org/latest/en/docs/server_manual/) og [pygeoapi](https://docs.pygeoapi.io/)-dokumentasjon, [Awesome Geospatial](https://github.com/sacridini/Awesome-Geospatial), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/). Rød (2023).


---

# 14. Kommandolinje og biblioteker

> **Kort sagt:**
> - Kode og kommandolinje gjør arbeid repeterbart, delbart og kvalitetssikret. Her er KI-agenter mest nyttige.
> - [GDAL](https://gdal.org/) (`ogr2ogr`, `gdal_translate`, `gdalwarp`) ligger under de fleste GIS-verktøy.
> - Python: geopandas, shapely, pyproj, rasterio, duckdb. JavaScript: MapLibre GL JS, Leaflet, OpenLayers, Turf.js.
> - `uv` lar deg kjøre Python-eksempler uten å sette opp miljø.

Kapittelet er et oversiktskart og en «kokebok» over verktøyene, ikke en kodeopplæring. Eksemplene bruker datasettene i [eksempeldata](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata).

## 14.1 GDAL og ogr2ogr

| Oppgave | Kommando |
|---|---|
| Se hva som ligger i en fil | `ogrinfo -so -al kommuner.gpkg` |
| Konvertere format | `ogr2ogr kommuner.geojson kommuner.gpkg` |
| Reprojisere | `ogr2ogr -t_srs EPSG:4326 bygg_4326.gpkg bygg.gpkg` |
| Filtrere på attributt | `ogr2ogr -where "bruksareal > 300" store_bygg.gpkg bygg.gpkg` |
| Rektangulært utsnitt | `ogr2ogr -spat 80000 6460000 90000 6470000 utsnitt.gpkg bygg.gpkg` |
| FlatGeobuf for web | `ogr2ogr bygg.fgb bygg.gpkg` |
| Laste inn i PostGIS | `ogr2ogr -f PostgreSQL PG:"dbname=gis user=bruker" bygg.gpkg -nln bygg` |
| Raster til COG | `gdal_translate -of COG inn.tif ut.tif` |
| Reprojisere raster | `gdalwarp -t_srs EPSG:25833 inn.tif ut.tif` |

Fra GDAL 3.11 finnes også en samlet kommando (`gdal vector convert`, `gdal raster info`); de klassiske kommandoene over fungerer i alle versjoner. På Windows brukes OSGeo4W Shell (følger med QGIS), på Mac `brew install gdal`. Buffer, klipp og dissolve med `ogr2ogr` står i kapittel 10.3. Se [ogr2ogr-dokumentasjonen](https://gdal.org/en/stable/programs/ogr2ogr.html).

## 14.2 Andre kommandolinjeverktøy

- **[PROJ](https://proj.org/)** (`projinfo`, `cs2cs`): slå opp og transformere koordinatsystemer.
- **[DuckDB](https://duckdb.org/)**: SQL på filer, som CLI eller bibliotek.
- **[osm2pgsql](https://osm2pgsql.org/)**: OSM inn i PostGIS. **[osmium](https://osmcode.org/osmium-tool/)**: filtrere/klippe OSM-filer (for eksempel alle veier i en kommune).
- **[tippecanoe](https://github.com/felt/tippecanoe)** og **[pmtiles](https://docs.protomaps.com/pmtiles/cli)**: gjøre store datasett om til én fil for statiske kart.
- **[qgis_process](https://docs.qgis.org/latest/en/docs/user_manual/processing/standalone.html)**: kjøre QGIS-analyser fra terminalen.

## 14.3 Python-biblioteker

| Bibliotek | Hva | Typisk bruk |
|---|---|---|
| [geopandas](https://geopandas.org/) | Tabeller med geometri (pandas) | Lese, analysere, skrive; dekker alle seks operasjoner |
| [shapely](https://shapely.readthedocs.io/) | Geometrier og -operasjoner | Buffer, skjæring, avstand |
| [pyproj](https://pyproj4.github.io/pyproj/) | Koordinatsystemer | Reprojisere |
| [pyogrio](https://pyogrio.readthedocs.io/) | Rask lesing/skriving via GDAL | Store filer |
| [rasterio](https://rasterio.readthedocs.io/) | Raster | GeoTIFF, COG, høydemodeller |
| [duckdb](https://duckdb.org/docs/stable/clients/python/overview.html) | SQL på geodata | GeoParquet og GeoPackage |
| [h3](https://uber.github.io/h3-py/) | Heksagonalt rutenett | Aggregere punkter til like celler |
| [osmnx](https://osmnx.readthedocs.io/) | Vegnett og bygg fra OSM | Nettverksanalyse |
| [leafmap](https://leafmap.org/) | Interaktive kart i notebooks | Vise data mens du analyserer |

## 14.4 JavaScript-biblioteker

| Bibliotek | Hva / bruk |
|---|---|
| [MapLibre GL JS](https://maplibre.org/) | Åpen vektorkart med WebGL; moderne, raske kartapper |
| [OpenLayers](https://openlayers.org/) | Fullverdig; WMS, WMTS, WFS, mange koordinatsystemer |
| [Leaflet](https://leafletjs.com/) | Enkelt og lett; markører og GeoJSON |
| [Turf.js](https://turfjs.org/) | Geografisk analyse i nettleseren (buffer, skjæring, nærmeste punkt) |
| [proj4js](http://proj4js.org/) | Koordinatomregning i nettleseren |
| [deck.gl](https://deck.gl/) | WebGL for store datasett |
| [DuckDB-WASM](https://duckdb.org/docs/stable/clients/wasm/overview.html) | DuckDB i nettleseren; SQL på GeoParquet uten backend |

Nettleseren laster ikke moduler fra `file://`, så kartsider med `import` må åpnes via lokal server: `uv run python -m http.server 8000`.

## 14.5 Kom i gang uten oppsett: uv

[uv](https://docs.astral.sh/uv/) henter pakkene en kommando trenger, uten at du setter opp et miljø på forhånd. Pakkene mellomlagres, så de gjenbrukes neste gang:

```
uv run --with geopandas --with pyogrio python eksempel.py
uv run --with duckdb python -c "import duckdb; duckdb.sql('SELECT 42 AS svar').show()"
```

> **Oppgaver:** se vedlegg A, kapittel 14 (ogrinfo/ogr2ogr, geopandas med uv, Turf.js).

> **Kilder:** [GDAL: ogr2ogr](https://gdal.org/en/stable/programs/ogr2ogr.html), [GeoPandas: Getting started](https://geopandas.org/en/stable/getting_started.html), [Geographic Data Science with Python](https://geographicdata.science/book/) (Rey, Arribas-Bel og Wolf), [uv-dokumentasjon](https://docs.astral.sh/uv/), [MapLibre GL JS-dokumentasjon](https://maplibre.org/maplibre-gl-js/docs/). Flere GDAL-oppgaver: [GDAL og ogr2ogr: tutorial](https://github.com/alexanno/GeografiskAI_UiA_IS-218/blob/main/V2025/03-Geografiske%20informasjonssystemer/tutorials.md#gdal-og-ogr2ogr).


---

# 15. Arkitekturer og stack-valg

> **Kort sagt:**
> - Fire mønstre: frontend-only, frontend + backend-API (+ PostGIS), 3-lags med kartserver, og caching/tile-pyramider.
> - Hovedregel: velg det enkleste mønsteret som løser oppgaven. Mønstrene kan kombineres.
> - Frontend-only er ikke «uten backend»: du er klient i andres 3-lags arkitektur. Alt er offentlig, så aldri hemmelige nøkler.
> - Én HTML-fil eller kompilert løsning? Behov for å skrive data, skjule noe eller styre tilgang krever backend.

## 15.1 Fire mønstre

| Mønster | Skisse | Passer når | Passer ikke når | Eksempel |
|---|---|---|---|---|
| 1. Frontend-only | Nettleser → andres tjenester / egne statiske filer | Åpne data, prototyper, enkel publisering uten drift | Du må skrive data, holde noe hemmelig, styre tilgang | Frontend-only kartapp |
| 2. Frontend + API (+ PostGIS) | Nettleser → API → database | Data som endres, egne spørringer, skjule nøkler/passord | Statiske filer holder | [postgis-sql-api](https://github.com/alexanno/postgis-sql-api) |
| 3. 3-lags med kartserver | Klient → kartserver → database/filer | Mange ulike klienter via standardtjenester | Liten app for få brukere | Geonorge, GeoServer + PostGIS |
| 4. Caching og tile-pyramider | Nettleser → cache/CDN → kartserver/fliser | Mange brukere, tunge kart, data endres sjelden | Data endres hele tiden / unike spørringer | Kartverkets fliser, PMTiles |

### 1. Frontend-only

**Variant a:** appen bruker andres tjenester (Kartverket, Geonorge, OSM) – du er klient i deres 3-lags arkitektur. **Variant b (cloud native):** egne filer (PMTiles, COG, GeoParquet) på statisk lagring leses direkte. *Pris:* alt er offentlig (nøkler i kode kan leses av alle), og i variant a er du avhengig av at andre holder tjenestene oppe og beholder vilkårene.

> **Demo/eksempel:** [Frontend-only kartapp](https://alexanno.github.io/is930-demoer/Frontend-only%20kartapp/index.html): én HTML-fil med kartfliser, et WMS-lag og oppslag på stedsnavn, kommune og høyde fra Kartverket, Miljødirektoratet, OSM og Geonorge. Bruker ES-moduler, så åpnes via lokal server.

> *[Figur utelatt i tekstutgaven]* **Figur 21.** Frontend-only kartapp etter et klikk i kartet. Panelet viser URL-ene appen kalte (Geonorges høydedata og kommuneinfo): nettleseren er klient i andres tjenester. Figuren viser: Frontend-only kartapp med Kartverket-kart og oppslag etter klikk.

### 2. Frontend + backend-API + PostGIS

Et API tar imot forespørsler, spør PostGIS og returnerer f.eks. GeoJSON. Nettleseren får aldri databasepassordet. I virkelige løsninger lages faste endepunkter (`/skoler?kommune=4204`) eller ferdige verktøy som [pg_featureserv](https://github.com/CrunchyData/pg_featureserv) eller Supabase (se også [supabase_geojson_sqlapi](https://github.com/alexanno/supabase_geojson_sqlapi)). Å sende fri SQL fra nettleseren er kun egnet i undervisning med en lesebruker.

### 3. 3-lags med kartserver

Presentasjon, logikk og data i hvert sitt lag. Standardtjenester (WMS, WFS, OGC API) lar mange klienter (nettleser, QGIS, andre systemer) bruke samme tjeneste. Slik er Geonorges tjenester bygget. Kostnad: du må selv drifte, oppdatere og sikre serveren.

### 4. Caching og tile-pyramider

Ferdige fliser for alle zoomnivåer (en pyramide) i cache eller CDN slipper serveren å tegne på nytt. Raskt og billig, men best når dataene sjelden endres. Legges som regel oppå mønster 2 eller 3.

> *[Figur utelatt i tekstutgaven]* **Figur 22.** **Fire arkitekturmønstre.** Pilene viser hvem som spør hvem. Mønstrene kan kombineres, for eksempel frontend + API + PostGIS med cache foran.

## 15.2 Velg arkitektur

| Spørsmål | Peker mot |
|---|---|
| Åpne data som sjelden endres? | Frontend-only (evt. cloud native) |
| Må noen endre data, eller noe holdes hemmelig? | Frontend + backend-API |
| Skal mange ulike systemer bruke tjenesten? | 3-lags med standardtjenester |
| Mange brukere eller tunge kart? | Legg til caching |

## 15.3 Stack-valg når en agent skal bygge

| Kriterium | Frontend + backend (kompilert) | Én HTML-fil |
|---|---|---|
| Deploy | Bygg-steg og server/container | Kopier filen til statisk vert |
| Vedlikehold | Mange avhengigheter | Få avhengigheter, all kode i én fil |
| Sikkerhet | Nøkler/passord kan holdes på server | Alt synlig; aldri hemmelige nøkler |
| Datamengde | Store data via database | Små data eller skybaserte formater |
| Hvem kan endre koden? | Utviklere | Alle som kan lese HTML, også agenten |

Den enkleste løsningen som oppfyller kravene vinner. Så snart du trenger å skrive data, skjule en nøkkel eller styre tilgang, trenger du backend.

> **Oppgaver:** se vedlegg A, kapittel 15 (tegn en arkitektur, avhengighet av andres tjenester, velg stack).

> **Kilder:** [MapLibre: Add a WMS source](https://maplibre.org/maplibre-gl-js/docs/examples/add-a-wms-source/), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/), [postgis-sql-api](https://github.com/alexanno/postgis-sql-api) og [supabase_geojson_sqlapi](https://github.com/alexanno/supabase_geojson_sqlapi) (GitHub), [PMTiles-dokumentasjon](https://docs.protomaps.com/pmtiles/), [OSM: bruksregler for fliser](https://operations.osmfoundation.org/policies/tiles/), [Kartverkets WMTS GetCapabilities](https://cache.kartverket.no/v1/wmts/1.0.0/WMTSCapabilities.xml), [AGENTS.md](https://agents.md/), [Claude Code: Best practices](https://code.claude.com/docs/en/best-practices).
