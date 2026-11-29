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

> **Oppgaver:** se vedlegg A, kapittel 8 (spatial SQL i nettleseren og i DuckDB).

> **Kilder:** [PostGIS Introduction (workshop)](https://postgis.net/workshops/postgis-intro/), [PostGIS-dokumentasjon](https://postgis.net/documentation/), [DuckDB spatial extension](https://duckdb.org/docs/stable/core_extensions/spatial/overview.html), [Overture Maps: hente data med DuckDB](https://docs.overturemaps.org/getting-data/duckdb/), [GeoParquet-spesifikasjonen](https://geoparquet.org/), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/), [GeoLibre: Spatial SQL](https://geolibre.app/tutorials/spatial-sql/).


---

# 9. API-standarder og tjenester

> **Kort sagt:**
> - Data deles stadig oftere som tjenester. Standarder gjør at QGIS, nettkart og skript kan bruke ulike servere likt.
> - Velg ut fra behov: *vise* (WMS/WMTS), *hente data* (WFS/WCS), *finne data* (CSW/STAC), *kjøre analyse* (WPS).
> - OGC API-ene (Features, Tiles, Maps, Coverages, Processes, Records, EDR) er moderne REST/JSON-etterfølgere til de klassiske tjenestene.
> - De-facto-standarder (XYZ, MVT, ArcGIS REST, STAC) er ikke OGC, men utbredt.

## 9.1 Klassiske OGC-standarder

| Standard | Gir deg | Bruk når |
|---|---|---|
| WMS – Web Map Service | Ferdige kartbilder (PNG/JPEG); GetFeatureInfo for info om objekt | Du bare skal vise et lag og ikke trenger dataene |
| WMTS – Web Map Tile Service | Forhåndslagde fliser i faste målestokknivåer | Bakgrunnskart og lag mange bruker raskt (Topografisk Norgeskart) |
| WFS – Web Feature Service | Vektorobjekter med geometri og attributter (f.eks. GML) | Analyse, filtrering, egen visualisering (Vegvesen, Geonorge) |
| WCS – Web Coverage Service | Rasterdata (coverages), utsnitt | Rå rasterverdier, f.eks. høydedata |
| CSW – Catalogue Service for the Web | Søk i metadatakataloger | Finne ut hvilke datasett og tjenester som finnes |

Tjenestene spørres med URL-parametere, f.eks. `?service=WMS&request=GetCapabilities`, som returnerer en beskrivelse av hva tjenesten tilbyr. Geonorge tilbyr i tillegg nedlasting via Atom-feed (ikke OGC). Tjenester finnes i Geonorges kartkatalog.

> *[Figur utelatt i tekstutgaven]* **Figur 13.** **WMS gir deg et bilde, WFS gir deg dataene.** Det samme skillet som mellom bakgrunnskart og vektordata, og mellom WMTS og vektortiler.

## 9.2 Nyere OGC API-standarder

| Standard | Etterfølger til | Gir deg |
|---|---|---|
| OGC API – Features | WFS | Vektorobjekter som GeoJSON via enkle URL-er, f.eks. `/collections/lag/items` |
| OGC API – Tiles | WMTS | Alle typer tiles, særlig vektortiler |
| OGC API – Maps | WMS | Kartbilder og rasterinnhold |
| OGC API – Coverages | WCS | Rasterdata, f.eks. GeoTIFF |
| OGC API – Processes | WPS (Web Processing Service) | Prosesseringsverktøy kalt via API |
| OGC API – Records | CSW | Søkbar metadata/datakatalog |
| OGC API – EDR | (ny) | Spørringsmønstre for miljø- og værdata per posisjon/område |

De bruker REST, JSON og OpenAPI og er bygget av gjenbrukbare byggeklosser.

## 9.3 De-facto-standarder

| Praksis | Hva | Bruk når |
|---|---|---|
| XYZ-tiles / TMS | URL-maler som `/{z}/{x}/{y}.png` | Bakgrunnskart i Leaflet, OpenLayers, MapLibre |
| TileJSON | JSON-beskrivelse av et tilesett | Peke klient til tilesett |
| Mapbox Vector Tiles (MVT) | Mest brukte vektortile-format | Raske, stilbare vektorkart |
| ArcGIS REST API | Esris REST-grensesnitt | Data i ArcGIS Online/Enterprise |
| STAC | SpatioTemporal Asset Catalog for satellitt-/jordobservasjonsdata | Finne og hente satellittbilder fra katalog |

> **Utdypning fra nett (ikke fra grunnmaterialet):** Tommelfingerregel for «WMS eller WFS?»: WMS gir deg et *bilde* (du kan se, ikke analysere), WFS gir deg *dataene* (du kan filtrere, måle og style selv). Samme forskjell som mellom bakgrunnskart og vektordata i kapittel 5. Det samme gjelder WMTS (bilder i fliser) mot vektortiler (MVT/PMTiles).

> **Oppgaver:** se vedlegg A, kapittel 9 (GetCapabilities, WMS mot WFS i QGIS).

> **Kilder:** [ogcapi.ogc.org](https://ogcapi.ogc.org/), [OGC Standards](https://www.ogc.org/standards/), [OGC API Workshop](https://ogcapi-workshop.ogc.org/overview-and-main-concepts/), [OGC API – Tiles](https://tiles.developer.ogc.org/), [GIS Basics: OGC Services](https://atlas.co/courses/gis-basics/ogc-services-wms-wfs-wmts/), [pygeoapi](https://pygeoapi.io/), [Geonorge kartkatalog](https://kartkatalog.geonorge.no/), [OSM: Slippy map tilenames](https://wiki.openstreetmap.org/wiki/Slippy_map_tilenames), [STAC](https://stacspec.org/), [ArcGIS REST API](https://developers.arcgis.com/rest/).


---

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

> **Oppgaver:** se vedlegg A, kapittel 10.

> **Kilder:** [QGIS Training Manual: Vector Analysis](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/index.html), [QGIS: Vector overlay](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html), [GeoPandas: set operations](https://geopandas.org/en/stable/docs/user_guide/set_operations.html), [DuckDB spatial: funksjoner](https://duckdb.org/docs/stable/core_extensions/spatial/functions.html), Essentials of GIS: [Geospatial Analysis I](https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s11-geospatial-analysis-i-vector-o.html). Plan- og bygningsloven [§ 1-8](https://lovdata.no/lov/2008-06-27-71/§1-8).


---

# 11. Ruteberegning og nettverksanalyse

> **Kort sagt:**
> - Luftlinje er sjelden nok. Ruteberegning regner på et nettverk (graf) av noder og kanter, der hver kant har en kostnad.
> - «Best» finnes ikke i seg selv: en rute er best *relativt til en kostnadsfunksjon* (lengde, tid, komfort, sol). Samme graf og samme algoritme gir ulike ruter når vektene endres.
> - Samme graf gir mer enn a-til-b: rekkefølge på flere stopp, isokroner, tilgjengelighet til nærmeste tjeneste og hvilke strekninger som er kritiske.
> - Norsk vegdata: NVDB. De fleste åpne rutemotorer bruker OpenStreetMap. Start gjerne med OpenRouteService, og bruk osmnx når du vil forstå hva som skjer.

## 11.1 Grafen og kostnadsfunksjonen

Et vegnett blir en **graf**: kryss er *noder*, veistrekninger er *kanter*, og hver kant har attributter som lengde, veitype og fartsgrense. En rutemotor velger en vei gjennom grafen som gir lavest samlet kostnad. Hva «kostnad» betyr, bestemmer du selv.

| Begrep | Betyr |
|---|---|
| Graf | Vegnettet som noder (kryss) og kanter (veistrekninger) med kostnad (tid/lengde) |
| Korteste vei | Rute med lavest samlet kostnad (Dijkstra, A*). Raskeste og korteste er ikke alltid samme rute. |
| Isokron | Området du rekker innen f.eks. 15 minutter fra et punkt |
| Avstandsmatrise | Reisetid/avstand mellom mange punkter samtidig |
| Ruteoptimalisering (VRP) | Beste rekkefølge på stopp for ett eller flere kjøretøy |

Med konstant fart er reisetid proporsjonal med lengde, så «korteste» og «raskeste» blir samme rute til fots og på sykkel. I bil gir fartsgrensene ulik `travel_time` for ulike veier, og da kan raskeste og korteste skille lag. Det er først når du endrer *vektene* at ruten endrer seg.

Kostnaden trenger ikke være tid. En sykkelrute kan ha kostnad = *lengde × faktor*, der faktoren er under 1 for veier du vil ha (sykkelveg, rolig gate), 1 for nøytrale og over 1 for veier du vil unngå (tunnel, grusdekke, stor vei). Da gir Dijkstra den ruten som «snakker deg til» å ta de hyggelige veiene, med samme algoritme og samme graf. Kostnader i slike modeller er *modellvalg*, ikke fakta, og må forklares sammen med resultatet (se kapittel 12.4).

## 11.2 A-til-B og flere stopp

Korteste vei mellom to punkter løses med Dijkstra (eller A* når du har et anslag på gjenstående avstand). Skal du innom flere steder og tilbake, er det **handelsreisendes problem** (TSP). Fem stopp gir 5! = 120 rekkefølger, som du kan prøve alle av. Fremgangsmåten er alltid den samme: (1) beregn en *kostnadsmatrise* med korteste vei mellom alle stopp, (2) prøv rekkefølger, (3) velg den billigste og sett sammen de faktiske rutene. Mange stopp og flere kjøretøy gir ruteoptimalisering (VRP), som krever heuristikker eller egne løsere (for eksempel i OpenRouteService eller GraphHopper).

## 11.3 Isokroner

En **isokron** er området du rekker innen en gitt tid. Den lages av samme graf med tre steg:

1. Finn nærmeste node til startpunktet.
2. Kjør Dijkstra med en grense (*cutoff*) på kostnad, og få alle noder som nås.
3. Ta kantene mellom de nådde nodene, buffer dem litt og slå sammen til ett polygon. Å bruke kantene (ikke bare nodene eller en konveks omhylling) gjør at polygonet følger gatenettet.

```
import networkx as nx
import osmnx as ox

punkt = (58.1467, 7.9956)                      # (breddegrad, lengdegrad), Kristiansand
G = ox.graph_from_point(punkt, dist=2500, network_type="walk")

for _, _, d in G.edges(data=True):             # konstant gangfart: 4,8 km/t
    d["travel_time"] = d["length"] / (4.8 / 3.6)

start = ox.distance.nearest_nodes(G, X=punkt[1], Y=punkt[0])
nådd = nx.single_source_dijkstra_path_length(G, start, cutoff=10 * 60, weight="travel_time")

kanter = ox.graph_to_gdfs(G.subgraph(nådd), nodes=False)
utm = kanter.to_crs(kanter.estimate_utm_crs())  # buffer i meter, ikke grader
isokron = utm.buffer(60).union_all()            # 10 minutter til fots
```

Samme tid gir svært ulik rekkevidde til fots, på sykkel og i bil. Merk at bilnettet bare inneholder gater som er åpne for bil, og at et avgrenset nettverk kan kutte ytterkanten av en isokron. Isokroner er grunnlaget for dekningsanalyse i kapittel 12.3. Vil du ikke kjøre dette selv, gir [maps.openrouteservice.org](https://maps.openrouteservice.org/) isokroner i nettleseren.

## 11.4 Mer enn en rute

Fordi nettverket allerede er bygget, kan du stille andre spørsmål til det:

- **Tilgjengelighet:** hvor lang tid til *nærmeste* kafé, legevakt eller brannstasjon fra hver node? Én enkelt *multi-source* Dijkstra, kjørt fra alle tjenestestedene samtidig, gir svaret for hele nettet (`nx.multi_source_dijkstra_path_length`).
- **Kritiske strekninger:** *edge betweenness* teller hvor mange korteste veier mellom tilfeldige punktpar som går gjennom hver strekning. Høy verdi betyr at mange er avhengige av strekningen (broer, tunneler, flaskehalser). Bruk et utvalg av kilder for å spare tid på store nett.
- **Nettets form:** fordelingen av gateretninger viser om en by er planlagt som rutenett eller har vokst organisk. *Orientation entropy* er lav for ordnede rutenett og nærmer seg ca. 3,6 for tilfeldige retninger (med 36 sektorer).

> *[Figur utelatt i tekstutgaven]* **Figur 16.** Edge betweenness for sykkelnettet i Kristiansand. Tykk og mørk strekning betyr at mange korteste veier går der. Data © OpenStreetMap-bidragsytere (ODbL). Fra notebooken «osmnx-demo». Figuren viser: Sykkelnett i Kristiansand tegnet etter edge betweenness, med en kraftig svart hovedakse.

> *[Figur utelatt i tekstutgaven]* **Figur 17.** Gateretninger i seks byer, sortert etter hvor ordnet nettet er (høy Φ = mer rutenett). Kristiansand (Kvadraturen, planlagt 1641) og Lillehammer er tydelig rutenett, Oslo er mest uregelmessig. Data © OpenStreetMap-bidragsytere (ODbL). Fra «osmnx-demo». Figuren viser: Seks polardiagram over gateretninger for Kristiansand, Lillehammer, Paris, Roma, Trondheim og Oslo.

## 11.5 Case: løpetur med sol som kriterium

Når kostnadsfunksjonen kan regnes ut for hver kant, kan nesten alt bli en rute. Eksemplet *SunRun* foreslår rundturer fra sentrum av Kristiansand rangert etter hvor mye sol løperen får, enten i ansiktet, i ryggen eller bare mest mulig sol. Pipeline:

1. Hent gatenett og bygninger fra OpenStreetMap.
2. Beregn solens azimut og høyde hvert 15. minutt av løpet.
3. Beregn bygningsskygge (lengde = byggehøyde / tan(solhøyde), i retning bort fra sola) og andel sol per gatekant.
4. Gi hver kant en retningsavhengig *sol-kvalitet* q mellom 0 og 1 som avhenger av løperetningen og tidspunktet kanten passeres.
5. Lag mange kandidatsløyfer med vektet korteste vei, filtrer på lengde, og rangér.

Eksemplet er en god øvelse i å vurdere en modell: terreng og trær er ikke med, byggehøyder mangler ofte i OpenStreetMap, og skyggene er en forenkling (konvekst skrog). Resultatet ser ut som en fasit, men er en modell med antakelser du kan stille spørsmål ved.

> *[Figur utelatt i tekstutgaven]* **Figur 18.** «SunRun»: foreslått rundtur på 5,1 km med sol i ansiktet 24. november kl. 11:30. Fargen viser sol-kvalitet per strekning (lilla = skygge eller uheldig retning, gul = sol i ansiktet). Bakgrunnskart © Kartverket (CC BY 4.0), gatenett og bygninger © OpenStreetMap-bidragsytere. Figuren viser: Kart over en løperute i Kristiansand, fargelagt etter sol-kvalitet fra lilla til gul.

## 11.6 Data og verktøy

Norske vegnettsdata kommer fra Nasjonal vegdatabank (NVDB), bl.a. [Forenklet Elveg 2.0](https://data.norge.no/en/datasets/a6e26415-8cd5-30af-a39d-b545aed5bbea/forenklet-elveg-20) og [NVDB rutedatasett](https://data.norge.no/en/datasets/cbf42df2-e109-3412-9176-8d8d4d030645/nvdb-rutedatasett). OpenStreetMap er tettere i by enn i distrikt (se kapittel 12.4).

| Tjeneste / bibliotek | Type og lisens | Passer til |
|---|---|---|
| [OpenRouteService](https://openrouteservice.org/) | Åpen web-API (HeiGIT), kan driftes selv; gratis plan med nøkkel | Ruter, isokroner, matriser, optimalisering; QGIS-plugin ([ORS Tools](https://plugins.qgis.org/plugins/ORStools/)) |
| [OSRM](https://project-osrm.org/) | Åpen, egen drift | Mange raske ruter og matriser på OSM |
| [Valhalla](https://valhalla.github.io/valhalla/) | Åpen | Mange transportmåter, isokroner |
| [GraphHopper](https://www.graphhopper.com/) | Åpen kjerne + betalt tjeneste | Ruter og optimalisering |
| [pgRouting](https://pgrouting.org/) | PostGIS-utvidelse | Ruting med SQL i databasen |
| [OSMnx](https://osmnx.readthedocs.io/) og NetworkX | Python | Nettverksanalyse i notebooks, egne kostnadsfunksjoner |
| [QGIS nettverksanalyse](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/network_analysis.html) | Innebygd | Engangsanalyser (korteste vei, serviceområde) |
| [OpenTripPlanner](https://www.opentripplanner.org/) | Åpen | Kollektivreiser (GTFS + OSM); [Entur](https://developer.entur.no/docs/open-services/journey-planner) har åpent API |
| Google, Mapbox, HERE, Esri | Kommersielle, betaling per forespørsel | Produksjon med trafikkdata og avtalt driftsnivå |

> **Demo/eksempel:** Notebooks for dette kapittelet ligger i repoet IS930-forelesningsdev: [osmnx-demo](https://github.com/alexanno/IS930-forelesningsdev/tree/main/osmnx-demo) (graf, vekter, A-til-B, flerstopp, isokroner, betweenness, gateorientering) og [SunRun](https://github.com/alexanno/IS930-forelesningsdev/tree/main/SunRun) (løpeturer med sol). Kjøres med `uv run` (se kapittel 14.5); første kjøring henter data fra OpenStreetMap og kan ta noen minutter.

> **Oppgaver:** se vedlegg A, kapittel 11 (isokroner, kostnadsfunksjoner).

> **Kilder:** [OSMnx](https://osmnx.readthedocs.io/) ([brukerreferanse](https://osmnx.readthedocs.io/en/stable/user-reference.html), [eksempler](https://github.com/gboeing/osmnx-examples)), [NetworkX](https://networkx.org/documentation/stable/), [OpenRouteService: dokumentasjon](https://giscience.github.io/openrouteservice/), [QGIS Training Manual: Network analysis](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/network_analysis.html). Boeing, G. (2019): *Urban spatial order: Street network orientation, configuration, and entropy*, Applied Network Science 4(67) (gateorientering og entropi).


---

# 12. Nærhet, tetthet og dekning

> **Kort sagt:**
> - Tre analysetyper svarer på de fleste «hvor»-spørsmål: hvor langt er det til nærmeste (nærhet), hvor er det mest av noe (tetthet og klynger), og hvor mange nås av en tjeneste (dekning).
> - Analysene er enkle å kjøre, særlig med en agent, men svaret styres av valg som ofte tas uten at noen merker det: avstandsmål, terskel, aggregeringsenhet og hvem som telles.
> - Metoden og parameterne må følge med kartet. Vis alltid antall per areal eller per innbygger, ikke bare antall.
> - Sjekk metoden, ikke bare svaret: samme tall kan komme fra feil metode.

## 12.1 Nærhet

Nærhet handler om avstand til nærmeste, eller om noe ligger innenfor en terskel. Avstanden kan være luftlinje, avstand langs vegnett eller reisetid, og forskjellen kan være stor i en fjordkommune. Operasjonene er beskrevet i kapittel 10, og nettverksberegning i kapittel 11.

| Avstandsmål | Verktøy |
|---|---|
| Luftlinje | `sjoin_nearest` i geopandas; `ST_DWithin` i PostGIS og DuckDB; `<->` i PostGIS (i DuckDB: `ORDER BY ST_Distance(…) LIMIT k`); `NearestNeighbors` (kNN, «de k nærmeste naboene») i scikit-learn |
| Vegnett og reisetid | osmnx og r5py i Python; OpenRouteService (se kapittel 11) |

«Raskeste vei» er mer enn a-til-b. En rutemotor bygger en graf av vegnettet (kapittel 11), og samme graf kan brukes til å regne ut avstand fra ett punkt til alle andre, eller hvilke områder som nås innen en gitt tid. Byer og regioner kan kjøres lokalt med vanlige grafer og algoritmer. Store land og kontinenter krever mer avanserte datastrukturer og tilpassede algoritmer.

## 12.2 Tetthet og klynger

Tetthet viser hvor det er mest av noe. Klynger viser hvor ting ligger i grupper. Tetthet kan telles på fire måter:

- per **sone** (grunnkrets, kommune),
- per **rute** (SSB 250 m),
- per **heksagon** (H3),
- glattes med **kernel density estimation (KDE)**, der du velger bandwidth.

**Klyngeanalyse** er en familie av metoder som grupperer objekter etter likhet eller nærhet. Algoritmene er effektive, og de kan gruppere etter avstand eller etter egenskaper. Resultatet avhenger av parametrene og, for k-means, av tilfeldige startpunkter.

| Metode | Hvordan | Du må velge |
|---|---|---|
| DBSCAN | Grupperer etter tetthet, finner klynger i vilkårlig form og markerer enkeltpunkter som støy | `eps` (maks avstand mellom naboer) og minste antall punkter |
| K-means | Deler punktene i et gitt antall grupper | Antall klynger på forhånd |

DBSCAN finner grupper av punkter uten at du må velge soner eller ruter. Samme data gir likevel ulike kart med ulik cellestørrelse, bandwidth eller `eps`. **Normaliser:** vis antall per areal eller per innbygger, aldri bare antall. Og husk at `eps` må regnes i meter (projisert CRS), ikke i grader.

> *[Figur utelatt i tekstutgaven]* **Figur 19.** Samme punkter (serveringssteder fra OpenStreetMap i Kristiansand), tre tetthetskart: antall per 250 m-rute, per 500 m-rute og KDE med bandwidth 150 m. Rutenettet gir blokker som avhenger av cellestørrelse og hvor rutenettet starter. KDE glatter ut grensene, men krever et valg av bandwidth. Fra notebooken «klyngeanalyse». Figuren viser: Tre kart over serveringssteder i Kristiansand: antall per 250 m-rute, per 500 m-rute og kernel density med bandwidth 150 m.

### DBSCAN steg for steg

1. **Kjernepunkt:** har minst `min_samples` punkter (inkludert seg selv) innen avstanden `eps`.
2. **Klynge:** kjernepunkter som ligger innen `eps` av hverandre henger sammen. Kjeder av kjernepunkter gir klynger i vilkårlig form.
3. **Randpunkt:** er ikke kjernepunkt selv, men ligger innen `eps` av ett. Tilhører klyngen.
4. **Støy:** alle andre. Får etikett −1 i scikit-learn og `NULL` i PostGIS (`ST_ClusterDBSCAN`).

Å velge `eps` er ofte det vanskeligste. En tommelfingerregel: velg `min_samples` ut fra hva som er «en gruppe» i problemet ditt, sorter avstanden til nabo nr. `min_samples` for alle punkter (et *k-distance-plott*), og velg `eps` der kurven knekker. Knekken er ofte tvetydig, så se alltid på kartet og forklar valget. Små `eps` gir mange små klynger og mye støy, store `eps` slår alt sammen til én klynge.

> *[Figur utelatt i tekstutgaven]* **Figur 20.** DBSCAN på samme data med tre innstillinger: `eps` = 75 m (7 klynger, 32 støypunkter), 150 m (3 klynger, 29 støy) og 300 m (2 klynger, 16 støy). Grå punkter er støy. Parametrene må følge med kartet. Fra «klyngeanalyse». Figuren viser: Tre kart med DBSCAN-klynger for eps 75, 150 og 300 meter.

**K-means** er kontrasten: du velger antall klynger *k* på forhånd, og alle punkter havner i en klynge (ingen støy), gjerne runde og jevnt store. Det passer for «del opp i k distrikter», mens DBSCAN passer for «finn de tette områdene». Ikke bland sammen *k* i k-means med *k* i kNN. I PostGIS finnes også `ST_ClusterKMeans` og `ST_ClusterWithin` (alt som henger sammen innen en avstand). Sjekk at `minpoints` teller punktet selv på samme måte som `min_samples` i din versjon.

> **Demo/eksempel:** Notebooken [klyngeanalyse](https://github.com/alexanno/IS930-forelesningsdev/tree/main/klyngeanalyse) viser kNN, rutetelling, KDE, DBSCAN (med k-distance-plott) og k-means på serveringssteder i Kristiansand, med PostGIS-ekvivalenter som kodeblokker. Kjøres med `uv run`.

## 12.3 Dekning

Dekning handler om hvor stor andel av befolkningen eller arealet som nås av en tjeneste. Serviceområder og isokroner (område som nås på en gitt kjøretid) kombineres med befolkning på rutenett. Terskelen du velger (5, 10 eller 15 minutter) avgjør svaret. **Lokaliseringsanalyse** går ett steg videre: hvor bør neste enhet ligge for å øke dekningen mest?

Husk at SSBs rutenett for befolkning (250 m) bare har med bebodde ruter. Ruter uten innbyggere finnes ikke i filen, og det må du ta hensyn til når du regner areal, tetthet eller andeler.

## 12.4 Valgene som styrer svaret

Disse valgene gjelder for alle tre analysetypene, og de er det en kritisk leser (eller en agent) må spørre om:

| Valg | Eksempler |
|---|---|
| Avstandsmål | Luftlinje, veg eller reisetid |
| Terskel | 5 eller 10 km; 10 eller 20 minutter |
| Aggregeringsenhet | Sone, rute, heksagon eller kontinuerlig flate |
| Hvem som telles | Befolkning på bosted teller ikke hytteturister og pendlere |
| Datakildens dekning | OpenStreetMap er tettere i by enn i distrikt |

## 12.5 Casestudier

| Case | Sektor | Analysetype | Data |
|---|---|---|---|
| Responstid for brann og redning | Forvaltning | Nærhet og dekning | Brannstasjoner, vegnett, befolkning på rutenett |
| Skolevei og skyss | Kommune | Nærhet (nettverk) | Skoler, adresser, vegnett (NVDB) |
| Legevakt og fastlege i distriktet | Helse | Dekning | Helseinstitusjoner, SSB rutenett |
| Ny butikk eller ladestasjon | Næringsliv | Tetthet og dekning | Befolkning, konkurrenter (OSM), trafikk (NVDB) |
| Mobil- og bredbåndsdekning | Næringsliv og Nkom | Dekning | Nkom dekningskart, befolkning |
| Hytter og fritidsboliger | Plan | Tetthet og klynger | Matrikkelen (bygningstype), kommuneplan |

For hvert case: hvilket spørsmål stilles, hvilke valg ligger bak, og hvordan kan svaret misforstås eller misbrukes?

## 12.6 Eksempel: samme spørsmål, ulike modeller

Samme nærhetsanalyse kan kjøres med flere ulike modeller og agentverktøy. Se for deg spørsmålet «Hvor mange husstander bor innenfor 15 minutters kjøring fra et sted i Agder?», med Matrikkelens bygningspunkter fra Geonorge og en ferdig isokron. Erfaringen er at ulike modeller og agentverktøy (*harnesser*, se kapittel 16) kan gjøre ulike ting, og at svaret må vurderes mot fem spørsmål:

- **Nedlasting:** fant den riktig datasett, fylke og format?
- **CRS:** håndterte den 4326 (isokronen) mot 25832/25833 (bygningspunktene)?
- **Bolig-filter:** brukte den bygningstype 111–159, eller tok den med fritidsbygg (16x) og garasjer (18x)?
- **Husstand versus bygning:** husstander finnes ikke i åpne data, bare bygningstype. Et korrekt svar sier at tallet er bygninger.
- **Svar og metode:** hvor langt fra fasit, og var metoden riktig?

Hovedbudskapet: **sjekk metoden, ikke bare svaret.** Samme tall kan komme fra feil metode. Skriv gjerne ned et eget anslag før du ser svaret (se kapittel 18.2).

> **Oppgaver:** anslag og nærhetsanalyse på ekte data (A.17.1), tetthet og klynger, dekningsanalyse og Gran Canaria-CTF står i vedlegg A, kapittel 12.

> **Kilder:** [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) og [DBSCAN](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html), [scikit-learn: klyngeeksempler](https://scikit-learn.org/stable/auto_examples/cluster/index.html), [Wikipedia: DBSCAN](https://en.wikipedia.org/wiki/DBSCAN), [H3](https://h3geo.org/docs), [osmnx](https://osmnx.readthedocs.io/) og [r5py](https://r5py.readthedocs.io/), [SSB: Befolkning på rutenett](https://kartkatalog.geonorge.no/metadata/befolkning-paa-rutenett-250-m/0c0ad0ce-55e8-4d73-9c12-0eb0e2454acb), DSB: dimensjoneringsforskriften.
