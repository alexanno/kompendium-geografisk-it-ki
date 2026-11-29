# 4. Norges geografiske økosystem

*Del II · Data*

> **Kort sagt:**
> - Geodata produseres, forvaltes og deles gjennom samarbeid mellom stat, kommuner og private, styrt av lover og fellesløsninger.
> - Kartverket står i midten. Sentrale samarbeid: Norge digitalt, Geovekst, Nasjonalt geodataråd.
> - Å kjenne aktørene gjør det lettere å finne data, forstå opphavet og vite hvem som har ansvaret.

Kart og geografiske data kommer ikke av seg selv. Kartverket samler arbeidet på sin side om [geodataarbeid](https://www.kartverket.no/geodataarbeid). Følgende temaer er utgangspunktet:

- **[Nasjonalt geodataråd](https://www.kartverket.no/geodataarbeid/nasjonalt-geodatarad)**: bidrar til samarbeid om og bruk av geografisk informasjon, og følger opp nasjonale strategier for den felles digitale geografiske infrastrukturen.
- **[Norge digitalt](https://www.kartverket.no/geodataarbeid/norge-digitalt)**: nasjonalt samarbeid om å skaffe, dele og bruke stedfestet informasjon.
- **[Geovekst](https://www.kartverket.no/geodataarbeid/geovekst)**: samarbeid om å etablere, forvalte og bruke geografisk informasjon. I tillegg til offentlige etater deltar Bane NOR, Fornybar Norge og Telenor.
- **[Fellesløsningene](https://www.kartverket.no/geodataarbeid/felleslosningene)**: digitale systemer for kart- og eiendomsinformasjon som Kartverket forvalter. Noen inngår i Norge digitalt, andre tilhører andre samarbeid.
- **[DOK og temadata](https://www.kartverket.no/geodataarbeid/det-offentlige-kartgrunnlaget-dok)**: kartgrunnlag for kunnskapsbasert og effektiv planlegging og saksbehandling.
- **[Planarbeid](https://www.kartverket.no/geodataarbeid/planarbeid)**: veiledning for kommuner og andre som lager og forvalter arealplaner.

I kapittel 5 og 6 ser vi konsekvensen i praksis: for eksempel er FKB-data (Felles kartdatabase, et Geovekst-produkt) tilgjengelig for Norge digitalt-parter, mens private kjøper via forhandler.

> **Demo/eksempel:** To visualiseringer av økosystemet: [«gamle kartet»](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-gammelt-kart.html) (klikk på et sted for å se relasjonene) og [soner og kort](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-soner-og-kort.html) (fra politikk og regelverk øverst via Kartverket i midten til kommuner, privat sektor og randsoneaktører).

> *[Figur utelatt i tekstutgaven]* **Figur 10.** To visualiseringer av det norske geografiske økosystemet. Kartverket står som nasjonal geodatakoordinator midt i Norge digitalt. Figuren viser: Kart over det geografiske økosystemet i Norge tegnet i gammel kartstil; Økosystemet som kort og soner.

> **Oppgaver:** se vedlegg A, kapittel 4.

> **Kilder:** [Kartverket: Geodataarbeid](https://www.kartverket.no/geodataarbeid). Videre: [Geodataplan for Agder](https://www.kartverket.no/om-kartverket/fylkeskartkontorene/kartverket-agder/norge-digitalt-agder/fylkesgeodataplan-agder), [Nasjonalt geografisk informasjonssystem (NGIS)](https://www.kartverket.no/geodataarbeid/ngis), [Sentral felles kartdatabase (SFKB)](https://www.kartverket.no/geodataarbeid/sfkb).


---

# 5. Datakilder

> **Kort sagt:**
> - Hvilke data du bruker påvirker kvalitet, presisjon, kompletthet og hva du har lov til å gjøre.
> - Bakgrunnskart = ferdig stilt, for orientering. Vektordata = geometri og attributter, for analyse og egen stil.
> - Norske autoritative data: Geonorge. Globale åpne data: OpenStreetMap og Overture Maps. Statistikk: SSB.
> - Det meste fra Kartverket er gratis; unntakene er hovedsakelig ortofoto og detaljerte data (FKB). Laserdata og høydemodeller er gratis fra høydedata.no.

## 5.1 Bakgrunnskart

| Kilde | Pris / lisens | Levering | Bruk når |
|---|---|---|---|
| [Kartverket: Topografisk Norgeskart](https://kartkatalog.geonorge.no/) | Åpne data | Raster (WMS/WMTS) | Norske topografiske kart med offentlig kvalitet. Gråtoneversjonen egner seg når egne data skal fremheves. |
| [OpenStreetMap](https://www.openstreetmap.org/) | ODbL, krever kildehenvisning; se vilkår for tiles | Raster | Enkel, global bakgrunn drevet av et fellesskap. |
| [OpenFreeMap](https://openfreemap.org/) | Gratis og åpen, OSM-basert | Vektor | Egen stil, f.eks. med MapLibre, uten kostnad. |
| Esri World Imagery / World Topo | Gratis, se vilkår | Raster | Satellittbilder eller topografisk verdenskart. |
| [Overture Maps](https://docs.overturemaps.org/) | Åpne data, lisens varierer per tema | Vektor (rådata, f.eks. PMTiles) | Bygge egen kartstil fra rådata. |
| Kommersielle ([Google](https://mapsplatform.google.com/), [Mapbox](https://www.mapbox.com/), HERE, [MapTiler](https://www.maptiler.com/), [Norkart](https://www.norkart.no/), [Geodata Online](https://www.geodata.no/)) | Betalt eller gratis kvote, API-nøkkel; vilkårene begrenser ofte lagring og gjenbruk | Raster og vektor | Support, avtalt tilgjengelighet, søk og ruting. |

## 5.2 Vektordata

| Kilde | Innhold | Lisens | Bruk når |
|---|---|---|---|
| [Geonorge](https://www.geonorge.no/) | Kartverkets data (bl.a. N50) og data fra nasjonale fagetater. FKB er fritt for Norge digitalt-parter; private kjøper via forhandler. | Mange åpne (NLOD 2.0). Sjekk per datasett. | Autoritative, detaljerte og oppdaterte norske data. |
| [data.norge.no](https://data.norge.no/) | Felles datakatalog for offentlige data | Åpne data | Åpne offentlige datasett utover geodata. |
| OpenStreetMap | Globale data fra frivillige; i Norge delvis importert fra Kartverket | ODbL | Gratis global dekning. Kompletthet varierer. |
| Overture Maps | Ett felles skjema, seks temaer: addresses, base, buildings, divisions, places, transportation | Varierer per tema | Global, ensartet struktur i skyvennlige formater. |
| [Natural Earth](https://www.naturalearthdata.com/) | Verdensdata i små målestokker | Gratis | Oversiktskart. |
| [SSB](https://www.ssb.no/) | Offisiell norsk statistikk som kan kobles mot geometri | Åpne data | Tematiske kart med norsk statistikk. |
| Internasjonale betalte (HERE, TomTom, Google Places, satellittleverandører) | Vegnett, steder, høyoppløselige bilder | Betalt | Bestemt kvalitet, dekning eller support. |

## 5.3 Betalte data i Norge

Det meste av Kartverkets data er gratis. Unntakene er i hovedsak ortofoto og de mest detaljerte topografiske dataene (større målestokk enn 1:50 000, bl.a. Geovekst-produkter som FKB). Laserdata og høydemodeller (DTM/DOM) er derimot gratis fra [høydedata.no](https://hoydedata.no/)). Disse bestilles fra kommunen eller en forhandler (se [Kartverkets oversikt over forhandlere](https://www.kartverket.no/api-og-data/kjope-kartdata)). Matrikkel- og grunnboksdata videreformidles av forhandlere med avtale med Kartverket.

- **Norkart ([eTorg](https://www.e-torg.no/))**: kart, nabolister, eiendoms- og planinformasjon til bygge-, dele- og plansaker. Kommunen kan kreve at kartet ikke er eldre enn seks måneder.
- **Ambita ([Infoland](https://www.infoland.no/))**: grunnbok, matrikkel, kart, vei- og plandata og foto, også SOSI-format.
- **Geodata ([Geodata Online](https://www.geodata.no/))**: Esri-distributør i Norge, datavarehus med over 2 000 datasett.

## 5.4 Slik får du tak i OpenStreetMap-data

- **[Geofabrik](https://download.geofabrik.de/)**: ferdige utdrag for land og regioner.
- **[BBBike](https://extract.bbbike.org/)**: utdrag for et område du tegner selv.
- **[Overpass Turbo](https://overpass-turbo.eu/) / Overpass API**: spørringer etter bestemte tagger eller utsnitt.
- **[HOT Export](https://export.hotosm.org/)**: tilpassede utdrag i GeoPackage, GeoJSON og Shapefile.
- **[Planet.osm](https://planet.openstreetmap.org/)**: hele verden, svært store filer.

## 5.5 Bakgrunnskart versus vektordata

|  | Bakgrunnskart | Vektordata |
|---|---|---|
| Hva | Ferdig stilt kart, ofte raster | Geometri og attributter |
| Endre stil | Som regel ikke | Ja, du styler selv |
| Analyse og spørringer | Nei, bare visning | Ja: filtrere, måle, koble |
| Bruk når | Orientering og kontekst under egne data | Analyse, egen visualisering, videre deling |

> **Oppgaver:** se vedlegg A, kapittel 5 (sammenlign bakgrunnskart og datakilder).

> **Kilder:** [Geonorge](https://www.geonorge.no/), [data.norge.no](https://data.norge.no/), [Kartverket: Kjøp kartdata](https://www.kartverket.no/api-og-data/kjope-kartdata), [OSM Wiki: Downloading data](https://wiki.openstreetmap.org/wiki/Download), [Overture Maps-dokumentasjon](https://docs.overturemaps.org/), [NLOD 2.0](https://data.norge.no/nlod/no/2.0), [Geonorge nedlastings-API](https://nedlasting.geonorge.no/api/capabilities/), [OSM Wiki: Importere data (Norge)](https://wiki.openstreetmap.org/wiki/No:Importere_data), [Copernicus Data Space Ecosystem](https://documentation.dataspace.copernicus.eu/).


---

# 6. Datakvalitet, metadata og lisens

> **Kort sagt:**
> - Et datasett som ser riktig ut kan likevel være gammelt, unøyaktig, ufullstendig eller ha en lisens du ikke kan bruke.
> - Metadata (data om data) følger ISO 19115. Kvalitet beskrives med fem elementer fra ISO 19157.
> - Det som teller mest: er dataene *egnet til formålet*?
> - Metadata forteller hva dataene skal være. Egne tester viser hva de faktisk er.

## 6.1 Sjekkliste før du tar i bruk et datasett

Eksempelet er [FKB-Bygning i Geonorge kartkatalog](https://kartkatalog.geonorge.no/metadata/fkb-bygning/8b4304ea-4fb0-479c-a24d-fa225e2c6e97).

| Spørsmål | Hva du ser etter | Eksempel: FKB-Bygning |
|---|---|---|
| Hva er det? | Innhold, objekttyper, formål, avgrensninger (produktspesifikasjon) | Bygningsdata i Felles kartdatabase |
| Hvem eier det, og hva får jeg bruke det til? | Eier, lisens, tilgangsrestriksjoner | «Norge digitalt begrenset»: ikke åpne data, selv om en WMS finnes |
| Hvor ferskt er det? | Oppdateringsfrekvens, siste oppdatering | Kontinuerlig; sjekk likevel dato |
| Hvor nøyaktig er det? | Kilde, målemetode, detaljnivå, posisjonsnøyaktighet | Fotogrammetri fra flybilder; FKB-A (mest detaljert) til FKB-D |
| Er det komplett? | Dekning og kjente hull | Dekningskart i metadata |
| Hvilket koordinatsystem? | Horisontalt og vertikalt referansesystem | EUREF89 UTM, sone 32, 33 eller 35 etter område, og NN2000 |
| Henger dataene sammen? | Gyldige geometrier, kodelister, manglende verdier | Ikke i metadata, må testes |

## 6.2 Fem kvalitetselementer (ISO 19157)

| Element | Spørsmål | Eksempel |
|---|---|---|
| Fullstendighet | Mangler noe, eller er noe med som ikke skal være der? | Nye bygg mangler; revne bygg ligger igjen |
| Logisk konsistens | Følger dataene reglene for format, kodelister, geometri? | Polygon med selvkryss; bygningstype utenfor kodelisten |
| Posisjonsnøyaktighet | Hvor nær er posisjonen den sanne? | Felt-målte mot digitaliserte grenser |
| Tematisk nøyaktighet | Er attributtene riktige? | Feil bygningstype eller bruksareal |
| Tidsmessig kvalitet | Hvor aktuelle er dataene? | Flybilder fra 2019 sier lite om 2026 |

Kvalitet er ikke absolutt: et datasett kan være godt nok til et oversiktskart, men for dårlig til en byggesak.

## 6.3 Metadata i praksis

Metadata følger ISO 19115, og i Norge brukes en norsk profil. Du finner dem som beskrivelsen av hvert datasett i [Geonorge kartkatalog](https://kartkatalog.geonorge.no/), og Kartverket har en [oversikt over standarder](https://www.kartverket.no/geodataarbeid/standarder). Lager du data selv, bør du beskrive innhold, opphav, tidspunkt og lisens like grundig. Virksomheter som publiserer i Geonorge bruker [metadataeditoren](https://editor.geonorge.no/).

## 6.4 Enkle tekniske kontroller

```
INSTALL spatial; LOAD spatial;

-- Antall objekter, manglende og ugyldige geometrier
SELECT count(*) AS antall,
       count(*) FILTER (WHERE geom IS NULL) AS uten_geometri,
       count(*) FILTER (WHERE NOT ST_IsValid(geom)) AS ugyldige
FROM st_read('bygg.gpkg');

-- Manglende verdier
SELECT count(*) FILTER (WHERE bruksareal IS NULL) AS mangler_areal FROM st_read('bygg.gpkg');

-- Duplikater på identifikator
SELECT bygg_id, count(*) FROM st_read('bygg.gpkg') GROUP BY bygg_id HAVING count(*) > 1;

-- Utstrekning: ligger koordinatene der de skal?
SELECT min(ST_X(geom)), max(ST_X(geom)), min(ST_Y(geom)), max(ST_Y(geom)) FROM st_read('bygg.gpkg');
```

I QGIS finnes tilsvarende verktøy, for eksempel [*Check validity*](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#check-validity). Koordinatsystemet bør også kontrolleres: feil CRS gir stille feil i alle senere beregninger (kapittel 10). Spørringene antar en tabell `bygg.gpkg` med kolonnene `bygg_id` og `bruksareal`; eksempeldata finnes i [repoet](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) (se kapittel 10.3).

## 6.5 Lisens

Lisensen avgjør hva du kan gjøre: Norsk lisens for offentlige data (NLOD 2.0) er den vanlige åpne lisensen for offentlige norske data, mens OpenStreetMap bruker ODbL (krever kildehenvisning og deling på like vilkår for avledede databaser). Kommersielle API-er begrenser ofte lagring og gjenbruk. Sjekk lisens per datasett, ikke per leverandør.

> **Oppgaver:** se vedlegg A, kapittel 6 (sjekkliste og kvalitetsspørringer på egne data).

> **Kilder:** [Geonorge kartkatalog](https://kartkatalog.geonorge.no/), [Kartverket: Standarder](https://www.kartverket.no/geodataarbeid/standarder), [NLOD 2.0](https://data.norge.no/nlod/no/2.0), [FKB-datasettbeskrivelse](https://data.norge.no/en/datasets/92df56fb-0625-30bc-9305-f8cad94db1a0/felles-kartdatabase-fkb), Essentials of Geographic Information Systems: [Data about data (metadata)](https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s07-02-data-about-data.html) og [Data quality](https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s09-04-data-quality.html).


---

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

> **Utdypning fra nett (ikke fra grunnmaterialet):** Rask beslutningsregel: *Levere til kommunen?* SOSI/GML (etter kommunens krav). *Vise på nett?* GeoJSON for små data, PMTiles/vektortiler for store. *Analysere stort datasett?* GeoParquet. *Dele ett datasett mellom GIS-brukere?* GeoPackage. Enhver GDAL-støttet konvertering gjøres med `ogr2ogr` (kapittel 14).

> **Oppgaver:** se vedlegg A, kapittel 7 (format-konvertering og valg av format).

> **Kilder:** [OGC GeoPackage Encoding Standard (1.4)](https://docs.ogc.org/is/12-128r19/12-128r19.html), [RFC 7946: GeoJSON](https://datatracker.ietf.org/doc/html/rfc7946), [Kartverket: SOSI](https://www.kartverket.no/geodataarbeid/Standarder/SOSI/), [Cloud-Native Geospatial: Where is COG for Vector?](https://cloudnativegeo.org/blog/2023/10/where-is-cog-for-vector/), [GDAL: vector drivers](https://gdal.org/drivers/vector/), [Mapscaping: Shapefiles vs. GeoPackage](https://mapscaping.com/shapefiles-vs-geopackage/), [Cloud Optimized GeoTIFF](https://cogeo.org/), [FlatGeobuf](https://flatgeobuf.org/), [GeoParquet](https://geoparquet.org/), [PMTiles](https://docs.protomaps.com/pmtiles/). Rød (2023), kap. 2.1 og 7.
