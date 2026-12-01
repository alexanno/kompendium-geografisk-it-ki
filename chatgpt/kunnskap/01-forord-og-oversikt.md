# Forord og slik bruker du kompendiet

Dette kompendiet er en samlet innføring i geografisk IT og i hvordan kunstig intelligens (KI) kan brukes på geografiske data. Det er skrevet for deg som har teknisk eller faglig bakgrunn, men ikke trenger å kunne GIS fra før: du skal komme fra «hva er egentlig et koordinatsystem?» til å kunne lede en KI-agent gjennom en geografisk analyse, og vurdere om svaret holder.

Kompendiet er *frittstående*. Det er utviklet i tilknytning til videreutdanningsemnet IS-930 *Introduksjon til geografisk IT og kunstig intelligens* (Universitetet i Agder, høst 2026), men kan leses uten kurset. Stoffet er ordnet *etter tema*, ikke etter undervisningsrekkefølge, i fem deler:

1. **Grunnlag** (kap. 1–3): hvorfor geografiske data, koordinater og datamodeller, kartografi.
2. **Data** (kap. 4–7): aktører i Norge, datakilder, datakvalitet og lagringsformater.
3. **Lagring, tjenester og analyse** (kap. 8–12): databaser, API-standarder, geografiske operasjoner, ruteberegning og analyse av nærhet, tetthet og dekning.
4. **Verktøy og arkitektur** (kap. 13–15): verktøylandskapet, kommandolinje og biblioteker, arkitekturer.
5. **KI-agenter og ansvar** (kap. 16–19): agenter, oppsett og skills, kritisk vurdering, og hvordan du skisserer et prosjekt.

| Du vil … | Start her |
|---|---|
| forstå grunnbegrepene (CRS, vektor, raster, kartmetoder) | Kap. 1–3 |
| finne og vurdere data | Kap. 4–7 |
| gjøre analyser med SQL, Python eller kommandolinje | Kap. 8, 10–12 og 14 |
| velge verktøy og arkitektur for en løsning | Kap. 13–15 |
| bruke en KI-agent på geodata, og stole riktig på den | Kap. 16–18 |
| planlegge et eget prosjekt | Kap. 19 |
| øve | Vedlegg A: oppgaver |

Kompendiet er skrevet av Claude (KI) i samarbeid med Alexander S. Nossum, og det er en del av poenget: kapittel 18.6 forklarer hvordan arbeidet ble delt.

> **Demo/eksempel:** Kompendiet finnes også som en *skill* og *plugin* som KI-agenter kan slå opp i (kapittel for kapittel, slik at agenten bare leser det den trenger). Alt ligger i repoet [kompendium-geografisk-it-ki](https://github.com/alexanno/kompendium-geografisk-it-ki). Kort oppskrift:
>
> - **Claude Code:** `/plugin marketplace add alexanno/kompendium-geografisk-it-ki`, deretter `/plugin install kompendium-geo-ki@kompendium-geografisk-it-ki`.
> - **Codex, Gemini CLI, Cursor, GitHub Copilot og andre agenter som støtter skills:** `npx skills add alexanno/kompendium-geografisk-it-ki`.
> - **ChatGPT:** last opp filene i mappen `chatgpt/kunnskap/` til en egen GPT eller et prosjekt, og lim inn `chatgpt/instruksjoner.md`. Skills i ChatGPT-appen og Codex er beskrevet i README.
> - **Andre:** gi agenten filen `AGENTS.md` og mappen `skills/geo-it-ki/`.
>
> Etterpå kan du skrive for eksempel «bruk skillen geo-it-ki» eller bare stille et spørsmål om geodata. Se README i repoet for detaljer og feilsøking.
>
> **To skills for deg som studerer:** pluginen har også `geo-quiz` og `geo-julekalender`. Begge henter stoffet fra kompendiet.
>
> - **Quiz:** skriv «lag en quiz» (eller `/kompendium-geo-ki:geo-quiz` i Claude Code). Tema og spørsmål trekkes tilfeldig, med både flervalg og fritekst. Du kan styre det selv, for eksempel «10 spørsmål om kapittel 12, bare fritekst, vanskelig, fasit til slutt».
> - **Adventskalender:** skriv «åpne dagens luke» (eller `/kompendium-geo-ki:geo-julekalender`). Hver dag i desember får du en ny fakta fra kompendiet og en teknisk oppgave med en vri, som du sender inn til vurdering hos Professor Kvist.

Hvert kapittel starter med en blå *kort sagt*-boks og slutter med kilder. Grå *demo*-bokser peker til interaktive demoer på [alexanno.github.io/is930-demoer](https://alexanno.github.io/is930-demoer/), og eksempelkode og notebooks ligger i [eksempelrepoet](https://github.com/alexanno/IS930-forelesningsdev/) (se vedlegg B). Der kapittelet har tilhørende øvelser, står det en stiplet *oppgave*-boks som peker til vedlegg A. Til slutt finnes en ordliste og en litteraturliste.

Kompendiet er basert på kursmaterialet nevnt i vedlegg C. Der teksten går utover det, er den merket slik:

> **Utdypning fra nett (ikke fra grunnmaterialet):** Gult felt som dette inneholder stoff hentet fra eksterne kilder (som primærkilder, standarder og dokumentasjon) som ikke inngikk i grunnmaterialet. Kildene står i kapittelets kilder og i «Tilleggskilder fra nett» bakerst.

Siden er laget for å kunne skrives ut (Ctrl/Cmd+P): innholdsfortegnelsen skjules og hvert kapittel starter på ny side. Kompendiet følger Rød, J. K. (2023): *GIS – Verktøy for å forstå verden*, 2. utgave, Fagbokforlaget, som anbefalt lærebok. Priser, versjoner og funksjoner i programvare endrer seg raskt; kapitlene om verktøy og KI er sist kontrollert i november 2026.


---

# Oversikt: kapitler, kort sagt og seksjoner

Les denne først. Slå deretter opp bare filen eller seksjonen du trenger.

## 1. Hvorfor geografiske data og visualisering?  (Del I · Grunnlag)

- Nesten alt vi måler skjer et sted. Med posisjon blir mønstre, sammenhenger og avvik synlige som tabeller skjuler.
- Samme data kan se helt ulike ut avhengig av representasjonen, og kartet kan avsløre mer enn tiltenkt (personvern, sikkerhet).
- Fravær av data er også informasjon, men først når data vises i tid og rom.

Seksjoner: 1.1 Data versus kartvisualisering; 1.2 New York Times: The Privacy Project; 1.3 Strava og militærbaser; 1.4 AIS-data: fiskebåt som slår av AIS

## 2. Grunnbegreper: koordinater, projeksjoner og datamodeller

- Jorden er en kule (nærmere en ellipsoide), kartet er flatt. En kartprojeksjon flytter posisjoner fra kule til flate, og ingen projeksjon bevarer både vinkler og areal.
- Et koordinatsystem (CRS) bestemmer hva tallene betyr. Feil CRS gir stille feil i alle senere beregninger.
- Vektor = punkter, linjer og flater med attributter. Raster = rutenett av celler med verdier.
- For norske data: bruk EUREF89 UTM (EPSG:25832/25833) når du måler i meter.

Seksjoner: 2.1 Projeksjoner og forvrengning; 2.2 Koordinatsystemer; 2.3 Geometritypene og datamodellen

## 3. Kartografi og visualiseringsmetoder

- Metode, klasser og farger bestemmer hva kartet forteller. Velg metode ut fra datatypen.
- Choropleth for rater/tettheter, proporsjonale sirkler for totaler, dot density for konsentrasjon, kartogram når geografien kan forlates, heatmap for tetthetsflate.
- Fargeskala følger dataene: sekvensiell, divergerende eller kvalitativ. Unngå regnbue; test for fargesynsavvik.

Seksjoner: 3.1 Fem tematiske kartmetoder; 3.2 Klassifisering; 3.3 Fargebruk; 3.4 Bakgrunnskart er ikke nøytrale

## 4. Norges geografiske økosystem  (Del II · Data)

- Geodata produseres, forvaltes og deles gjennom samarbeid mellom stat, kommuner og private, styrt av lover og fellesløsninger.
- Kartverket står i midten. Sentrale samarbeid: Norge digitalt, Geovekst, Nasjonalt geodataråd.
- Å kjenne aktørene gjør det lettere å finne data, forstå opphavet og vite hvem som har ansvaret.

## 5. Datakilder

- Hvilke data du bruker påvirker kvalitet, presisjon, kompletthet og hva du har lov til å gjøre.
- Bakgrunnskart = ferdig stilt, for orientering. Vektordata = geometri og attributter, for analyse og egen stil.
- Norske autoritative data: Geonorge. Globale åpne data: OpenStreetMap og Overture Maps. Statistikk: SSB.
- Det meste fra Kartverket er gratis; unntakene er hovedsakelig ortofoto og detaljerte data (FKB). Laserdata og høydemodeller er gratis fra høydedata.no.

Seksjoner: 5.1 Bakgrunnskart; 5.2 Vektordata; 5.3 Betalte data i Norge; 5.4 Slik får du tak i OpenStreetMap-data; 5.5 Bakgrunnskart versus vektordata

## 6. Datakvalitet, metadata og lisens

- Et datasett som ser riktig ut kan likevel være gammelt, unøyaktig, ufullstendig eller ha en lisens du ikke kan bruke.
- Metadata (data om data) følger ISO 19115. Kvalitet beskrives med fem elementer fra ISO 19157.
- Det som teller mest: er dataene *egnet til formålet*?
- Metadata forteller hva dataene skal være. Egne tester viser hva de faktisk er.

Seksjoner: 6.1 Sjekkliste før du tar i bruk et datasett; 6.2 Fem kvalitetselementer (ISO 19157); 6.3 Metadata i praksis; 6.4 Enkle tekniske kontroller; 6.5 Lisens

## 7. Lagringsformater

- Standardvalg for nye prosjekter: **GeoPackage**. Web og utveksling: **GeoJSON**. Unngå Shapefile i nye prosjekter hvis du kan.
- SOSI brukes i norsk forvaltning (f.eks. reguleringsplaner til kommunen).
- Cloud native-formater (FlatGeobuf, GeoParquet, PMTiles, COG) leses direkte fra skylagring uten å laste ned alt.

Seksjoner: 7.1 Rene filformater; 7.2 Fildatabaser; 7.3 Cloud native geospatial (vektor)

## 8. Databaser og lagringsstrukturer  (Del III · Lagring, tjenester og analyse)

- Spatial SQL er deklarativt, skalerer (romlig indeks) og er overførbart (ST_-funksjoner fra OGC Simple Features).
- Standard delt geodatabase: PostgreSQL + PostGIS. Raskt analyseverktøy på én maskin: DuckDB.
- Fil, database eller objektlagring? Velg ut fra hvem som skriver, hvor mange som leser og hvor ofte dataene endres.
- Cloud native-filer på objektlagring fungerer som en skrivebeskyttet «database» via HTTP range requests.

Seksjoner: 8.1 Hvorfor spatial SQL?; 8.2 Databaser med geografisk støtte; 8.3 Fil, database eller objektlagring?; 8.4 Cloud native som skrivebeskyttet database

## 9. API-standarder og tjenester

- Data deles stadig oftere som tjenester. Standarder gjør at QGIS, nettkart og skript kan bruke ulike servere likt.
- Velg ut fra behov: *vise* (WMS/WMTS), *hente data* (WFS/WCS), *finne data* (CSW/STAC), *kjøre analyse* (WPS).
- OGC API-ene (Features, Tiles, Maps, Coverages, Processes, Records, EDR) er moderne REST/JSON-etterfølgere til de klassiske tjenestene.
- De-facto-standarder (XYZ, MVT, ArcGIS REST, STAC) er ikke OGC, men utbredt.

Seksjoner: 9.1 Klassiske OGC-standarder; 9.2 Nyere OGC API-standarder; 9.3 De-facto-standarder

## 10. Geografiske operasjoner

- Seks operasjoner dekker mesteparten av geografisk databehandling: buffer, klipp, romlig kobling, nærhet, aggregering og overlay.
- Bruk et projisert koordinatsystem i meter før du måler (EPSG:25832/25833).
- Clip beholder bare A sine attributter, intersection/union kombinerer A og B, difference gir A minus B.
- Samme operasjoner finnes i QGIS, SQL (DuckDB/PostGIS), geopandas og ogr2ogr.

Seksjoner: 10.1 Seks operasjoner; 10.2 Klipp, intersect eller overlay?; 10.3 Tekniske eksempler

## 11. Ruteberegning og nettverksanalyse

- Luftlinje er sjelden nok. Ruteberegning regner på et nettverk (graf) av noder og kanter, der hver kant har en kostnad.
- «Best» finnes ikke i seg selv: en rute er best *relativt til en kostnadsfunksjon* (lengde, tid, komfort, sol). Samme graf og samme algoritme gir ulike ruter når vektene endres.
- Samme graf gir mer enn a-til-b: rekkefølge på flere stopp, isokroner, tilgjengelighet til nærmeste tjeneste og hvilke strekninger som er kritiske.
- Norsk vegdata: NVDB. De fleste åpne rutemotorer bruker OpenStreetMap. Start gjerne med OpenRouteService, og bruk osmnx når du vil forstå hva som skjer.

Seksjoner: 11.1 Grafen og kostnadsfunksjonen; 11.2 A-til-B og flere stopp; 11.3 Isokroner; 11.4 Mer enn en rute; 11.5 Case: løpetur med sol som kriterium; 11.6 Data og verktøy

## 12. Nærhet, tetthet og dekning

- Tre analysetyper svarer på de fleste «hvor»-spørsmål: hvor langt er det til nærmeste (nærhet), hvor er det mest av noe (tetthet og klynger), og hvor mange nås av en tjeneste (dekning).
- Analysene er enkle å kjøre, særlig med en agent, men svaret styres av valg som ofte tas uten at noen merker det: avstandsmål, terskel, aggregeringsenhet og hvem som telles.
- Metoden og parameterne må følge med kartet. Vis alltid antall per areal eller per innbygger, ikke bare antall.
- Sjekk metoden, ikke bare svaret: samme tall kan komme fra feil metode.

Seksjoner: 12.1 Nærhet; 12.2 Tetthet og klynger; 12.3 Dekning; 12.4 Valgene som styrer svaret; 12.5 Casestudier; 12.6 Eksempel: samme spørsmål, ulike modeller

## 13. Verktøylandskapet  (Del IV · Verktøy og arkitektur)

- Fem kategorier: desktop-GIS, web-GIS/plattformer, kartservere, databaser, kommandolinje og biblioteker. De overlapper.
- Velg kategori ut fra oppgaven. Tre spørsmål: hvor store er dataene, hvor ofte skal det gjøres, hvem skal bruke resultatet?
- Velg det enkleste verktøyet som løser oppgaven. Åpen kildekode ≠ gratis drift.

Seksjoner: 13.1 Velg kategori ut fra oppgaven; 13.2 Desktop-GIS; 13.3 Web-GIS og kartplattformer; 13.4 Kartservere og tjenester; 13.5 Slik velger du

## 14. Kommandolinje og biblioteker

- Kode og kommandolinje gjør arbeid repeterbart, delbart og kvalitetssikret. Her er KI-agenter mest nyttige.
- [GDAL](https://gdal.org/) (`ogr2ogr`, `gdal_translate`, `gdalwarp`) ligger under de fleste GIS-verktøy.
- Python: geopandas, shapely, pyproj, rasterio, duckdb. JavaScript: MapLibre GL JS, Leaflet, OpenLayers, Turf.js.
- `uv` lar deg kjøre Python-eksempler uten å sette opp miljø.

Seksjoner: 14.1 GDAL og ogr2ogr; 14.2 Andre kommandolinjeverktøy; 14.3 Python-biblioteker; 14.4 JavaScript-biblioteker; 14.5 Kom i gang uten oppsett: uv

## 15. Arkitekturer og stack-valg

- Fire mønstre: frontend-only, frontend + backend-API (+ PostGIS), 3-lags med kartserver, og caching/tile-pyramider.
- Hovedregel: velg det enkleste mønsteret som løser oppgaven. Mønstrene kan kombineres.
- Frontend-only er ikke «uten backend»: du er klient i andres 3-lags arkitektur. Alt er offentlig, så aldri hemmelige nøkler.
- Én HTML-fil eller kompilert løsning? Behov for å skrive data, skjule noe eller styre tilgang krever backend.

Seksjoner: 15.1 Fire mønstre; 15.2 Velg arkitektur; 15.3 Stack-valg når en agent skal bygge

## 16. KI-agenter og geografisk IT  (Del V · KI-agenter og ansvar)

- En KI-agent er en språkmodell som resonnerer, bruker verktøy og jobber i en løkke: planlegge, handle, observere, justere.
- Agenter kan lite på egen hånd: feil CRS, lange feilkjeder og hallusinering er typiske fallgruver.
- Fire nivåer for å gi agenten mer: prompt engineering → instruksjoner → skills → MCP. Praktisk oppsett står i kapittel 17.
- Agenten er en rask praktikant: du må kunne kontrollere resultatet.

Seksjoner: 16.1 Hva er en KI-agent?; 16.2 Hva agenter er gode på, og hvor det går galt; 16.3 Fra prompt til MCP; 16.4 Slik styrer du en agent; 16.5 Superhelt eller praktikant?

## 17. Agenten i praksis: oppsett, instruksjoner og skills

- Språkmodellen regner ikke, den skriver kode som regner. Oppsettet er derfor kjernen: en prosjektmappe, git, uv og en kort instruksjonsfil.
- Instruksjonsfilen gjelder alltid. En skill er med bare med beskrivelsen til den trengs. MCP gir verktøy og live data, og plugins pakker det hele sammen.
- Les skills før du installerer dem: de er instruksjoner (og iblant skript) som agenten følger med dine tillatelser.
- Lag egne skills fra eget fagfelt, og test dem med og uten på samme oppgave. Spørsmålet er om svarene ble *bedre*, ikke bare annerledes.

Seksjoner: 17.1 Oppsett: agent, uv og instruksjonsfil; Data; Regler; 17.2 Instruksjoner, skills, MCP og plugins: hva gjelder når?; 17.3 Skills andre har laget, og egne skills; 17.4 Eksempel: tre økter i terminalen

## 18. Kritisk vurdering og ansvar

- En agent leverer en ferdig analyse med kart på minutter. Det gjør det vanskeligere, ikke lettere, å oppdage når den er feil.
- Feilene endrer seg med hver ny modell. Det som varer, er fagkunnskapen og vanen med å stille spørsmål, ikke en sjekkliste.
- Tre vaner: gjør deg opp en mening først, spør hvordan det kunne vært feil, og se det fra en annens ståsted.
- Agenten tar ikke ansvar. Du må kunne si hva KI gjorde, og hva du selv vurderte.

Seksjoner: 18.1 Dømmekraft i stedet for oppskrift; 18.2 Tre vaner; 18.3 Hvor skjevheter kommer fra; 18.4 La verktøyene trene deg, ikke erstatte deg; 18.5 Når passer KI, og når passer det ikke?; 18.6 Ansvar og åpenhet

## 19. Fra problemstilling til prosjektskisse

- Et godt prosjekt starter i et problem og en bruker, ikke i et verktøy. Skriv først hva som skal bli bedre, for hvem, og hvordan du vil se at det ble det.
- En skisse har seks deler: problem, data, løsningsskisse, kompleksitet, risiko og alternativer. Hver del bruker kapitlene i dette kompendiet.
- Skill det som er enkelt (kjente verktøy og standardmetoder) fra det som er vanskelig (datakvalitet, tilgang, drift, personvern, vurdering av KI-resultater).
- Bygg en liten prototype av den risikable delen, med åpne eller syntetiske data. Den viser hva du faktisk vet.

Seksjoner: 19.1 Problem, brukere og behov; 19.2 Data og datakilder; 19.3 Løsningsskisse; 19.4 Kompleksitet: hva er enkelt, hva er vanskelig?; 19.5 Risiko, begrensninger og omfang; 19.6 Alternative løsninger; 19.7 Prototype og proof of concept; 19.8 Fra skisse til kravspesifikasjon

## Oppgaver  (Vedlegg A)

Seksjoner: Data til de lengre oppgavene; A.1 Hvorfor geografiske data og visualisering?; A.2 Grunnbegreper; A.3 Kartografi og visualiseringsmetoder; A.4 Norges geografiske økosystem; A.5 Datakilder; A.6 Datakvalitet, metadata og lisens; A.7 Lagringsformater; A.8 Databaser og lagringsstrukturer; A.9 API-standarder og tjenester; A.10 Geografiske operasjoner; A.11 Ruteberegning og nettverksanalyse; A.12 Nærhet, tetthet og dekning; A.13 Verktøylandskapet; A.14 Kommandolinje og biblioteker; A.15 Arkitekturer og stack-valg; A.16 KI-agenter og geografisk IT; A.17 Agenten i praksis; A.18 Kritisk vurdering og ansvar; A.19 Fra problemstilling til prosjektskisse

## Eksperimenter og eksempler  (Vedlegg B)

Seksjoner: B.1 Demoer (is930-demoer); B.2 Eksperimenter og eksempeldata (IS930-forelesningsdev)

## Om kurset og endringslogg  (Vedlegg C)

Seksjoner: C.1 Læringsmål; C.2 Samlinger og kapitler; C.3 Endringslogg

## Ordliste

## Litteratur og kilder

Seksjoner: Lærebok; Artikler og bøker; Standarder og spesifikasjoner; Tilleggskilder fra nett (brukt i gule felt)
