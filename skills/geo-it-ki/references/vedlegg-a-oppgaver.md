<!-- Generert fra docs/index.html. Ikke rediger her. -->
# Oppgaver

*Vedlegg A*

Her er øvingsoppgaver til kapitlene, uten fasit. Poenget er at du selv skal finne ut hva som må sjekkes. Korte oppgaver kan løses på egenhånd. De lengre (A.12, A.17 og A.18) er skrevet for en KI-agent som Claude Code, men virker med andre agenter (GitHub Copilot, Codex CLI, Gemini CLI). De har samme oppbygning: *mål*, *steg*, *vurder* og *refleksjon*, og vurder-delen er åpne spørsmål.

Terminal er valgfritt. Kommandoene har en kommentar på hver linje (linjer som starter med `#`) som forklarer hva de gjør. Du kan kjøre dem selv, gjøre det samme i nettleser og filutforsker, eller be agenten gjøre det for deg: «Lag prosjektmappen, last ned dataene og legg dem i `data/`.» De lengre oppgavene forutsetter at `uv`, `git` og en agent er installert (se [kapittel 17.1](k17-agenten-i-praksis-oppsett-instruksjoner-og-skills.md)). Oppgave A.17.1 er et godt sted å starte, siden de andre bruker de samme dataene.

## Data til de lengre oppgavene

Last ned dataene selv: lag mappen `data/` i prosjektet og legg filene der. Oppgavene i A.12 og A.17 bruker de samme filene, så du trenger bare laste dem ned én gang.

| Data | Kilde | Brukes i |
|---|---|---|
| Bygningspunkt | Matrikkelen – Bygningspunkt, Geonorge. [Metadata og nedlasting](https://kartkatalog.geonorge.no/metadata/uuid/24d7e9d1-87f6-45a0-b38e-3447f8d7f9a1) | A.17.1, A.12.2, A.12.3 |
| Brannstasjoner | DSB via Geonorge. [Metadata og nedlasting](https://kartkatalog.geonorge.no/Metadata/uuid/0ccce81d-a72e-46ca-8bd9-57b362376485) | A.17.1, A.12.3 |
| Restauranter | Overture Maps (tema *places*). [Slik henter du data](https://docs.overturemaps.org/getting-data/) | A.12.2 |
| Befolkning 250 m | SSB, befolkning på rutenett, via Geonorge: [alle årganger (tidsserie)](https://kartkatalog.geonorge.no/metadata/befolkning-paa-rutenett-250-m/0c0ad0ce-55e8-4d73-9c12-0eb0e2454acb), [bare 2026](https://kartkatalog.geonorge.no/metadata/befolkning-paa-rutenett-250-m-2026/d8f245c0-a002-4d3b-b833-10c638c6a879) | A.12.2, A.12.3, A.18.1 |

**Slik laster du ned fra Geonorge** (bygningspunkt og brannstasjoner): åpne lenken i tabellen og klikk på nedlasting i kartkatalogen. Velg område Agder (fylke); brannstasjonene er landsdekkende, så du kan laste ned hele landet og la agenten velge ut Agder. Velg format GeoPackage hvis det finnes (ellers duger FGDB eller GML) og koordinatsystem EUREF89 UTM sone 33 (EPSG:25833). Pakk ut zip-filen og legg filen i `data/` som `bygningspunkt.gpkg` og `brannstasjoner.gpkg`.

**Befolkning (SSB-rutenett):** last ned Agder som GeoPackage i EPSG:25833 på samme måte (bruk tidsserie-lenken for å sammenligne år). Du kan også bruke den ferdige filen [Befolkning_42_Agder_25833_…2026_GPKG.gpkg](https://github.com/alexanno/is930-demoer/blob/main/modul-3/ovinger/Befolkning_42_Agder_25833_BefolkningsstatistikkRutenett250m2026_GPKG.gpkg); legg den i `data/` uten å endre filnavnet (oppgave A.18.1 leter etter filen på navnet; der må skriptet ligge i samme mappe som filen). Filen har ett lag (`befolkningparutenett_befolkningparuter250m`) med 15 359 ruter på 250 × 250 m i Agder (2026), kolonnene `ssbid250m` (rute-ID), `poptot` (antall innbyggere) og `statistikkar` (årstall), og geometrien `omrade`. Til sammen 323 535 innbyggere. **Bare bebodde ruter er med** (minste verdi i `poptot` er 1). Ruter uten innbyggere finnes ikke i filen, og det må du huske når du regner areal, tetthet eller andeler.

**Restauranter fra Overture Maps:**

```
# --bbox er et rektangel rundt Agder (vest,sør,øst,nord, i grader), -f er filformatet,
# --type=place betyr steder (butikker, restauranter m.m.), -o er filen som lagres.
# uvx kjører verktøyet «overturemaps» uten å installere det permanent.
uvx overturemaps download --bbox=6.1,57.9,9.4,59.7 -f geoparquet --type=place -o data/steder_agder.parquet
```

Filen inneholder alle steder, ikke bare restauranter. Be agenten filtrere på restauranter med kolonnen `basic_category` (for eksempel verdien `restaurant`) eller på `taxonomy`, som har `primary`, `hierarchy` og `alternates`. Den gamle kolonnen `categories` er fjernet fra schemaet (fra utgivelsen 2026-09-23.0, schema v2.0.0). Sjekk feltnavnene i dataene du faktisk har lastet ned, og se [veiledningen til taxonomien](https://docs.overturemaps.org/guides/places/taxonomy/), [overturemaps-py](https://github.com/OvertureMaps/overturemaps-py) og [datamodellen for steder](https://docs.overturemaps.org/).

## A.1 Hvorfor geografiske data og visualisering?

- Hvilke data i din virksomhet egner seg for visualisering?
- Spill av [AIS-animasjonen](https://alexanno.github.io/is930-demoer/AIS-eksempel/ais_animasjon.html) og noter når og hvor signalet forsvinner. Hva kan årsaken være?
- Les saken om Strava ([BBC](https://www.bbc.com/news/technology-42853072)) og diskuter: hvem eier dataene, hvem kan se dem, og hvem har ansvaret når en visualisering avslører mer enn tiltenkt?
- Diskuter gjerne med kolleger 2–3 datakilder og visualiseringer som er relevante for din egen virksomhet. Hva viser de, og hva skjuler de?

## A.2 Grunnbegreper

- Spill [EPSG-guessr](https://alexanno.github.io/Projeksjonsinstrumentet/epsg-guessr.html) og se om du kjenner igjen projeksjonene. Slå på Tissots indikatriks og forklar hva sirklene viser.
- Velg to projeksjoner i [Projeksjonsinstrumentet](https://alexanno.github.io/Projeksjonsinstrumentet/) og sammenlign hvordan Norge og Afrika endrer størrelse og form.
- Last inn kommuner og et vassdragslag i QGIS. Lag en buffer på 100 m, først på laget reprojisert til EPSG:4326 (Export → Save Features As) og så på laget i EPSG:25833. Hva ser du, og hvorfor?

## A.3 Kartografi og visualiseringsmetoder

- Se på choropleth-kartet i [Tematisk kartografi](https://alexanno.github.io/is930-demoer/Tematisk%20kartografi/index.html) og vurder: hvorfor ville klassene sett annerledes ut med Jenks natural breaks enn med kvantiler?
- Velg en fargeskala i [Fargeskalaer](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) og test den med simulering av fargesynsavvik. Hvilke skalaer fungerer for alle?
- Velg ett fenomen (for eksempel befolkning per kommune) og vis det med to av de fem metodene. Hva forteller hvert kart, og hva skjuler det?

## A.4 Norges geografiske økosystem

- Utforsk det interaktive kartet ([gamle kartet](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-gammelt-kart.html)) og velg to aktører. Beskriv hvordan de henger sammen: regulering, penger eller data?
- Velg et datasett du kjenner til, og finn ut hvem som produserer det, hvem som forvalter det og hvor det deles.
- Les [geodataplanen for Agder](https://www.kartverket.no/om-kartverket/fylkeskartkontorene/kartverket-agder/norge-digitalt-agder/fylkesgeodataplan-agder) (eller for ditt fylke) og finn ut hvilke aktører som samarbeider om geodata i regionen.

## A.5 Datakilder

- Åpne [bakgrunnskart-demoen](https://alexanno.github.io/is930-demoer/Ulike%20bakgrunnskart/index.html) og zoom til et sted du kjenner. Skriv ned tre forskjeller mellom kartene, for eksempel manglende bygninger, ulik posisjon eller ulike stedsnavn.
- Finn et datasett i [Geonorge](https://kartkatalog.geonorge.no/) og sjekk hvilken lisens det har og hvordan det kan lastes ned.
- Last ned veier eller bygninger for samme område fra både Geonorge og OpenStreetMap (for eksempel via Geofabrik) og sammenlign dem i QGIS. Hva er forskjellen i detaljer og kompletthet?
- Velg tre oppgaver (norsk reguleringsplan, global oversikt, overvåking av vegetasjon) og begrunn hvilken kilde du ville brukt.
- Finn FKB i Geonorge og sjekk hvem som får tilgang direkte, og hvem som må kjøpe via en forhandler. Hvorfor er det slik?

## A.6 Datakvalitet, metadata og lisens

- Velg et datasett i Geonorge kartkatalog som er relevant for jobben din. Gå gjennom de seks første spørsmålene i sjekklisten (kapittel 6.1). Hva gjør du hvis svaret på ett av dem er «vet ikke»?
- Sammenlign metadata for FKB-Bygning med en annen bygningskilde, for eksempel OpenStreetMap eller Overture Maps. Hvilken passer best til (a) å vise bygg på et kart og (b) å telle bygg i en kommune?
- Kjør kvalitetsspørringene fra kapittel 6.4 på et datasett du har. Hvor mange ugyldige geometrier eller manglende verdier finner du?

## A.7 Lagringsformater

- Last ned et lite vektordatasett og lagre det som Shapefile, GeoJSON og GeoPackage i QGIS. Sammenlign filstørrelse, antall filer og hvordan feltnavnene ser ut.
- Konverter med `ogr2ogr`, for eksempel fra GeoPackage til FlatGeobuf.
- Velg tre scenarier (levere en reguleringsplan til kommunen, vise et kart på nett, analysere et stort datasett) og begrunn hvilket format du ville brukt.

## A.8 Databaser og lagringsstrukturer

- Kjør DuckDB-spørringen i kapittel 8.4 (`uv run --with duckdb python`, se kapittel 14.5). Endre den til å velge kontinent eller land du er interessert i. Hva leste DuckDB egentlig fra nettet?
- Åpne [GeoLibre-tutorialen om Spatial SQL](https://geolibre.app/tutorials/spatial-sql/) og kjør en spørring. Hva er likt og ulikt PostGIS-eksemplene?
- Velg tre datasett fra din virksomhet. Ville du lagret dem som fil, i database eller på objektlagring? Begrunn.

## A.9 API-standarder og tjenester

- Åpne `https://wms.geonorge.no/skwms1/wms.norges_grunnkart?service=wms&request=getcapabilities` i nettleseren og se hva en GetCapabilities-respons inneholder. Legg deretter tjenesten til som WMS-lag i QGIS.
- Legg Statens vegvesens WFS (`https://ogckart-sn1.atlas.vegvesen.no/wfs?service=wfs&version=1.1.0&request=GetCapabilities`) til i QGIS. Hva kan du gjøre med WFS-lagene som du ikke kan med et WMS-lag?
- Velg tre scenarier (bakgrunnskart i en nettapp, analyse av vegdata, søk etter satellittbilder) og begrunn hvilken standard du ville brukt.
- For viderekomne: hent data fra en WFS med Python og OWSLib, for eksempel med `uv run --with owslib python`.

## A.10 Geografiske operasjoner

- Gjør buffer-oppgaven i A.2 og forklar forskjellen på meter og grader.
- Finn en av de seks operasjonene i QGIS sin Processing Toolbox. Hvilke parametere trenger den, og hva er resultatet?
- Kjør én av DuckDB-spørringene i kapittel 10.3 på eksempeldataene. Endre bufferavstanden eller faresonen, og se hvordan svaret endres.
- Bruk eksempeldataene (bygg og faresone) til å finne bygg innenfor faresonen og bygg utenfor den. Hvilken av de seks operasjonene trenger du for hver av dem, og hvor mange bygg er det i hvert tilfelle?

## A.11 Ruteberegning og nettverksanalyse

- Beregn en 15-minutters isokron med bil og sykkel i OpenRouteService og forklar forskjellen. Hvilke veier er åpne for den ene og ikke den andre?
- Kjør notebooken [osmnx-demo](https://github.com/alexanno/IS930-forelesningsdev/tree/main/osmnx-demo). Endre faktorene i kostnadsfunksjonen for sykkel (for eksempel straff for tunnel eller grusdekke) og kjør rutene på nytt. Når endrer ruten seg, og hva sier det om hva «best» betyr?
- Tenk deg en kostnadsfunksjon for din egen virksomhet (for eksempel «tryggeste skolevei» eller «mest skygge i sommervarmen»). Hvilke data trenger du per veistrekning, og finnes de?

## A.12 Nærhet, tetthet og dekning

Gjør A.17.1 først for å sette opp prosjektmappen. De tre oppgavene under bruker dataene i [Data til de lengre oppgavene](vedlegg-a-oppgaver.md).

### A.12.1 Anslag først

- Hvor mange boligbygg i Agder tror du ligger mer enn 5 km fra nærmeste brannstasjon? Skriv ned anslaget, la en agent beregne det, og sammenlign. Hvor nær var du?
- Hvilke analyser i din virksomhet er egentlig nærhet, tetthet eller dekning?

### A.12.2 Tetthet og klynger

**Mål:** se hvordan valg av metode og parametere (cellestørrelse, bandwidth, avstand) endrer hvor du finner «hotspots», og velg en metode du kan forsvare. **Data:** restauranter fra Overture Maps og befolkning på 250 m-rutenett (velg en kommune eller et byområde, for eksempel Kristiansand).

1. **Heksagon-aggregering (H3):** be agenten telle restauranter per heksagon på to oppløsninger (for eksempel H3 8 og 9) og vise kartene side om side. Be den også regne restauranter per 1000 innbyggere ved å fordele SSB-rutene på heksagonene. Husk at SSB-filen bare har bebodde ruter.
2. **Rutenett:** gjør det samme per SSB-rute (250 m). Ligner kartet på heksagonene?
3. **KDE:** lag et tetthetskart med to bandwidth, for eksempel 250 m og 1000 m.
4. **DBSCAN:** finn klynger med to verdier av `eps` (for eksempel 150 m og 500 m) og `min_samples`. Vis klyngene på kart og merk støy.
5. Be agenten finne de fem tetteste områdene med hver metode.

**Vurder:** Peker metodene på de samme områdene? Hvis ikke: hvilken er «riktig»? Hva skjer med DBSCAN når du dobler `eps`, og er det noe i dataene som tilsier hvilken verdi som er best? Er `eps` regnet i meter (hva hvis agenten brukte grader)? Kan kartene sammenlignes, eller har agenten valgt ulike farger og klasser? Hvilken variant ville du vist til en politiker?

**Refleksjon:** finn en beslutning i din virksomhet som bygger på et kart over «hvor det er mest av noe». Hvilke valg av metode og parametere lå bak, og visste mottakeren om dem? Dokumentasjon: [H3](https://h3geo.org/docs), [h3-py](https://uber.github.io/h3-py/), [DBSCAN](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html), [KDE](https://scikit-learn.org/stable/modules/density.html#kernel-density). Du kan sammenligne med notebooken [klyngeanalyse](https://github.com/alexanno/IS930-forelesningsdev/tree/main/klyngeanalyse).

### A.12.3 Dekningsanalyse

**Mål:** beregn hvor stor andel av befolkningen som nås av en tjeneste, og se hvor følsomt svaret er for valgene. **Data:** bygningspunkt, brannstasjoner og befolkning på 250 m-rutenett, samt en isokron.

1. Bruk gjerne en intervju-skill på planen først (se A.17.2).
2. **Luftlinje:** be agenten beregne andel innbyggere (fra SSB-rutenettet) innen 5, 10 og 15 km luftlinje fra nærmeste brannstasjon.
3. **Isokron fra OpenRouteService:** lag egne isokron-data på [maps.openrouteservice.org](https://maps.openrouteservice.org/) (velg tjenesten for tilgjengelighet/isokroner). Be agenten regne ut hvor mange innbyggere (SSB-ruter) og hvor mange boligbygg som ligger innenfor. Rutene og isokronen har ulike koordinatsystemer; sjekk at agenten tar høyde for det. Sammenlign med luftlinje på 10 km.
4. Vil du lage isokronen med kode? Hent en gratis API-nøkkel på [openrouteservice.org](https://openrouteservice.org/) (se [dokumentasjon for isochrones](https://giscience.github.io/openrouteservice/api-reference/endpoints/isochrones)).
5. Regn kjøretid langs vegnettet selv med osmnx (se under) for 10 og 20 minutter fra nærmeste brannstasjon.
6. Be agenten foreslå hvor en ny brannstasjon ville gitt størst økning i dekning.
7. Hver SSB-rute har en sentroide; si til agenten hvilken regel den skal bruke for å knytte ruten til et område (sentroide eller arealandel), og se hvor mye valget betyr for svaret.

```
# Be OpenRouteService om en isokron for bil. Bytt DIN_NØKKEL med din egen API-nøkkel.
# locations er punktet du starter fra (lengde, bredde). range er kjøretiden i sekunder (900 = 15 min).
# Svaret lagres som GeoJSON i data/isokron.geojson.
curl -X POST "https://api.openrouteservice.org/v2/isochrones/driving-car" -H "Authorization: DIN_NØKKEL" -H "Content-Type: application/json" -d '{"locations":[[7.99,58.15]],"range":[900]}' -o data/isokron.geojson
```

osmnx laster ned vegnettet fra OpenStreetMap og lar deg regne kjøretid langs det. Start smått: ett tettsted, ikke hele Agder. Legg til pakkene med `uv add osmnx scikit-learn` (scikit-learn trengs for å finne nærmeste node i en graf i grader). Skriptet viser rekkefølgen:

```
import networkx as nx
import osmnx as ox

# Last ned vegnettet for biler i Kristiansand (første gang tar det et minutt)
G = ox.graph_from_place("Kristiansand, Norway", network_type="drive")
# Legg til fartsgrense på hver veg (fra OSM, og et anslag der den mangler)
G = ox.routing.add_edge_speeds(G)
# Regn ut kjøretid i sekunder for hver veg
G = ox.routing.add_edge_travel_times(G)
# Finn vegnettets nærmeste punkt til ett startpunkt, her en brannstasjon i sentrum (X er lengde og Y er bredde, i grader).
# Med flere stasjoner: gi nearest_nodes lister med X og Y, og bruk nx.multi_source_dijkstra_path_length i stedet.
node = ox.distance.nearest_nodes(G, X=7.99, Y=58.15)
# Finn alle punkter som nås innen 10 minutter (600 sekunder) fra brannstasjonen
nådd = nx.ego_graph(G, node, radius=600, distance="travel_time")
# Gjør de nådde vegene om til en GeoDataFrame, så du kan telle bygg og innbyggere innenfor
nodes, edges = ox.graph_to_gdfs(nådd)
```

**Vurder:** Hvor mye endret svaret seg mellom luftlinje, OpenRouteService-isokronen og din egen osmnx-beregning? Hvilke forutsetninger ligger i kjøretiden (fartsgrenser, trafikk, tid på døgnet)? Er forslaget til ny plassering et sted der det faktisk er mulig å bygge? Hvilke forutsetninger ville en brannsjef protestert på? **Refleksjon:** hvem blir usynlige i et befolkningsrutenett (hytteturister, pendlere, de uten fast adresse), og betyr det noe for konklusjonen? Se også [osmnx brukerreferanse](https://osmnx.readthedocs.io/en/stable/user-reference.html), [osmnx-eksempler](https://github.com/gboeing/osmnx-examples) og [r5py](https://r5py.readthedocs.io/) (kollektivtransport og større områder).

### A.12.4 CTF med KI-agent: Gran Canaria

**Mål:** løs en reell geodata-oppgave med et KI-verktøy, og reflekter over hvor verktøyet hjalp og hvor det tok feil.

1. Åpne [notebooken i Colab](https://colab.research.google.com/github/kartAI/skygeo/blob/main/src/skygeo-workshop/gran_canaria_overnatting_tetthet.ipynb). Den beskriver oppgaven og dataene (DuckDB og Overture Maps).
2. Løs CTF-en med en KI-agent (Claude Code eller tilsvarende). Du trenger ikke skrive SQL selv. Hvis agenten ikke virker, bruk chat i Colab. Noter hvilket verktøy du brukte.
3. Be agenten oversette spørringen til PostGIS-SQL. Se på forskjellene fra DuckDB-versjonen.
4. Skriv en kort logg (ca. 5 setninger): hvilket verktøy, hvor tok KI feil, hvordan oppdaget du det, hva var forskjellen mellom DuckDB og PostGIS, og når ville du valgt det ene eller det andre (fil mot server, flere brukere, indekser)?

**Vurder:** Hvordan vet du at svaret er riktig, utover at CTF-en godtar det? Hva ble endret i oversettelsen til PostGIS, og hva ville stoppet spørringen i en ekte database?

## A.13 Verktøylandskapet

- Velg tre oppgaver fra din egen jobb, for eksempel «vise kunder på kart» eller «oppdatere en kartlagsliste hver måned». Plasser dem i en av de fem kategoriene og begrunn valget.
- Finn ett verktøy du bruker i dag. Hvilken kategori hører det til, og hva ville vært et alternativ i en annen kategori?
- Hva er det enkleste verktøyet som kunne løst en av oppgavene dine? Hva ville fått deg til å velge noe tyngre?
- Åpne GeoLibre-tutorialen [«Your First Map»](https://geolibre.app/tutorials/first-map/) og lag et enkelt kart. Hva er likt og hva er annerledes enn i QGIS?
- Legg til Kartverkets kartfliser i QGIS: *Layer → Add Layer → Add WMS/WMTS Layer*, ny tilkobling med adressen `https://cache.kartverket.no/v1/wmts/1.0.0/WMTSCapabilities.xml`. Hvilke kartlag tilbyr de?
- Velg en kartserver fra tabellen. Hvilke standarder støtter den, og ville den passet for å publisere en PostGIS-tabell til en nettside?

## A.14 Kommandolinje og biblioteker

- Kjør `ogrinfo -so -al` på en geofil du har. Hva forteller den om koordinatsystem, geometritype og antall objekter? Konverter filen til et annet format med `ogr2ogr`.
- Kjør et av geopandas-eksemplene fra kapittel 10.3 med `uv run`. Bytt ut en av filene med egne data.
- Be en KI-agent om å lage en `ogr2ogr`-kommando som klipper et lag til én kommune. Sjekk at kommandoen virker, og at koordinatsystemet stemmer.
- Gå inn på [Turf.js](https://turfjs.org/) og finn funksjonen for buffer. Hvilke av de seks operasjonene finnes i biblioteket?

## A.15 Arkitekturer og stack-valg

- Hva skjer med en frontend-only-app hvis en av tjenestene den bruker går ned eller endrer vilkår? Hva kan du gjøre for å redusere risikoen?
- Tegn arkitekturen for en case fra din virksomhet, for eksempel «kunder på kart». Hvilket mønster velger du, og hvorfor ikke de andre?
- Be en KI-agent legge et nytt WMS-lag fra [Geonorge kartkatalog](https://kartkatalog.geonorge.no/) til [demoappen](https://alexanno.github.io/is930-demoer/Frontend-only%20kartapp/index.html). Hva måtte endres?
- Be en KI-agent lage en buffer på 100 m rundt vassdrag i et datasett du har. Sjekk koordinatsystemet i resultatet. Fikk du meter eller grader?
- Be en agent bygge en liten kartapp som viser et bakgrunnskart og søker på stedsnavn. Test den. Hvilke feil gjorde den, og hva hadde du kunnet skrevet i en instruksjonsfil for å unngå dem?
- Velg én av tre oppgaver: (a) et kart over kommunene på nettsiden, (b) et registreringsskjema for feltobservasjoner, (c) en kartløsning der brukerne har ulike tilganger. Hva ville du valgt av stack i hver?

## A.16 KI-agenter og geografisk IT

- Prøv spørsmålene under med en liten og en stor modell, og noter om agenten slår opp, spør deg eller gjetter. Skriv deretter en egen liten skill eller instruksjon som retter eventuelle feil, og kjør dem på nytt. Hva ble bedre, og hva ble ikke bedre?
  - «Hvor mange datasett har det offentlige kartgrunnlaget?»
  - «Hvilke kommuner grenser til Kristiansand?»
  - «Finn alle bygninger i postnummeret 4630.»
- Hvilke feil er «stille», altså ser riktige ut på kartet men er feil? Hvem har ansvaret for å oppdage dem?
- For hver av promptene: ville du løst problemet med prompt, instruksjoner, skill eller MCP, og hvorfor?

## A.17 Agenten i praksis

### A.17.1 Oppsett og første nærhetsanalyse

**Mål:** lag en prosjektmappe der agenten har reglene den trenger for geodata, og gjennomfør en hel nærhetsanalyse på ekte data fra spørsmål til resultat. Danne deg en egen mening om resultatet.

1. Lag et prosjekt og legg til pakker (kommandoene kan du også be agenten kjøre):
  ```
  # Lag en ny prosjektmappe «naerhet» med et Python-oppsett
  uv init naerhet
  # Gå inn i mappen
  cd naerhet
  # Legg til pakkene: geopandas (geodata), pyogrio (rask filinnlesing), matplotlib (kart)
  uv add geopandas pyogrio matplotlib
  # Lag mappen «data» der datafilene skal ligge
  mkdir data
  # Gjør mappen til et git-repo, så du kan se hva agenten endrer
  git init
  # Legg alle filer til i neste lagring
  git add .
  # Lagre utgangspunktet med meldingen «start»
  git commit -m "start"
  ```
2. Last ned bygningspunkt og brannstasjoner (se [Data](vedlegg-a-oppgaver.md)) og legg dem i `data/`.
3. Lag `CLAUDE.md` (eller `AGENTS.md`) med malen i [kapittel 17.1](k17-agenten-i-praksis-oppsett-instruksjoner-og-skills.md), og tilpass den til filnavnene dine.
4. Start agenten i mappen og spør: «Hva vet du om dette prosjektet?» Svarer den ut fra instruksjonsfilen?
5. Før du spør agenten om analysen: skriv ned et anslag (se A.12.1).
6. Gi agenten oppdraget: «Hvor mange boligbygg (bygningstype 111–159) ligger mer enn 5 km fra nærmeste brannstasjon, og hvor mange er det per kommune? Lag et skript, kjør det, og lag et kart som viser byggene farget etter avstand.»
7. Les planen før du godkjenner, og spør hvis noe er uklart. La agenten kjøre, les skriptet den lagde og se på `git diff`.

**Vurder:** Be agenten beskrive lagene og kolonnene i `data/`. Hvordan kan du finne ut om beskrivelsen stemmer uten å spørre agenten igjen? Hvor nær var anslaget ditt, og tok du feil eller agenten? Hvilke bygg regnet agenten som bolig, og hva ville skjedd med svaret hvis fritidsbygg (16x) og garasjer (18x) var med? Hva måtte du bekrefte selv før du viste resultatet til noen? Finn én måte å kontrollere svaret på som ikke bruker agentens kode, for eksempel i QGIS.

**Variant (for de raske):** konverter dataene til EPSG:4326, fjern CRS-regelen fra instruksjonsfilen og kjør på nytt i en ny sesjon. Gjør agenten en feil? Ville du merket det hvis du ikke visste at den kunne skje?

```
# Lag en kopi av bygningspunktene i lengde/bredde (EPSG:4326) i stedet for meter (EPSG:25833)
# -t_srs er koordinatsystemet som skal brukes. Først kommer filen som lages, deretter filen den leses fra.
ogr2ogr -t_srs EPSG:4326 data/bygningspunkt_4326.gpkg data/bygningspunkt.gpkg
```

**Refleksjon:** hvilke regler fra din egen virksomhet burde stått i en slik fil? Avstanden er luftlinje: hvordan ville svaret endret seg med kjøreavstand i en fjordkommune, og hvordan ville du forklart det i en rapport?

### A.17.2 Prøv skills andre har laget

**Mål:** finn, vurder og bruk skills fra andre, og se hvordan de endrer måten du jobber med agenten på.

1. **Les før du installerer.** Åpne [grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) på GitHub og les `SKILL.md`. Hva ber den agenten om å gjøre? Er det noe du ikke ville latt agenten gjøre?
2. Installer på én av disse måtene (eller be agenten gjøre det):
  ```
  # Måte 1: installer som Claude Code-plugin fra den offisielle plugin-katalogen
  claude plugin install mattpocock-skills@claude-plugins-official
  # Måte 2: bruk Node til å hente skills fra GitHub. Du får velge hvilke skills du vil ha.
  npx skills@latest add mattpocock/skills
  # Måte 3 (manuelt): lag skills-mappen i prosjektet hvis den ikke finnes
  mkdir -p .claude/skills
  # Kopier mappen «grill-me» (lastet ned fra GitHub) inn i den
  cp -r grill-me .claude/skills/
  ```
3. Beskriv en analyse du vil gjøre, for eksempel en dekningsanalyse for legevakt i din region, og skriv `/grill-me`. Svar på spørsmålene til agenten er fornøyd.
4. Velg én skill til fra tabellen i kapittel 17.3, for eksempel discernment-nudge, verification-before-completion eller teach. Bruk den på analysen fra A.17.1.

**Vurder:** Hvilke spørsmål stilte grill-me som du ikke hadde tenkt på selv? Ble planen bedre, eller bare lengre? Hva gjorde den andre skillen annerledes enn agenten gjør uten den? **Refleksjon:** mange av de mest populære skillene er laget for å bremse agenten og spørre deg. Hvorfor tror du det er slik, og hvilken ville du anbefalt til en kollega?

### A.17.3 Lag en skill for ditt eget fagområde

**Mål:** lag en skill som gir agenten kunnskap om din virksomhet, ditt fagområde og dine problemstillinger, og finn ut om den hjelper.

1. Start i jobben din, ikke i verktøyet. Skriv ned tre situasjoner fra eget fagområde der en agent uten bakgrunnskunnskap ville bommet: interne begreper og forkortelser, datasett og systemer bare dere bruker, standarder og maler dere må følge, koordinatsystem og kilder dere alltid bruker, og vurderinger en kollega ville gjort automatisk.
2. Lag skillen. Du kan be `skill-creator` (fra anthropics/skills) hjelpe deg, eller skrive den selv:
  ```
  # Lag mappen for skillen. -p gjør at mellomliggende mapper lages samtidig.
  mkdir -p .claude/skills/mitt-fagomrade
  # Lag filen SKILL.md: en «description» som sier når skillen skal brukes, og en brødtekst med kunnskapen.
  touch .claude/skills/mitt-fagomrade/SKILL.md
  ```
3. Skriv inn det du la merke til i steg 1: begreper, datakilder, regler og vanlige feil. Skriv det slik du ville forklart det til en ny kollega.
4. Velg tre oppgaver fra egen jobb der du vet hva et godt svar er (gjerne anonymiserte eksempler). Kjør hver oppgave i en ny sesjon uten skill og med skill, og noter hva som ble annerledes.
5. Forbedre beskrivelsen (`description`) hvis skillen ikke ble brukt når den skulle.

**Vurder:** Hvordan vet du om skillen faktisk gjorde svarene bedre, og ikke bare annerledes? Hvor mange ganger må du kjøre en oppgave før du tror på forskjellen? **Refleksjon:** hva hører hjemme i en skill, og hva i instruksjonsfilen for ett prosjekt? Hvem i din virksomhet ville hatt nytte av skillen, og hva må være på plass før du tør dele den?

### A.17.4 Kortere oppgaver

- Sett opp en prosjektmappe med uv, git og en CLAUDE.md med reglene fra kapittel 17.1. Start agenten og spør: «Hva vet du om dette prosjektet?»
- Les `SKILL.md` til grill-me på GitHub før du installerer den. Hva ber den agenten om å gjøre?
- Hvilken av skillene i tabellen i 17.3 ville du installert først, og hvorfor?

## A.18 Kritisk vurdering og ansvar

### A.18.1 Finn feilen

**Mål:** øv på å vurdere et resultat du ikke har laget selv. **Data:** skriptet [`finn_feilen.py`](https://github.com/alexanno/is930-demoer/blob/main/modul-3/ovinger/finn_feilen.py), som ser KI-generert ut og kjører uten feilmelding. Det henter kommunegrenser for Agder fra [robhop/fylker-og-kommuner](https://github.com/robhop/fylker-og-kommuner) og befolkning fra SSB-rutenettet ([samme mappe](https://github.com/alexanno/is930-demoer/tree/main/modul-3/ovinger)), og lager en tabell og et kart over befolkningen i kommunene. Du får ikke vite om det er feil, eller hvor mange.

1. Kjør skriptet i mappen der filene ligger: `uv run finn_feilen.py`. uv henter pakkene første gang.
2. Se på tabellen i terminalen og kartet (`kart_befolkning.png`). Skriv ned førsteinntrykket: ser det rimelig ut?
3. Let etter feil uten agent i 15 minutter.
4. Be deretter agenten gå gjennom skriptet. Prøv også med `doubt-driven-development` eller `systematic-debugging`. Fant den det samme som deg?
5. Rett feilene og sammenlign resultatet med førsteinntrykket.

**Vurder:** Hva fikk deg til å mistenke hver feil: noe du visste om geodata, noe i tallene, eller noe på kartet? **Refleksjon:** hvilke feil fant du, og hvilke fant agenten? Hva sier det om hvem som bør vurdere hva?

### A.18.2 Samme spørsmål, ulike steder

**Mål:** oppdag at kvaliteten på svarene kan avhenge av hvor du spør om.

1. Velg to kommuner: en stor (for eksempel Kristiansand) og en liten (for eksempel Bykle eller Kautokeino).
2. Still samme spørsmål om begge, uten nettsøk: «Hvilke nabokommuner har kommunen?», «Hva heter de største tettstedene, og hvor mange bor der?», «Hva er de største arbeidsgiverne?»
3. Kontroller svarene mot SSB, Kartverket og Store norske leksikon.
4. Gjenta med en mindre modell, og med nettsøk slått på.

**Vurder:** Var feilene jevnt fordelt? Sa modellen fra når den var usikker? Hvilken av kildene du kontrollerte mot stoler du mest på, og hvorfor? **Refleksjon:** hva betyr dette for analyser av distrikts-Norge, og hvordan ville du merket det i en analyse der du ikke kjenner stedet?

### A.18.3 Kortere oppgaver

- Skriv fem setninger om hvordan du ville beskrevet KI-bruken i en rapport.
- Ville du levert resultatet til ledelsen i morgen? Hva måtte du visst først, og hvem ville vært uenig i konklusjonen?

## A.19 Fra problemstilling til prosjektskisse

Velg **én konkret problemstilling** fra din virksomhet (eller en offentlig eller tenkt virksomhet du beskriver kort). Lag en prosjektskisse som dekker punktene i kapittel 19: problem og brukere, datasett og kilder, anvendelse av fagstoffet, løsningsskisse med figurer, kompleksitet, risiko og begrensninger, alternative løsninger, og en prototype laget med KI-agent. Skriv for en leser som kjenner geografisk IT og KI, men ikke virksomheten din.
