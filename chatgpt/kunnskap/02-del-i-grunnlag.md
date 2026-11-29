# 1. Hvorfor geografiske data og visualisering?

*Del I · Grunnlag*

> **Kort sagt:**
> - Nesten alt vi måler skjer et sted. Med posisjon blir mønstre, sammenhenger og avvik synlige som tabeller skjuler.
> - Samme data kan se helt ulike ut avhengig av representasjonen, og kartet kan avsløre mer enn tiltenkt (personvern, sikkerhet).
> - Fravær av data er også informasjon, men først når data vises i tid og rom.

Kartvisualisering gjør data tilgjengelig for visuell og umiddelbar analyse. Fire eksempler viser hvorfor:

## 1.1 Data versus kartvisualisering

Et datasett med 59 punkter vist som tabell er nesten umulig å tolke: koordinatene er bare tekst og tall. Vist på kart danner punktene tydelig en smiley. Ingenting i dataene er endret, bare representasjonen. Lærdommen er at tabeller skjuler romlige mønstre, mens kartet utnytter det menneskelige synet.

> **Demo/eksempel:** [Tabell eller kart?](https://alexanno.github.io/is930-demoer/Tabell%20eller%20kart/index.html) viser smiley-datasettet (`smiley.geojson`) som WKT-tabell (*Well-Known Text*, geometri skrevet som tekst, for eksempel `POINT(10 59)`) som kan «snus» til kart.

> *[Figur utelatt i tekstutgaven]* **Figur 1.** Samme datasett, to representasjoner (skjermbilder fra demoen «Tabell eller kart?»). Ingenting i dataene er endret. Figuren viser: Tabell med 59 punkter som WKT-tekst; De samme 59 punktene på kart danner en smiley.

## 1.2 New York Times: The Privacy Project

I 2019 fikk journalister en datafil med over 50 milliarder posisjonsmålinger fra mer enn 12 millioner amerikanske mobiltelefoner. Dataene var «anonyme», men når de vises som bevegelige prikker er det enkelt å knytte bevegelsesmønstre til enkeltpersoner. Presis posisjon er sensitiv informasjon, og kart gjør dette tydelig.

> *[Figur utelatt i tekstutgaven]* **Figur 2.** Mobilposisjoner rundt og inne i Pentagon, fra New York Times’ Privacy Project. Opphavsrett: The New York Times. Se [*Twelve Million Phones, One Dataset, Zero Privacy*](https://www.nytimes.com/interactive/2019/12/19/opinion/location-tracking-cell-phone.html) (kan kreve abonnement). Figuren viser: Satellittbilde av Pentagon med grønne prikker fra mobilposisjoner.

## 1.3 Strava og militærbaser

Strava publiserte et globalt «heatmap» over brukernes løpe- og sykkelruter. I områder der få bruker appen, som Syria og Afghanistan, lyste utenlandske militærbaser opp, og man kunne se ruter inne på basene. Dataene var aggregerte og anonymiserte, men visualiseringen avslørte likevel sensitiv informasjon. Hvem eier dataene, hvem kan se dem, og hvem har ansvaret når en visualisering avslører mer enn tiltenkt? Se saken hos [BBC](https://www.bbc.com/news/technology-42853072).

## 1.4 AIS-data: fiskebåt som slår av AIS

AIS er sendere skip bruker til å melde posisjon, fart og kurs. I en animasjon av signalene time for time vises det som et hull i sporet når en fiskebåt slår av AIS. Fraværet av data forteller noe, men først når data vises i tid og rom.

> **Demo/eksempel:** [AIS-animasjon](https://alexanno.github.io/is930-demoer/AIS-eksempel/ais_animasjon.html) (data i `ais_points.geojson` og `ais_hourly.geojson`).

> *[Figur utelatt i tekstutgaven]* **Figur 3.** AIS-animasjonen. Søylene nederst viser antall mottatte signaler per time; de grå strekene uten søyle er timer uten signal – hullet i sporet. Figuren viser: AIS-animasjon med kart og søylediagram over mottatte signaler per time.

> **Oppgaver:** refleksjonsspørsmål om dataene i din egen virksomhet, AIS-animasjonen og ansvar for visualiseringer står i vedlegg A, kapittel 1.

> **Kilder:** [NYT: Twelve Million Phones, One Dataset, Zero Privacy](https://www.nytimes.com/interactive/2019/12/19/opinion/location-tracking-cell-phone.html), [BBC: Fitness tracking app Strava gives away location of secret US army bases](https://www.bbc.com/news/technology-42853072). Litteratur: Rød (2023), kap. 1, 2.1, 3, 4, 7.1–7.2 og 16.


---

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

Hovedregelen (se også kapittel 10): **avstander og arealer regnes i koordinatsystemets enhet.** En buffer på «100» i EPSG:4326 betyr 100 grader, ikke 100 meter. Sjekk alltid CRS før du måler, og husk at GeoJSON bruker rekkefølgen [lengdegrad, breddegrad]. EPSG:4326 er formelt definert med breddegrad først, og noen OGC-tjenester (WMS 1.3, WFS 1.1 og 2.0) følger det, mens de fleste nettkart og GeoJSON har lengdegrad først. Blandet rekkefølge (x/y mot lat/lon) er en klassisk kilde til stille feil. Det gamle norske systemet [NGO 1948](https://snl.no/NGO_1948) er erstattet av EUREF89 og UTM.

> **Utdypning fra nett (ikke fra grunnmaterialet):** Kartverkets kodeliste bekrefter at EUREF89 UTM sone 32 er EPSG:25832 og sone 33 er EPSG:25833. For høyder brukes i dag høydesystemet NN2000, og det finnes sammensatte (compound) koder som kombinerer UTM og NN2000 (EPSG:5972 for sone 32 og 5973 for sone 33). EPSG-registeret har også norske varianter (ETRS89-NOR, f.eks. EPSG:11023) som kan avvike fra de generiske kodene med noen centimeter. For oppmåling bør du følge Kartverkets egne anbefalinger.

## 2.3 Geometritypene og datamodellen

Vektordata beskriver objekter med klare grenser som **punkter** (en bygning som posisjon), **linjer** (veier, vassdrag) og **flater/polygoner** (kommuner, eiendommer), alle med tilhørende attributter i en tabell. Raster er et rutenett av celler (piksler) med en verdi hver, og passer for kontinuerlige fenomener som satellittbilder, flyfoto og høydemodeller. Vanlige rasterformater er GeoTIFF og Cloud Optimized GeoTIFF (COG).

> **Utdypning fra nett (ikke fra grunnmaterialet):** Geometritypene er definert i OGC-standarden *Simple Features*: Point, LineString, Polygon, samt samlingstypene MultiPoint, MultiLineString, MultiPolygon og GeometryCollection. Det er denne modellen ST_-funksjonene i spatial SQL bygger på. En *gyldig* polygon har bl.a. lukket ytre ring og ingen selvkryss; ugyldige geometrier (se kapittel 6) kan gi feil i operasjoner. For raster er *oppløsning* (cellestørrelse i meter) og antall bånd sentrale egenskaper.

> *[Figur utelatt i tekstutgaven]* **Figur 5.** **Vektor og raster** viser samme scene på to måter. Vektor passer for objekter med klare grenser; raster for kontinuerlige fenomener som bilder og høydemodeller.

> **Oppgaver:** se vedlegg A, kapittel 2 (EPSG-guessr, projeksjoner, buffer i grader mot meter).

> **Kilder:**
> - [EPSG.io](https://epsg.io/): søk og slå opp koordinatsystemer og projeksjoner
> - [Geonorge: kodeliste for koordinatsystem](https://register.geonorge.no/kodelister/byggesoknad/koordinatsystem)
> - [epsg.io: EPSG:25833](https://epsg.io/25833.json) og [spatialreference.org: EPSG:5973](https://spatialreference.org/ref/epsg/5973/)
> - [Esri: Mercator](https://doc.esri.com/en/arcgis-pro/3.7/help/mapping/properties/mercator.html)
> - [Atlas GIS Basics: Mercator, UTM, Lambert](https://atlas.co/courses/gis-basics/common-projections-mercator-utm-lambert/)
>
> Litteratur: Rød (2023), kap. 4.


---

# 3. Kartografi og visualiseringsmetoder

> **Kort sagt:**
> - Metode, klasser og farger bestemmer hva kartet forteller. Velg metode ut fra datatypen.
> - Choropleth for rater/tettheter, proporsjonale sirkler for totaler, dot density for konsentrasjon, kartogram når geografien kan forlates, heatmap for tetthetsflate.
> - Fargeskala følger dataene: sekvensiell, divergerende eller kvalitativ. Unngå regnbue; test for fargesynsavvik.

## 3.1 Fem tematiske kartmetoder

| Metode | Hvordan | Passer for | Fallgruve |
|---|---|---|---|
| Choropleth | Flater farget etter klasser | Rater og tettheter (f.eks. innbyggere per km²) | Ikke for absolutte totaler: store flater dominerer visuelt |
| Proporsjonale sirkler | Sirkelens *areal* viser verdien | Totaler og mengder | Overlappende sirkler i tette områder |
| Dot density | Hver prikk = et fast antall enheter | Konsentrasjon og spredning | Prikkplassering innen flaten er tilfeldig, ikke faktisk |
| Kartogram (Dorling) | Geografien forlates, størrelsen viser verdien | Sammenligne enheter uavhengig av flatestørrelse | Stedsgjenkjenning svekkes |
| Heatmap | Glatt tetthetsflate (kernel density) fra punkter | Hvor punkter samler seg | Valg av radius/bånd påvirker bildet kraftig; kan lyse opp sensitive steder (jf. Strava) |

> **Demo/eksempel:** [Tematisk kartografi: visualiseringsmetoder](https://alexanno.github.io/is930-demoer/Tematisk%20kartografi/index.html) viser alle fem metodene med ekte data (fylker og Agder-kommuner). Bildene lages av `generer_eksempler.py`.

> *[Figur utelatt i tekstutgaven]* **Figur 6.** Fem metoder for tematiske kart, med ekte data fra Geonorge og SSB (fra demoen «Tematisk kartografi»). Metoden bestemmer hva kartet forteller. Figuren viser: Choropleth over befolkningstetthet per fylke; Proporsjonale sirkler for folketall per fylke; Dot density for befolkning i Agder; Dorling-kartogram over folketall per fylke; Heatmap av befolkningspunkter i Agder.

## 3.2 Klassifisering

For choropleth må kontinuerlige verdier deles i klasser, og valget av klassemetode endrer kartet. Hvorfor ville klassene sett annerledes ut med Jenks natural breaks enn med kvantiler?

> **Utdypning fra nett (ikke fra grunnmaterialet):**
> - **Like intervaller (equal interval):** verdiområdet deles i like brede bånd. Lett å lese og viser absolutt størrelse, men gir nesten tomme eller overfylte klasser ved skjev fordeling.
> - **Kvantiler:** like mange enheter i hver klasse. Bra for rangering, men to nesten like verdier kan havne i hver sin klasse, og en ekstremverdi kan grupperes med vanlige.
> - **Jenks natural breaks:** algoritmen legger grensene der det er naturlige gap, ved å minimere varians innen klassene. Avslører grupperinger i dataene, men klassegrensene er spesifikke for datasettet, så kart er vanskelige å sammenligne.
>
> God praksis: vis klassegrensene i tegnforklaringen og velg metode ut fra formålet.

## 3.3 Fargebruk

- **Sekvensiell:** ordnede verdier fra lav til høy (lys til mørk).
- **Divergerende:** avvik fra et meningsfullt midtpunkt (f.eks. endring, null eller gjennomsnitt).
- **Kvalitativ:** kategorier uten rekkefølge.

God praksis er å vurdere hvor mange klasser leseren klarer å skille (typisk 5–7), hvorfor «regnbuen» er et dårlig valg (ikke perseptuelt jevn, ingen naturlig rekkefølge) og hvordan kartet kan fungere for dem med fargesynsavvik. Kjente kilder er ColorBrewer (Brewer og Harrower), CARTOColors, Viridis-familien (viridis, magma, inferno, plasma, cividis) og Okabe–Ito-paletten (åtte farger laget for å være skillbare ved vanlige fargesynsavvik).

> *[Figur utelatt i tekstutgaven]* **Figur 7.** **Fargeskalaer følger dataene.** Eksemplene er ColorBrewer (Blues, RdBu, Dark2) og viridis.

> **Demo/eksempel:** [Fargeskalaer for tematiske kart](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html): live forhåndsvisning på et sekskantrutenett, justerbart klassetall, simulering av protanopi/deuteranopi/tritanopi og eksport som HEX, CSS, JSON eller matplotlib-colormap. Mappen inneholder også en nedlastbar `Skill.md` (se kapittel 17).

> *[Figur utelatt i tekstutgaven]* **Figur 8.** Verktøyet «Fargeskalaer for tematiske kart»: velg skala, antall klasser og simuler fargesynsavvik mot et sekskantkart. Figuren viser: Verktøyet Fargeskalaer for tematiske kart med sekskantkart.

## 3.4 Bakgrunnskart er ikke nøytrale

Et bakgrunnskart er ferdig visualisert (raster) eller bygget av vektordata som nettleseren tegner (vector tiles). Detaljnivå, presisjon, kompletthet og stil varierer med hvem som har laget kartet. Se kapittel 5 for kilder.

> **Demo/eksempel:** [Ulike bakgrunnskart](https://alexanno.github.io/is930-demoer/Ulike%20bakgrunnskart/index.html): ni tjenester side om side med synkronisert zoom. Overture-kartet er et «x-ray» der alle datalag vises i egne farger uten kartografi.

> *[Figur utelatt i tekstutgaven]* **Figur 9.** Samme utsnitt (Kristiansand) i ni bakgrunnskart: OpenStreetMap, OpenFreeMap Liberty, Overture x-ray, Kartverket Topo (vektor og raster), Gråtone, Esri World Imagery og World Topo, og Norkart. Detaljer, stedsnavn og stil varierer. Figuren viser: Ni bakgrunnskart av Kristiansand side om side.

> **Oppgaver:** se vedlegg A, kapittel 3 (EPSG-guessr, klassifisering, fargeskalaer).

> **Kilder:**
> - [Atlas GIS Basics: Classification Methods](https://atlas.co/courses/gis-basics/classification-methods/)
>
> Videre: [ColorBrewer 2.0](https://colorbrewer2.org) (Brewer og Harrower, Penn State), Axis Maps: [Data Classification](https://www.axismaps.com/guide/data-classification), [Choropleth Maps](https://www.axismaps.com/guide/choropleth), [Proportional Symbols](https://www.axismaps.com/guide/proportional-symbols) og [Cartograms](https://www.axismaps.com/guide/cartograms), [CARTOColors](https://carto.com/carto-colors), [Viridis/BIDS](https://bids.github.io/colormap/), Fabio Crameris vitenskapelige fargekart. Rød (2023), kap. 4, 16 og 17.
