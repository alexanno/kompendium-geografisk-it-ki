<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 8. Databaser og lagringsstrukturer

*Del III · Lagring, tjenester og analyse*

> **Kort sagt:**
> - Spatial SQL er deklarativt, skalerer (romlig indeks) og er overførbart (ST_-funksjoner fra OGC Simple Features).
> - Standard delt geodatabase: PostgreSQL + PostGIS. Raskt analyseverktøy på én maskin: DuckDB.
> - Fil, database eller objektlagring? Velg ut fra hvem som skriver, hvor mange som leser og hvor ofte dataene endres.
> - Cloud native-filer på objektlagring fungerer som en skrivebeskyttet «database» via HTTP range requests.

## 8.1 Hvorfor spatial SQL?

Tre typiske spørringer i PostGIS (tabellnavnene er eksempler):

```
-- PostGIS: bygg innen 100 m fra vassdrag
SELECT b.* FROM bygg b JOIN vassdrag v ON ST_DWithin(b.geom, v.geom, 100);

-- Nærmeste brannstasjon (<-> bruker den romlige indeksen)
SELECT navn FROM brannstasjon
ORDER BY geom <-> ST_SetSRID(ST_MakePoint(88423, 6466808), 25833) LIMIT 1;

-- Antall bygg per kommune
SELECT k.kommunenavn, count(*) FROM bygg b
JOIN kommuner k ON ST_Within(b.geom, k.geom) GROUP BY k.kommunenavn;
```

## 8.2 Databaser med geografisk støtte

| Database | Type | Skalerer til | Lisens | Bruk når |
|---|---|---|---|---|
| [PostgreSQL + PostGIS](https://postgis.net/) | Databaseserver | Store data, mange brukere | Åpen kildekode | Delte geodatabaser med oppdateringer |
| [DuckDB (spatial)](https://duckdb.org/docs/stable/core_extensions/spatial/overview.html) | Innebygd (in-process) på egen maskin | Millioner–milliarder rader | MIT | Rask analyse på GeoParquet/GeoPackage, lokalt eller mot sky |
| SQLite/SpatiaLite + [GeoPackage](https://www.geopackage.org/) | Innebygd fildatabase | Opptil noen GB | Åpen | Én fil å dele, feltarbeid |
| [SQL Server (spatial)](https://learn.microsoft.com/en-us/sql/relational-databases/spatial/spatial-data-sql-server) | Databaseserver (Microsoft) | Store data | Kommersiell | Microsoft-plattform |
| [BigQuery GIS](https://cloud.google.com/bigquery/docs/geospatial-intro) | Skybasert datavarehus | Svært store | Per spørring | Store analyser uten server |
| [Databricks](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-st-geospatial-functions.html) | Skybasert dataplattform | Svært store | Kommersiell | Felles dataplattform; støtter geometrityper og ST_ |
| [Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/real-time-intelligence/map/about-fabric-maps) | Skybasert dataplattform | Svært store | Kommersiell | Microsoft/Azure; Maps in Fabric |

Databricks og Fabric brukes av mange norske virksomheter som felles dataplattform, og geodata er der et tillegg. Sjekk hvilke romlige funksjoner plattformen har før dere planlegger analyser der.

## 8.3 Fil, database eller objektlagring?

| Struktur | Eksempler | Egenskaper | Passer når | Vær oppmerksom på |
|---|---|---|---|---|
| Fil | GeoPackage, GeoParquet, Shapefile | Enkel å dele, ingen server | Dele, arkivere, analysere på én maskin | Vanskelig med flere skrivere; tilgang kun via filrettigheter |
| Database | PostGIS, SQL Server | Flere brukere, transaksjoner, tilgangsstyring, indeks | Data som endres og brukes av mange | Må driftes, sikres og sikkerhetskopieres |
| Objektlagring | S3, Azure Blob, GCS med COG/GeoParquet/PMTiles | Billig, skalerbar, leses via HTTP | Store datasett som sjelden endres og deles bredt | Ingen transaksjoner; tilgang per fil/URL |

To begreper forklarer mye av ytelsen: en **romlig indeks** (R-tre, i PostGIS kalt GiST) finner objekter i et område uten å lese alt; **kolonnebasert lagring** (Parquet) leser bare kolonnene du spør etter.

## 8.4 Cloud native som skrivebeskyttet database

Med HTTP range requests henter klienten bare delene av filen den trenger.

```
INSTALL httpfs; LOAD httpfs;
INSTALL spatial; LOAD spatial;
-- Geometrien er i lengde/bredde (grader), så ST_Area_Spheroid gir m² på kloden (ST_Area ville gitt kvadratgrader)
SELECT name, ST_Area_Spheroid(geometry) AS areal_m2
FROM read_parquet('https://raw.githubusercontent.com/opengeospatial/geoparquet/main/examples/example.parquet')
ORDER BY areal_m2 DESC;
```

| Format | Leser bare … | Typisk «spørring» |
|---|---|---|
| COG | utsnittet og oppløsningen du ber om | Vis satellittbilde i nettleseren |
| PMTiles | flisene som vises | Store kartdata fra statisk hosting |
| FlatGeobuf | objektene innenfor et utsnitt | Hent bygg i et område |
| GeoParquet | kolonnene og radgruppene spørringen trenger | Tell/summer/filtrer med DuckDB |

> *[Figur utelatt i tekstutgaven]* **Figur 12.** **Cloud native.** Klienten leser først filens metadata og henter deretter bare byte-områdene (oransje) som spørringen trenger.

**Begrensninger:** ingen skriving eller oppdatering, ingen transaksjoner, tilgang per fil eller URL (f.eks. tidsbegrensede signerte lenker), og ytelsen avhenger av hvordan filen er bygget.

> **Oppgaver:** se [vedlegg A, kapittel 8](vedlegg-a-oppgaver.md) (spatial SQL i nettleseren og i DuckDB).

> **Kilder:** [PostGIS Introduction (workshop)](https://postgis.net/workshops/postgis-intro/), [PostGIS-dokumentasjon](https://postgis.net/documentation/), [DuckDB spatial extension](https://duckdb.org/docs/stable/core_extensions/spatial/overview.html), [Overture Maps: hente data med DuckDB](https://docs.overturemaps.org/getting-data/duckdb/), [GeoParquet-spesifikasjonen](https://geoparquet.org/), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/), [GeoLibre: Spatial SQL](https://geolibre.app/tutorials/spatial-sql/).
