<!-- Generert fra docs/index.html. Ikke rediger her. -->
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

Fra GDAL 3.11 finnes også en samlet kommando (`gdal vector convert`, `gdal raster info`); de klassiske kommandoene over fungerer i alle versjoner. På Windows brukes OSGeo4W Shell (følger med QGIS), på Mac `brew install gdal`. Buffer, klipp og dissolve med `ogr2ogr` står i [kapittel 10.3](k10-geografiske-operasjoner.md). Se [ogr2ogr-dokumentasjonen](https://gdal.org/en/stable/programs/ogr2ogr.html).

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

> **Oppgaver:** se [vedlegg A, kapittel 14](vedlegg-a-oppgaver.md) (ogrinfo/ogr2ogr, geopandas med uv, Turf.js).

> **Kilder:** [GDAL: ogr2ogr](https://gdal.org/en/stable/programs/ogr2ogr.html), [GeoPandas: Getting started](https://geopandas.org/en/stable/getting_started.html), [Geographic Data Science with Python](https://geographicdata.science/book/) (Rey, Arribas-Bel og Wolf), [uv-dokumentasjon](https://docs.astral.sh/uv/), [MapLibre GL JS-dokumentasjon](https://maplibre.org/maplibre-gl-js/docs/). Flere GDAL-oppgaver: [GDAL og ogr2ogr: tutorial](https://github.com/alexanno/GeografiskAI_UiA_IS-218/blob/main/V2025/03-Geografiske%20informasjonssystemer/tutorials.md#gdal-og-ogr2ogr).
