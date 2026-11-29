<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 10. Geografiske operasjoner

> **Kort sagt:**
> - Seks operasjoner dekker mesteparten av geografisk databehandling: buffer, klipp, romlig kobling, nærhet, aggregering og overlay.
> - Bruk et projisert koordinatsystem i meter før du måler (EPSG:25832/25833).
> - Clip beholder bare A sine attributter, intersection/union kombinerer A og B, difference gir A minus B.
> - Samme operasjoner finnes i QGIS, SQL (DuckDB/PostGIS), geopandas og ogr2ogr.

## 10.1 Seks operasjoner

| Operasjon | Spørsmål | Eksempel | Pass opp | QGIS / GeoPandas |
|---|---|---|---|---|
| 1. Buffer | Hva ligger innenfor en avstand fra et objekt? | 100-metersbeltet langs sjøen og byggegrenser langs vassdrag som kommunen fastsetter (plan- og bygningsloven § 1-8) | Enheten er CRS-ets enhet. Overlappende buffere kan slås sammen. | Buffer / `buffer()` |
| 2. Klipp | Gi meg bare delen av laget innenfor dette området | Vegnett klippet til én kommune | Bare lagets egne attributter beholdes | Clip / `clip()` |
| 3. Romlig kobling | Hvilke egenskaper har stedet objektet ligger på? | Hvilken kommune ligger hvert bygg i? | Et objekt kan treffe flere områder og gi flere rader; velg riktig relasjon (innenfor, krysser, berører) | Join attributes by location / `sjoin()` |
| 4. Nærhet | Hva er nærmest / innenfor X meter? | Nærmeste brannstasjon fra en bolig | Luftlinje er ikke veilengde; store data trenger romlig indeks | Join attributes by nearest / `sjoin_nearest()` |
| 5. Aggregering | Hvor mange/mye i hvert område? Kan områder slås sammen? | Antall bygg og areal per grunnkrets; dissolve til kommuner | Koble til riktig område før telling; grensekryssende objekter kan telles flere ganger | Count points in polygon, Dissolve / `groupby()`, `dissolve()` |
| 6. Overlay | Hvordan overlapper to lag? | Hvilke deler av hver eiendom ligger i en faresone | Resultatet får attributter fra begge lag og deles i biter; regn ut areal på nytt | Intersection / `overlay()` |

> *[Figur utelatt i tekstutgaven]* **Figur 14.** **De seks operasjonene** som små skisser. Nesten all geografisk analyse er satt sammen av disse byggeklossene.

## 10.2 Klipp, intersect eller overlay?

| Operasjon | Du får | Attributter fra | Bruk når |
|---|---|---|---|
| Clip | Delene av A innenfor B | Bare A | Utsnitt av A |
| Intersection | Områder der A og B overlapper | A og B | Hvor og hvor mye de overlapper |
| Union | Alt fra A og B, delt opp ved overlapp | A og B | Samle to områdelag |
| Difference | Delene av A som ikke ligger i B | Bare A | Det som ligger utenfor, f.eks. bygg utenfor faresone |

I QGIS: Vector → Geoprocessing Tools. I GeoPandas heter tre av dem `overlay()` med `how="intersection" | "union" | "difference" | …`, mens `clip()` er egen funksjon.

> *[Figur utelatt i tekstutgaven]* **Figur 15.** **Mengdeoperasjoner.** Forskjellen er hva du får tilbake og hvilke attributter som følger med.

## 10.3 Tekniske eksempler

Eksemplene bruker syntetiske data i EPSG:25833 rundt Kristiansand. Datasettene ligger i mappen [`eksempeldata/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) i repoet IS930-forelesningsdev (bygg, vassdrag, kommuner, grunnkrets, brannstasjon, eiendom, faresone). Last ned filene til en egen mappe, og kjør eksemplene derfra.

### SQL (DuckDB; samme ST_-funksjoner i PostGIS)

```
INSTALL spatial; LOAD spatial;

-- 1 Buffer: 100 m rundt vassdrag
SELECT navn, ST_Buffer(geom, 100) AS geom FROM st_read('vassdrag.gpkg');

-- 2 Klipp: vassdrag innenfor Kristiansand
SELECT v.navn, ST_Intersection(v.geom, k.geom) AS geom
FROM st_read('vassdrag.gpkg') v, st_read('kommuner.gpkg') k
WHERE k.kommunenavn = 'Kristiansand' AND ST_Intersects(v.geom, k.geom);

-- 3 Romlig kobling: hvilken kommune ligger hvert bygg i?
SELECT b.bygg_id, k.kommunenavn
FROM st_read('bygg.gpkg') b JOIN st_read('kommuner.gpkg') k ON ST_Within(b.geom, k.geom);

-- 4 Nærhet: nærmeste brannstasjon og avstand
SELECT b.bygg_id, s.navn, ST_Distance(b.geom, s.geom) AS meter
FROM st_read('bygg.gpkg') b,
     LATERAL (SELECT navn, geom FROM st_read('brannstasjon.gpkg') s
              ORDER BY ST_Distance(b.geom, s.geom) LIMIT 1) s;

-- 5 Aggregering + dissolve
SELECT g.grunnkretsnummer, count(*) AS antall_bygg, sum(b.bruksareal) AS sum_areal
FROM st_read('bygg.gpkg') b JOIN st_read('grunnkrets.gpkg') g ON ST_Within(b.geom, g.geom)
GROUP BY g.grunnkretsnummer;
SELECT kommunenummer, ST_Union_Agg(geom) AS geom FROM st_read('grunnkrets.gpkg') GROUP BY kommunenummer;

-- 6 Overlay: andel av hver eiendom i faresonen
SELECT e.gnr_bnr, ST_Area(ST_Intersection(e.geom, f.geom)) / ST_Area(e.geom) AS andel
FROM st_read('eiendom.gpkg') e JOIN st_read('faresone.gpkg') f ON ST_Intersects(e.geom, f.geom);
```

To fallgruver i eksemplene over: et punkt som ligger *nøyaktig på grensen* mellom to flater gir treff på begge med `ST_Intersects`, men ingen treff med `ST_Within` eller `ST_Contains`. Og en `JOIN` (inner join) tar bare med rader som har treff, så eiendommer uten bygg faller ut av resultatet; bruk `LEFT JOIN` hvis du vil ha dem med og null som antall. Hvis du kobler flater mot flater (ikke punkter), bruk gjerne `ST_PointOnSurface` på den ene for å unngå at et objekt som krysser en grense telles to ganger.

### Python (geopandas)

```
import geopandas as gpd
bygg = gpd.read_file("bygg.gpkg"); vassdrag = gpd.read_file("vassdrag.gpkg")
kommuner = gpd.read_file("kommuner.gpkg"); brann = gpd.read_file("brannstasjon.gpkg")
grunnkrets = gpd.read_file("grunnkrets.gpkg")
eiendom = gpd.read_file("eiendom.gpkg"); faresone = gpd.read_file("faresone.gpkg")
print(bygg.crs)  # sjekk koordinatsystemet først

buffer   = vassdrag.buffer(100)                                                # 1
klipp    = gpd.clip(vassdrag, kommuner[kommuner.kommunenavn == "Kristiansand"]) # 2
kobling  = gpd.sjoin(bygg, kommuner[["kommunenavn", "geometry"]], predicate="within")  # 3
naermeste = gpd.sjoin_nearest(bygg, brann[["navn", "geometry"]], distance_col="meter") # 4
per_krets = (gpd.sjoin(bygg, grunnkrets, predicate="within")                  # 5
             .groupby("grunnkretsnummer")
             .agg(antall_bygg=("bygg_id", "size"), sum_areal=("bruksareal", "sum")))
kommuner_av_krets = grunnkrets.dissolve(by="kommunenummer")                    # 5 dissolve
overlay = gpd.overlay(eiendom, faresone, how="intersection")                   # 6
```

### Kommandolinje (ogr2ogr; best til buffer, klipp, dissolve)

```
ogrinfo -so kommuner.gpkg kommuner      # geometrikolonne og CRS

ogr2ogr -f GPKG buffer.gpkg vassdrag.gpkg -dialect sqlite \
  -sql "SELECT navn, ST_Buffer(geom, 100) AS geom FROM vassdrag"

ogr2ogr -f GPKG klippet.gpkg vassdrag.gpkg -clipsrc kommuner.gpkg \
  -clipsrclayer kommuner -clipsrcwhere "kommunenavn = 'Kristiansand'"

ogr2ogr -f GPKG kommuner_av_krets.gpkg grunnkrets.gpkg -dialect sqlite \
  -sql "SELECT kommunenummer, ST_Union(geom) AS geom FROM grunnkrets GROUP BY kommunenummer"
```

> **Oppgaver:** se [vedlegg A, kapittel 10](vedlegg-a-oppgaver.md).

> **Kilder:** [QGIS Training Manual: Vector Analysis](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/index.html), [QGIS: Vector overlay](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html), [GeoPandas: set operations](https://geopandas.org/en/stable/docs/user_guide/set_operations.html), [DuckDB spatial: funksjoner](https://duckdb.org/docs/stable/core_extensions/spatial/functions.html), Essentials of GIS: [Geospatial Analysis I](https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s11-geospatial-analysis-i-vector-o.html). Plan- og bygningsloven [§ 1-8](https://lovdata.no/lov/2008-06-27-71/§1-8).
