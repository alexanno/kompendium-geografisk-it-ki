<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 2. Grunnbegreper: koordinater, projeksjoner og datamodeller

> **Kort sagt:**
> - Jorden er en kule (nærmere en ellipsoide), kartet er flatt. En kartprojeksjon flytter posisjoner fra kule til flate, og ingen projeksjon bevarer både vinkler og areal.
> - Et koordinatsystem (CRS) bestemmer hva tallene betyr. Feil CRS gir stille feil i alle senere beregninger.
> - Vektor = punkter, linjer og flater med attributter. Raster = rutenett av celler med verdier.
> - For norske data: bruk EUREF89 UTM (EPSG:25832/25833) når du måler i meter.

## 2.1 Projeksjoner og forvrengning

Å flytte posisjoner fra en kule til en flate gir uunngåelig forvrengning. Ingen projeksjon er «riktigere» enn andre, bare ulike kompromisser. Tissots indikatriks (små sirkler tegnet på kartet) viser hvordan en projeksjon forvrenger form og areal: sirkler som blir ellipser viser vinkel- og formforvrengning, sirkler som skifter størrelse viser arealforvrengning.

> **Demo/eksempel:** [Projeksjonsinstrumentet](https://alexanno.github.io/Projeksjonsinstrumentet/) (katalog over projeksjoner, søk på EPSG-/ESRI-kode, Tissots indikatriks) og spillet [EPSG-guessr](https://alexanno.github.io/Projeksjonsinstrumentet/epsg-guessr.html).

> **Utdypning fra nett (ikke fra grunnmaterialet):** **Egenskaper.** Projeksjoner grupperes etter hva de bevarer: *konforme* (vinkler og lokale former, f.eks. Mercator), *flatetro/likearealsprojeksjoner* (areal, f.eks. Albers, Mollweide, Equal Earth) og *kompromiss*-projeksjoner (Robinson). Mercator forstørrer areal mot polene: Grønland ser større ut enn Sør-Amerika selv om det er omtrent en åttedel av størrelsen.
>
> **Web Mercator (EPSG:3857).** Brukes av nesten alle nettkart og fliser (Google, OSM, Kartverkets fliser m.fl.). Den er en sfærisk variant som behandler WGS 84-koordinater som om de lå på en kule, og er dermed ikke strengt konform. Den dekker bare ca. ±85° bredde. Egner seg til visning, men ikke til arealberegning eller tematiske verdenskart. For arealbaserte tematiske kart (f.eks. folketall per km²) bør du bruke en flatetro projeksjon, og for verdenskart f.eks. Equal Earth eller Mollweide.

> *[Figur utelatt i tekstutgaven]* **Figur 4.** **Forvrengning.** En projeksjon kan ikke bevare både form og areal. Mercator holder vinklene (sirklene forblir sirkler) men blåser opp arealet mot polene; en likearealsprojeksjon holder arealet men trykker sirklene sammen til ellipser.

## 2.2 Koordinatsystemer

Et koordinatsystem (CRS, *Coordinate Reference System*) består av et datum (hvordan koordinatene er festet til jorden) og enten geografiske koordinater (grader) eller en projeksjon (meter). Viktige koder:

| EPSG | Navn | Enhet | Bruk |
|---|---|---|---|
| 4326 | WGS 84, lengde/bredde | grader | GPS, GeoJSON, utveksling. *Ikke* for avstand/areal. |
| 3857 | Web Mercator | meter | Visning i nettkart og fliser. |
| 25832 | EUREF89 UTM sone 32 | meter | Norske data i vest og sør (Agder ligger geografisk i sone 32). |
| 25833 | EUREF89 UTM sone 33 | meter | Mange nasjonale leveranser bruker sone 33 for hele landet. Brukt i eksemplene i dette kompendiet. Øst-Finnmark bruker sone 35 (EPSG:25835). |

Hovedregelen (se også [kapittel 10](k10-geografiske-operasjoner.md)): **avstander og arealer regnes i koordinatsystemets enhet.** En buffer på «100» i EPSG:4326 betyr 100 grader, ikke 100 meter. Sjekk alltid CRS før du måler, og husk at GeoJSON bruker rekkefølgen [lengdegrad, breddegrad]. EPSG:4326 er formelt definert med breddegrad først, og noen OGC-tjenester (WMS 1.3, WFS 1.1 og 2.0) følger det, mens de fleste nettkart og GeoJSON har lengdegrad først. Blandet rekkefølge (x/y mot lat/lon) er en klassisk kilde til stille feil. Det gamle norske systemet [NGO 1948](https://snl.no/NGO_1948) er erstattet av EUREF89 og UTM.

> **Utdypning fra nett (ikke fra grunnmaterialet):** Kartverkets kodeliste bekrefter at EUREF89 UTM sone 32 er EPSG:25832 og sone 33 er EPSG:25833. For høyder brukes i dag høydesystemet NN2000, og det finnes sammensatte (compound) koder som kombinerer UTM og NN2000 (EPSG:5972 for sone 32 og 5973 for sone 33). EPSG-registeret har også norske varianter (ETRS89-NOR, f.eks. EPSG:11023) som kan avvike fra de generiske kodene med noen centimeter. For oppmåling bør du følge Kartverkets egne anbefalinger.

## 2.3 Geometritypene og datamodellen

Vektordata beskriver objekter med klare grenser som **punkter** (en bygning som posisjon), **linjer** (veier, vassdrag) og **flater/polygoner** (kommuner, eiendommer), alle med tilhørende attributter i en tabell. Raster er et rutenett av celler (piksler) med en verdi hver, og passer for kontinuerlige fenomener som satellittbilder, flyfoto og høydemodeller. Vanlige rasterformater er GeoTIFF og Cloud Optimized GeoTIFF (COG).

> **Utdypning fra nett (ikke fra grunnmaterialet):** Geometritypene er definert i OGC-standarden *Simple Features*: Point, LineString, Polygon, samt samlingstypene MultiPoint, MultiLineString, MultiPolygon og GeometryCollection. Det er denne modellen ST_-funksjonene i spatial SQL bygger på. En *gyldig* polygon har bl.a. lukket ytre ring og ingen selvkryss; ugyldige geometrier (se kapittel 6) kan gi feil i operasjoner. For raster er *oppløsning* (cellestørrelse i meter) og antall bånd sentrale egenskaper.

> *[Figur utelatt i tekstutgaven]* **Figur 5.** **Vektor og raster** viser samme scene på to måter. Vektor passer for objekter med klare grenser; raster for kontinuerlige fenomener som bilder og høydemodeller.

> **Oppgaver:** se [vedlegg A, kapittel 2](vedlegg-a-oppgaver.md) (EPSG-guessr, projeksjoner, buffer i grader mot meter).

> **Kilder:**
> - [EPSG.io](https://epsg.io/): søk og slå opp koordinatsystemer og projeksjoner
> - [Geonorge: kodeliste for koordinatsystem](https://register.geonorge.no/kodelister/byggesoknad/koordinatsystem)
> - [epsg.io: EPSG:25833](https://epsg.io/25833.json) og [spatialreference.org: EPSG:5973](https://spatialreference.org/ref/epsg/5973/)
> - [Esri: Mercator](https://doc.esri.com/en/arcgis-pro/3.7/help/mapping/properties/mercator.html)
> - [Atlas GIS Basics: Mercator, UTM, Lambert](https://atlas.co/courses/gis-basics/common-projections-mercator-utm-lambert/)
>
> Litteratur: Rød (2023), kap. 4.
