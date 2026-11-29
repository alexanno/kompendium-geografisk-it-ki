<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 7. Lagringsformater

> **Kort sagt:**
> - Standardvalg for nye prosjekter: **GeoPackage**. Web og utveksling: **GeoJSON**. Unngå Shapefile i nye prosjekter hvis du kan.
> - SOSI brukes i norsk forvaltning (f.eks. reguleringsplaner til kommunen).
> - Cloud native-formater (FlatGeobuf, GeoParquet, PMTiles, COG) leses direkte fra skylagring uten å laste ned alt.

## 7.1 Rene filformater

| Format | Hva | Bruk når | Vær oppmerksom på |
|---|---|---|---|
| GeoJSON (.geojson) | Tekstbasert JSON, åpen standard (RFC 7946) | Webkart, API-er, utveksling, små datasett | Ingen spatial indeks, tung ved store data. Koordinater lengde/bredde (WGS 84). |
| Shapefile (.shp, .shx, .dbf, .prj) | ESRIs klassiske format; flere filer | Mottaker krever det, eldre kompatibilitet | Maks 2 GB per delfil, feltnavn maks 10 tegn, flere filer som må henge sammen |
| SOSI (.sos) | Norsk tekstbasert utvekslingsformat fra Kartverket (1987): geometri, topologi, kvalitet, koordinatsystem, attributter, metadata | Norsk offentlig forvaltning, f.eks. reguleringsplaner | Norsk-spesifikt; krever riktig SOSI-versjon og objektkatalog. Har GML-realisering. |
| GML (.gml) | XML-basert OGC-standard | Utveksling mellom systemer og OGC-tjenester | Omstendelig, store filer |
| KML (.kml, .kmz) | XML for visning (Google Earth), OGC-standard | Dele enkle visninger | Laget for visning, ikke analyse |

## 7.2 Fildatabaser

| Format | Hva | Bruk når | Vær oppmerksom på |
|---|---|---|---|
| GeoPackage (.gpkg) | OGC-standard på SQLite; flere lag, rastertiles og tabeller i én fil | Standardvalget for nye prosjekter, QGIS, feltarbeid, mobil | Mange samtidige lesere, men bare én skriver om gangen |
| File Geodatabase (.gdb) | Esris fildatabase (mappe) med domener og relasjonsklasser | ArcGIS Pro og Esris datamodell-funksjoner | Esri-eid, ikke åpen standard; GDAL leser/skriver via OpenFileGDB |

## 7.3 Cloud native geospatial (vektor)

Formater laget for objektlagring i skyen, lest via forespørsler om bare de delene du trenger.

| Format | Hva | Bruk når |
|---|---|---|
| FlatGeobuf (.fgb) | Binært vektorformat med innebygd spatial indeks | Distribuere vektordata fra skylagring og lese bare utsnittet, f.eks. i webapper |
| GeoParquet (.parquet) | Kolonnebasert, bygget på Apache Parquet | Analyse av store datasett (DuckDB, dataplattformer) |
| PMTiles (.pmtiles) | Én fil med vektortiler for visualisering | Store kartdatasett i nettleseren fra statisk hosting, uten kartserver |

FlatGeobuf og GeoParquet egner seg best for analyse, PMTiles for visualisering; de supplerer hverandre. For raster er motstykket Cloud Optimized GeoTIFF (COG).

> *[Figur utelatt i tekstutgaven]* **Figur 11.** **Hvilket format til hvilken oppgave?** En forenklet huskeregel basert på tabellene over.

> **Utdypning fra nett (ikke fra grunnmaterialet):** Rask beslutningsregel: *Levere til kommunen?* SOSI/GML (etter kommunens krav). *Vise på nett?* GeoJSON for små data, PMTiles/vektortiler for store. *Analysere stort datasett?* GeoParquet. *Dele ett datasett mellom GIS-brukere?* GeoPackage. Enhver GDAL-støttet konvertering gjøres med `ogr2ogr` ([kapittel 14](k14-kommandolinje-og-biblioteker.md)).

> **Oppgaver:** se [vedlegg A, kapittel 7](vedlegg-a-oppgaver.md) (format-konvertering og valg av format).

> **Kilder:** [OGC GeoPackage Encoding Standard (1.4)](https://docs.ogc.org/is/12-128r19/12-128r19.html), [RFC 7946: GeoJSON](https://datatracker.ietf.org/doc/html/rfc7946), [Kartverket: SOSI](https://www.kartverket.no/geodataarbeid/Standarder/SOSI/), [Cloud-Native Geospatial: Where is COG for Vector?](https://cloudnativegeo.org/blog/2023/10/where-is-cog-for-vector/), [GDAL: vector drivers](https://gdal.org/drivers/vector/), [Mapscaping: Shapefiles vs. GeoPackage](https://mapscaping.com/shapefiles-vs-geopackage/), [Cloud Optimized GeoTIFF](https://cogeo.org/), [FlatGeobuf](https://flatgeobuf.org/), [GeoParquet](https://geoparquet.org/), [PMTiles](https://docs.protomaps.com/pmtiles/). Rød (2023), kap. 2.1 og 7.
