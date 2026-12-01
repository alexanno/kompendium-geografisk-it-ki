# Kompendium: Geografisk IT og kunstig intelligens (v1.0, komplett tekstutgave)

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


---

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


---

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


---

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


---

# 13. Verktøylandskapet

*Del IV · Verktøy og arkitektur*

> **Kort sagt:**
> - Fem kategorier: desktop-GIS, web-GIS/plattformer, kartservere, databaser, kommandolinje og biblioteker. De overlapper.
> - Velg kategori ut fra oppgaven. Tre spørsmål: hvor store er dataene, hvor ofte skal det gjøres, hvem skal bruke resultatet?
> - Velg det enkleste verktøyet som løser oppgaven. Åpen kildekode ≠ gratis drift.

## 13.1 Velg kategori ut fra oppgaven

| Jeg vil … | Start med | Fordi |
|---|---|---|
| undersøke et ukjent datasett visuelt | Desktop-GIS | Raskt og visuelt, uten kode |
| lage et kart å dele | Web-GIS-plattform | Enkel deling via web |
| gjøre data tilgjengelig som tjeneste | Kartserver | Standardiserte grensesnitt |
| kjøre samme analyse på millioner av objekter eller gjenta den ukentlig | Database (SQL) | Skalerer, spørringen dokumenterer analysen |
| konvertere mange filer / automatisere | Kommandolinje (GDAL) | Kan gjentas og skriptes |
| lage egen kartapp | JavaScript-bibliotek (MapLibre) | Full kontroll |
| analysere stedfestede data sammen med tabeller og statistikk | Python (geopandas, DuckDB) | Kombineres med øvrig dataanalyse |

**Tre spørsmål:** (1) *Størrelse*: tusenvis av objekter går i nesten alt, millioner peker mot database eller GeoParquet. (2) *Hyppighet*: én gang = klikk i GIS, gjentatt = skript/SQL. (3) *Brukere*: bare deg, kolleger eller bredt publikum?

## 13.2 Desktop-GIS

| Programvare | Lisens | Hovedbruk |
|---|---|---|
| [QGIS](https://qgis.org/) | Åpen (GPL) | Fullverdig GIS med plugins og Python. Standardverktøyet i dette kompendiet. |
| [ArcGIS Pro](https://www.esri.com/en-us/arcgis/products/arcgis-pro/overview) | Kommersiell (Esri) | Esri-økosystemet. I Norge selges og støttes av Geodata AS. |
| [Norkart GISLINE](https://www.norkart.no/) | Kommersiell | Kommunal kart- og planforvaltning, ofte koblet til Matrikkelen |
| [Norconsult WinMap](https://www.norconsult.no/) | Kommersiell | Teknisk infrastruktur (vann/avløp, veg, eiendom) |
| [AutoCAD Map 3D](https://www.autodesk.com/products/autocad/included-toolsets/autocad-map-3d) | Kommersiell (Autodesk) | CAD-basert GIS |

## 13.3 Web-GIS og kartplattformer

| Programvare | Lisens | Hovedbruk |
|---|---|---|
| [GeoLibre](https://geolibre.app/) | Åpen | Nettleserbasert GIS; leser skybaserte formater og kjører spatial SQL i nettleseren |
| [ArcGIS Online](https://www.arcgis.com/) | Kommersiell | Kart, apper og dashboards uten egen serverdrift |
| [Felt](https://felt.com/) | Kommersiell, gratisnivå | Samarbeidskart |
| [Mapbox](https://www.mapbox.com/) | Kommersiell, gratisnivå | Utviklerplattform: fliser, stiler, søk, ruting |
| [CARTO](https://carto.com/) | Kommersiell | Analyse/visualisering oppå skydatabaser (BigQuery, Snowflake, Databricks) |
| [Kepler.gl](https://kepler.gl/) | Åpen (MIT) | Store punkt- og bevegelsesdata i nettleseren |

## 13.4 Kartservere og tjenester

| Programvare | Lisens | Hovedbruk |
|---|---|---|
| [GeoServer](https://geoserver.org/) | GPL | Java-kartserver; WMS, WFS, WCS, WMTS fra filer og databaser |
| [MapServer](https://mapserver.org/) | MIT-stil | Rask kartserver (C), tekstfilkonfig; WMS og WFS |
| [QGIS Server](https://docs.qgis.org/latest/en/docs/server_manual/) | GPL | Publiserer QGIS-prosjekt som WMS/WFS/OGC API med samme symbolikk |
| [MapProxy](https://mapproxy.org/) | Apache | Cache/proxy foran andre tjenester; gjør en treg WMS rask som WMTS |
| [pygeoapi](https://pygeoapi.io/) | MIT | Python-server for OGC API (Features, Tiles, Records, Processes) |
| [pg_featureserv](https://github.com/CrunchyData/pg_featureserv) / [pg_tileserv](https://github.com/CrunchyData/pg_tileserv) | Apache | PostGIS-tabell til OGC API Features / vektorfliser |
| [Martin](https://maplibre.org/martin/) | Apache | Vektorfliser fra PostGIS, PMTiles, MBTiles |
| [TiTiler](https://developmentseed.org/titiler/) | MIT | Rasterfliser on-demand fra COG |
| [ArcGIS Enterprise](https://www.esri.com/en-us/arcgis/products/arcgis-enterprise/overview) | Kommersiell | Esris serverplattform for egen drift |

## 13.5 Slik velger du

- Åpen kildekode er ikke det samme som gratis drift: du sparer lisens, men betaler med tid til installasjon, oppdatering og sikkerhet.
- Kommersielle plattformer gir mindre drift og støtte, men binder deg til en leverandør. Sjekk prisnivå og hvilke formater du kan ta med ut igjen.
- Mange norske virksomheter har allerede en plattform (Geodata AS/Esri, Norkart). Undersøk hva dere har før dere velger nytt.

*Priser, gratisnivåer og funksjoner endres raskt; sjekk leverandørens egne sider.*

> **Oppgaver:** se vedlegg A, kapittel 13 (velg kategori for dine egne oppgaver, GeoLibre, WMTS i QGIS).

> **Kilder:** [QGIS User Guide](https://docs.qgis.org/latest/en/docs/user_manual/index.html), [GeoLibre Tutorials](https://geolibre.app/tutorials/), [OSGeo: Software projects](https://www.osgeo.org/projects/), [GeoServer](https://docs.geoserver.org/), [QGIS Server](https://docs.qgis.org/latest/en/docs/server_manual/) og [pygeoapi](https://docs.pygeoapi.io/)-dokumentasjon, [Awesome Geospatial](https://github.com/sacridini/Awesome-Geospatial), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/). Rød (2023).


---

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

Fra GDAL 3.11 finnes også en samlet kommando (`gdal vector convert`, `gdal raster info`); de klassiske kommandoene over fungerer i alle versjoner. På Windows brukes OSGeo4W Shell (følger med QGIS), på Mac `brew install gdal`. Buffer, klipp og dissolve med `ogr2ogr` står i kapittel 10.3. Se [ogr2ogr-dokumentasjonen](https://gdal.org/en/stable/programs/ogr2ogr.html).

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

> **Oppgaver:** se vedlegg A, kapittel 14 (ogrinfo/ogr2ogr, geopandas med uv, Turf.js).

> **Kilder:** [GDAL: ogr2ogr](https://gdal.org/en/stable/programs/ogr2ogr.html), [GeoPandas: Getting started](https://geopandas.org/en/stable/getting_started.html), [Geographic Data Science with Python](https://geographicdata.science/book/) (Rey, Arribas-Bel og Wolf), [uv-dokumentasjon](https://docs.astral.sh/uv/), [MapLibre GL JS-dokumentasjon](https://maplibre.org/maplibre-gl-js/docs/). Flere GDAL-oppgaver: [GDAL og ogr2ogr: tutorial](https://github.com/alexanno/GeografiskAI_UiA_IS-218/blob/main/V2025/03-Geografiske%20informasjonssystemer/tutorials.md#gdal-og-ogr2ogr).


---

# 15. Arkitekturer og stack-valg

> **Kort sagt:**
> - Fire mønstre: frontend-only, frontend + backend-API (+ PostGIS), 3-lags med kartserver, og caching/tile-pyramider.
> - Hovedregel: velg det enkleste mønsteret som løser oppgaven. Mønstrene kan kombineres.
> - Frontend-only er ikke «uten backend»: du er klient i andres 3-lags arkitektur. Alt er offentlig, så aldri hemmelige nøkler.
> - Én HTML-fil eller kompilert løsning? Behov for å skrive data, skjule noe eller styre tilgang krever backend.

## 15.1 Fire mønstre

| Mønster | Skisse | Passer når | Passer ikke når | Eksempel |
|---|---|---|---|---|
| 1. Frontend-only | Nettleser → andres tjenester / egne statiske filer | Åpne data, prototyper, enkel publisering uten drift | Du må skrive data, holde noe hemmelig, styre tilgang | Frontend-only kartapp |
| 2. Frontend + API (+ PostGIS) | Nettleser → API → database | Data som endres, egne spørringer, skjule nøkler/passord | Statiske filer holder | [postgis-sql-api](https://github.com/alexanno/postgis-sql-api) |
| 3. 3-lags med kartserver | Klient → kartserver → database/filer | Mange ulike klienter via standardtjenester | Liten app for få brukere | Geonorge, GeoServer + PostGIS |
| 4. Caching og tile-pyramider | Nettleser → cache/CDN → kartserver/fliser | Mange brukere, tunge kart, data endres sjelden | Data endres hele tiden / unike spørringer | Kartverkets fliser, PMTiles |

### 1. Frontend-only

**Variant a:** appen bruker andres tjenester (Kartverket, Geonorge, OSM) – du er klient i deres 3-lags arkitektur. **Variant b (cloud native):** egne filer (PMTiles, COG, GeoParquet) på statisk lagring leses direkte. *Pris:* alt er offentlig (nøkler i kode kan leses av alle), og i variant a er du avhengig av at andre holder tjenestene oppe og beholder vilkårene.

> **Demo/eksempel:** [Frontend-only kartapp](https://alexanno.github.io/is930-demoer/Frontend-only%20kartapp/index.html): én HTML-fil med kartfliser, et WMS-lag og oppslag på stedsnavn, kommune og høyde fra Kartverket, Miljødirektoratet, OSM og Geonorge. Bruker ES-moduler, så åpnes via lokal server.

> *[Figur utelatt i tekstutgaven]* **Figur 21.** Frontend-only kartapp etter et klikk i kartet. Panelet viser URL-ene appen kalte (Geonorges høydedata og kommuneinfo): nettleseren er klient i andres tjenester. Figuren viser: Frontend-only kartapp med Kartverket-kart og oppslag etter klikk.

### 2. Frontend + backend-API + PostGIS

Et API tar imot forespørsler, spør PostGIS og returnerer f.eks. GeoJSON. Nettleseren får aldri databasepassordet. I virkelige løsninger lages faste endepunkter (`/skoler?kommune=4204`) eller ferdige verktøy som [pg_featureserv](https://github.com/CrunchyData/pg_featureserv) eller Supabase (se også [supabase_geojson_sqlapi](https://github.com/alexanno/supabase_geojson_sqlapi)). Å sende fri SQL fra nettleseren er kun egnet i undervisning med en lesebruker.

### 3. 3-lags med kartserver

Presentasjon, logikk og data i hvert sitt lag. Standardtjenester (WMS, WFS, OGC API) lar mange klienter (nettleser, QGIS, andre systemer) bruke samme tjeneste. Slik er Geonorges tjenester bygget. Kostnad: du må selv drifte, oppdatere og sikre serveren.

### 4. Caching og tile-pyramider

Ferdige fliser for alle zoomnivåer (en pyramide) i cache eller CDN slipper serveren å tegne på nytt. Raskt og billig, men best når dataene sjelden endres. Legges som regel oppå mønster 2 eller 3.

> *[Figur utelatt i tekstutgaven]* **Figur 22.** **Fire arkitekturmønstre.** Pilene viser hvem som spør hvem. Mønstrene kan kombineres, for eksempel frontend + API + PostGIS med cache foran.

## 15.2 Velg arkitektur

| Spørsmål | Peker mot |
|---|---|
| Åpne data som sjelden endres? | Frontend-only (evt. cloud native) |
| Må noen endre data, eller noe holdes hemmelig? | Frontend + backend-API |
| Skal mange ulike systemer bruke tjenesten? | 3-lags med standardtjenester |
| Mange brukere eller tunge kart? | Legg til caching |

## 15.3 Stack-valg når en agent skal bygge

| Kriterium | Frontend + backend (kompilert) | Én HTML-fil |
|---|---|---|
| Deploy | Bygg-steg og server/container | Kopier filen til statisk vert |
| Vedlikehold | Mange avhengigheter | Få avhengigheter, all kode i én fil |
| Sikkerhet | Nøkler/passord kan holdes på server | Alt synlig; aldri hemmelige nøkler |
| Datamengde | Store data via database | Små data eller skybaserte formater |
| Hvem kan endre koden? | Utviklere | Alle som kan lese HTML, også agenten |

Den enkleste løsningen som oppfyller kravene vinner. Så snart du trenger å skrive data, skjule en nøkkel eller styre tilgang, trenger du backend.

> **Oppgaver:** se vedlegg A, kapittel 15 (tegn en arkitektur, avhengighet av andres tjenester, velg stack).

> **Kilder:** [MapLibre: Add a WMS source](https://maplibre.org/maplibre-gl-js/docs/examples/add-a-wms-source/), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/), [postgis-sql-api](https://github.com/alexanno/postgis-sql-api) og [supabase_geojson_sqlapi](https://github.com/alexanno/supabase_geojson_sqlapi) (GitHub), [PMTiles-dokumentasjon](https://docs.protomaps.com/pmtiles/), [OSM: bruksregler for fliser](https://operations.osmfoundation.org/policies/tiles/), [Kartverkets WMTS GetCapabilities](https://cache.kartverket.no/v1/wmts/1.0.0/WMTSCapabilities.xml), [AGENTS.md](https://agents.md/), [Claude Code: Best practices](https://code.claude.com/docs/en/best-practices).


---

# 16. KI-agenter og geografisk IT

*Del V · KI-agenter og ansvar*

> **Kort sagt:**
> - En KI-agent er en språkmodell som resonnerer, bruker verktøy og jobber i en løkke: planlegge, handle, observere, justere.
> - Agenter kan lite på egen hånd: feil CRS, lange feilkjeder og hallusinering er typiske fallgruver.
> - Fire nivåer for å gi agenten mer: prompt engineering → instruksjoner → skills → MCP. Praktisk oppsett står i kapittel 17.
> - Agenten er en rask praktikant: du må kunne kontrollere resultatet.

## 16.1 Hva er en KI-agent?

En KI-agent er en språkmodell (LLM) som kan resonnere, bruke verktøy og jobbe i en løkke: **1) resonnering** («hva trenger jeg?»), **2) verktøykall** (kjør kode, kall API eller MCP-server), **3) observasjon** (resultat eller feilmelding). Resultatet går tilbake til modellen til oppgaven er løst. Hver runde gir ny informasjon, så agenten kan oppdage og rette egne feil, men en feil tidlig i løkken kan også forplante seg.

*Eksempel:* «Jeg trenger kommunegrensene» → agenten henter fra Geonorge og leser inn med geopandas → resultatet viser at CRS mangler → neste runde: sjekk og sett CRS.

> *[Figur utelatt i tekstutgaven]* **Figur 23.** **Agent-løkken.** Hver runde gir modellen ny informasjon, slik at agenten kan oppdage og rette feil, men en tidlig feil kan også følge med hele veien.

## 16.2 Hva agenter er gode på, og hvor det går galt

| Godt egnet | Typiske feil |
|---|---|
| Skrive og forklare spatial SQL | Koordinatsystem: buffer i grader i stedet for meter; blanding av 4326 og UTM |
| GDAL-kommandoer og små geopandas-skript | Oppdiktede lag og kolonner |
| Prototype en kartapp raskt | Utdaterte API-er (kode mot eldre bibliotekversjon) |
| Konvertere og rydde data | Stille feil: kjører uten feilmelding, men resultatet er feil |
| Forklare ukjent kode og feilmeldinger | Overdesign: tre lag og rammeverk der én HTML-fil holdt |

Eksempel: MapLibre GL JS fra versjon 6 finnes bare som ES-modul. Agenter trent på eldre eksempler skriver ofte `<script src="maplibre-gl.js">`, og kartet vises aldri.

Forskere har laget tester for dette: **GeoBenchX** tester LLM-er på flertrinns GIS-oppgaver, inkludert oppgaver som ikke kan løses, for å se om modellen finner opp et svar (typiske feil: misforståtte geometriske forhold, utdatert kunnskap, ineffektiv databehandling). **GeoHaluBench** måler geografiske hallusinasjoner hos 20 modeller, og **GISAgentBench** bruker oppgaver fra praktisk GIS-arbeid.

> **Demo/eksempel:** Skjermbildet under (Ollama Cloud, tatt som øyeblikksbilde av én modell og kan avvike med nye versjoner) viser at modellen gemma4:31b-cloud får spørsmålet «Hvilke kommuner grenser til Kristiansand?». Modellen resonnerer om at Søgne ble slått sammen med Kristiansand i 2020, men svarer med bare Vennesla, Iveland, Birkenes og Lindesnes, og utelater Lillesand. Svaret høres troverdig ut, men må kontrolleres mot kartdata (f.eks. en romlig kobling mot kommunegrenser fra Geonorge).

> *[Figur utelatt i tekstutgaven]* **Figur 24.** Modellen svarer selvsikkert, men listen er ufullstendig (Lillesand mangler). Stille feil må fanges med kontroll mot data. Figuren viser: Chat der en språkmodell svarer på hvilke kommuner som grenser til Kristiansand.

## 16.3 Fra prompt til MCP

Start nederst og bygg oppover når oppgaven krever det:

| Nivå | Hva | Geo-eksempel | Bruk når |
|---|---|---|---|
| Prompt engineering | Formulering: rolle, kontekst, formatkrav, eksempler | «Lag et GeoJSON-punkt for Kristiansand i [lengdegrad, breddegrad] og forklar CRS.» | Enkeltoppgaver og utforsking |
| Instruksjoner | Faste regler (systemprompt, `AGENTS.md`/`CLAUDE.md`) | «Svar på norsk. Bruk EPSG:25832/25833 for norske data. Si fra hvis du er usikker.» | Du gjentar de samme reglene |
| Skills | Mappe med `SKILL.md` (+ skript/referanser) som lastes ved behov; åpent format (agentskills.io) | Fargeskala-skillen fra demoen «Fargeskalaer» (se kapittel 17) | Fagkunnskap og arbeidsmetoder modellen mangler |
| MCP | Model Context Protocol: åpen protokoll som kobler agenten til eksterne verktøy og data | Allemannsdata.com sin MCP-server for geografi og natur | Live data eller handlinger i andre systemer |

> *[Figur utelatt i tekstutgaven]* **Figur 25.** **Fire nivåer** for å gi en agent mer. Start nederst og bygg oppover bare når oppgaven krever det.

### Eksempel på en skill

```
---
name: norsk-geodata
description: Bruk når oppgaven gjelder norske geodata, koordinatsystemer,
  Geonorge-tjenester eller tematiske kart.
---
# Regler
- GeoJSON bruker alltid [lengdegrad, breddegrad].
- Beregn avstand og areal i et projisert system (EPSG:25832/25833)
  eller geodetisk. Aldri i grader.
- Hent lagnavn og parametere fra GetCapabilities. Gjett aldri URL-er.
- Hvis et datasett ikke finnes: si det, ikke finn på et svar.
- Tematiske kart: normaliser verdiene, og velg sekvensiell, divergerende eller kvalitativ fargeskala etter datatypen.
```

Agenten ser først bare navn og beskrivelse og laster resten ved behov. Formatet ble opprinnelig utviklet av Anthropic og støttes av flere agentverktøy.

## 16.4 Slik styrer du en agent

1. **Gi kontekst** i en instruksjonsfil (`AGENTS.md`/`CLAUDE.md`): versjoner, hva som ikke skal gjøres, hvordan resultatet testes. Eksempel fra MapLibre: «Kun ES-modul; pin eksakt versjon i CDN-URL; moduler lastes ikke fra file://; test at kartet laster (`map.on("load")`) før levering.»
2. **Gi verktøy og kunnskap**: skills og MCP-servere.
3. **Krev verifisering**: be agenten teste selv (kjøre koden, åpne kartet), og gjør egen kontroll: se på kartet, sjekk antall objekter, areal og koordinatsystem.

## 16.5 Superhelt eller praktikant?

Agenten er en rask, men glemsom praktikant: det den skal huske, må stå i instruksjonsfilen. Den jobber raskt og er sjelden sliten, men tar ikke ansvar for resultatet. Du må kunne nok til å se når svaret er feil, og ha oversikt over datakvalitet og lisenser. Kunnskapen fra de foregående kapitlene (operasjoner, koordinatsystem, lagring, arkitektur, kvalitet) er det som gjør deg i stand til å gi gode oppdrag og kontrollere svarene. Bruk av KI bør dokumenteres, se kapittel 18.6.

> **Oppgaver:** test en liten og en stor modell på spørsmål der agenten kan gjette, og sammenlign (se vedlegg A, kapittel 16).

> **Kilder:** [Agent Skills (agentskills.io)](https://agentskills.io/), [Anthropic: Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview), [Anthropic: Prompt engineering](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview), [Model Context Protocol](https://modelcontextprotocol.io/), [Esri: MCP for ArcGIS Location Services](https://developers.arcgis.com/ai/mcp-arcgis-location-services/), [Developers Digest: MCP vs. Agent Skills](https://www.developersdigest.tech/blog/mcp-vs-agent-skills), [GeoBenchX](https://arxiv.org/abs/2503.18129), [GeoHaluBench](https://arxiv.org/html/2507.19586v1), [GISAgentBench](https://arxiv.org/pdf/2608.01645), [Claude Code: Best practices](https://code.claude.com/docs/en/best-practices). Demo: [Fargeskalaer](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) inneholder `Skill.md`.


---

# 17. Agenten i praksis: oppsett, instruksjoner og skills

> **Kort sagt:**
> - Språkmodellen regner ikke, den skriver kode som regner. Oppsettet er derfor kjernen: en prosjektmappe, git, uv og en kort instruksjonsfil.
> - Instruksjonsfilen gjelder alltid. En skill er med bare med beskrivelsen til den trengs. MCP gir verktøy og live data, og plugins pakker det hele sammen.
> - Les skills før du installerer dem: de er instruksjoner (og iblant skript) som agenten følger med dine tillatelser.
> - Lag egne skills fra eget fagfelt, og test dem med og uten på samme oppgave. Spørsmålet er om svarene ble *bedre*, ikke bare annerledes.

Kapittel 16 viste hva en agent er og hvor den svikter. Dette kapittelet viser hvordan du setter opp et arbeidsmiljø du kan bruke videre, og hvordan du gir agenten regler og kunnskap.

## 17.1 Oppsett: agent, uv og instruksjonsfil

Språkmodellen regner ikke, den skriver kode som regner. Derfor er kodekjøring kjernen i oppsettet. Claude Code (terminal, VS Code eller desktop) er hovedeksempelet; GitHub Copilot (gratis for studenter via GitHub Education), Codex CLI og Gemini CLI fungerer etter de samme prinsippene. KI-teknikkene i dette kompendiet er språkmodeller og agenter, pluss klassisk maskinlæring på vektordata (klynger og tetthet, se kapittel 12). Bildeanalyse og raster (GeoAI, for eksempel [samgeo](https://samgeo.gishub.org/)) dekkes ikke.

- **Prosjektmappen er arbeidsrommet.** Agenten ser filene og kjører kommandoer der. Bruk én mappe per analyse.
- **Tillatelser** styrer hva agenten får lese, skrive, kjøre og hente fra nett. Godkjenn aldri en kommando du ikke forstår.
- **Git er angreknappen.** Lagre (commit) før og etter agentarbeid, og se på diffen.
- **Hva sendes hvor?** Data og kode går til leverandøren. Tenk på personopplysninger, graderte data og virksomhetens retningslinjer. Lokale modeller er et alternativ, men gir som regel lavere kvalitet, og hastigheten avhenger av maskinvaren.

**uv** installerer Python og pakker med én kommando, låser versjonene og gjør at analysen kan kjøres på nytt på en annen maskin. Pakkene og versjonene ligger i `pyproject.toml` og `uv.lock`. Regelen til agenten er enkel: «Kjør Python med `uv run`, aldri `pip install`.»

```
# Lag et nytt prosjekt
uv init naerhet
# Legg til pakker
uv add geopandas pyogrio matplotlib
# Kjør et skript i prosjektets miljø
uv run analyse.py
```

Instruksjonsfilen (`CLAUDE.md` eller `AGENTS.md`) leses av agenten hver gang den starter. Hold den kort og konkret. En mal for et geoprosjekt:

```
# Prosjekt: nærhetsanalyse
## Data
- Alle data ligger i `data/`. Ikke last ned andre data uten å spørre.
- Koordinatsystem: EPSG:25833 (UTM 33N, meter).
## Regler
- Kjør Python med `uv run`. Aldri `pip install`. Nye pakker: `uv add`.
- Avstand og areal beregnes i meter (projisert CRS), aldri i grader.
- Skriv analysen som skript i `analyse/`, ikke bare som svar i chatten.
- Lag en plan og vent på godkjenning før du skriver kode.
- Si fra hvis noe er usikkert. Les kolonnenavn fra dataene, ikke gjett.
```

Test den ved å starte agenten og spørre «Hva vet du om dette prosjektet?». Svarer den ut fra instruksjonsfilen?

## 17.2 Instruksjoner, skills, MCP og plugins: hva gjelder når?

| Mekanisme | Når den er med |
|---|---|
| `AGENTS.md` / `CLAUDE.md` | Gjelder *alltid* |
| Skills | Bare beskrivelsen (`description`) er alltid med. Resten leses ved behov |
| MCP-servere | Verktøydefinisjonene er med når serveren er koblet til. Selve kallene skjer ved behov. Fordel: serveren kan hostes eksternt |
| Plugins | Innpakning av skills, instruksjoner, kommandoer og MCP-servere |

## 17.3 Skills andre har laget, og egne skills

En skill er en vanlig mappe med instruksjoner som agenten laster når den passer, og den deles på GitHub. Det finnes tusenvis, og noen samlinger har over 100 000 stjerner. Mange av de mest brukte handler ikke om kode, men om arbeidsmåte: å bli utspurt, planlegge, verifisere og lære. Du kan installere en skill som plugin (`/plugin install ...` i Claude Code), med `npx skills@latest add <repo>` (krever Node) eller ved å kopiere mappen til `.claude/skills/`.

**Les før du installerer.** En skill er instruksjoner (og iblant skript) som agenten følger med dine tillatelser. Behandle den som kode fra en fremmed.

| Skill | Samling | Hva den gjør |
|---|---|---|
| grill-me / grilling | [mattpocock/skills](https://github.com/mattpocock/skills) (~310k ★) | Intervjuer deg om planen, ett spørsmål om gangen. Tvinger frem valg du ikke har tatt (avstandsmål, terskel, aggregeringsenhet) |
| grill-with-docs | [mattpocock/skills](https://github.com/mattpocock/skills) | Som grill-me, men skriver ordliste og beslutningslogg underveis |
| teach | [mattpocock/skills](https://github.com/mattpocock/skills) | Lærer deg et konsept i arbeidsmappen din |
| research | [mattpocock/skills](https://github.com/mattpocock/skills) | Undersøker et spørsmål mot primærkilder og lagrer funnene som Markdown |
| interview-me | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (~113k ★) | Finner ut hva du egentlig vil. Nyttig for uklare bestillinger |
| doubt-driven-development | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Lar en ny kontekst gå kritisk gjennom hver viktig beslutning |
| source-driven-development | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Forankrer kode i offisiell dokumentasjon, mot utdaterte API-er |
| brainstorming, writing-plans | [obra/superpowers](https://github.com/obra/superpowers) (~311k ★) | Utforsker idé og krav, og lager en trinnvis plan før koding |
| systematic-debugging | [obra/superpowers](https://github.com/obra/superpowers) | Finner årsaken før den foreslår en løsning |
| verification-before-completion | [obra/superpowers](https://github.com/obra/superpowers) | Krever bevis (kjørt kode, output) før agenten sier at noe er ferdig |
| discernment-nudge | [anthropics/skills](https://github.com/anthropics/skills) (~187k ★) | Legger til 2–3 spørsmål etter et svar som hjelper deg å sjekke fakta og antakelser |
| skill-creator | [anthropics/skills](https://github.com/anthropics/skills) | Hjelper deg å lage, teste og forbedre egne skills |
| pdf, docx, xlsx | [anthropics/skills](https://github.com/anthropics/skills) | Leser og lager dokumenter og regneark |
| find-skills | [vercel-labs/skills](https://github.com/vercel-labs/skills) | Finner og installerer skills for en oppgave |

Antall stjerner er avrundet, per november 2026. Kataloger å bla i: [skills.sh](https://skills.sh), [Claude-plugins](https://claude.com/plugins) og [agentskills.io](https://agentskills.io). Legg merke til at mange av de populære skillene er laget for å bremse agenten og spørre deg.

**Lage en egen skill.** Instruksjonsfilen gjelder ett prosjekt, mens en skill kan brukes på tvers av prosjekter og deles med kolleger. En skill er en mappe med `SKILL.md`, eventuelt med `scripts/` og `references/`. Beskrivelsen styrer når agenten laster den. Start i jobben din: skriv ned tre situasjoner der en agent uten bakgrunnskunnskap ville bommet (interne begreper, datasett, standarder, koordinatsystem, vurderinger en kollega gjør automatisk). Test alltid med og uten skillen på samme oppgave, og bruk skill-creator som hjelp. Hvis du vil ha et utgangspunkt, kan en skill for norske geodata inneholde regler som «bruk ett felles projisert koordinatsystem, for eksempel EPSG:25833», hvor kommunegrenser hentes fra, og at avstand regnes i meter. Det er et eksempel, ikke fasit: en skill fra din egen virksomhet er mer nyttig enn en generell. Spørsmålet er om svarene ble *bedre*, ikke bare annerledes.

## 17.4 Eksempel: tre økter i terminalen

Tre korte samtaler med Claude Code mot de syntetiske datasettene i [eksempeldata](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) viser hvordan en agent jobber, og hva du bør se etter. Hele samtalene ligger som HTML i [claude-code-eksempler](https://github.com/alexanno/IS930-forelesningsdev/tree/main/claude-code-eksempler).

| Økt | Oppdrag | Hva agenten gjorde | Hva du bør merke deg |
|---|---|---|---|
| ogr2ogr | «Konverter alle lag i brannstasjon-filen til GeoJSON i EPSG:4326.» | Fant filen, listet lagene med `ogrinfo`, kjørte `ogr2ogr` i en løkke over lagene og kontrollerte resultatet (antall objekter og CRS). | Agenten verifiserte selv. GeoJSON kan bare ha ett lag per fil, så løkken lager én fil per lag. |
| DuckDB | Fire romlige spørringer: bygg innen 100 m fra brannstasjon, brannstasjoner i eiendom, eiendommer per kommune, bygg per kommune og eiendom. | Fant at DuckDB ikke var installert, og kjørte spørringene med `uv run --with duckdb` uten å endre systemet. Sjekket kolonnene og at alle lag var i EPSG:25833 før den målte i meter. | Den forklarte valgene selv: `ST_Intersects` mot `ST_Within` for punkt på en grense, `ST_PointOnSurface` for å unngå dobbelttelling, og at eiendommer uten bygg faller ut av en vanlig join. |
| QGIS | «Lag en QGIS-prosjektfil som viser datasettene pent, og et lag som viser tetthet av restauranter innenfor eiendommer.» | Lagde et skript som bygger prosjektfilen, og hentet restauranter fra Overture Maps (via STAC-katalogen, med utsnitt) som GeoParquet. | Resultatet er en fil du åpner og vurderer visuelt. Agenten kan lage prosjektet uten å kjøre QGIS, så du må selv åpne det og kontrollere lag og stil. |

Spørsmål å ta med seg: Hva trenger agenten for å fungere effektivt (filer i mappen, riktig programvare eller `uv`, en regel om å verifisere)? Hva er begrensningene ved å kjøre alt på kommandolinjen, og hva ser du ikke uten å åpne resultatet i et GIS? Hvor ville *du* ha kontrollert agentens svar?

> **Oppgaver:** se vedlegg A, kapittel 17 (oppsett og første analyse, prøv skills andre har laget, lag en egen skill).

> **Kilder:** [Claude Code: dokumentasjon om oppsett, CLAUDE.md og skills](https://code.claude.com/docs/en/overview), [uv: dokumentasjon om prosjekter og skript](https://docs.astral.sh/uv/), [agentskills.io](https://agentskills.io) ([spesifikasjon](https://agentskills.io/specification), [verktøy som støtter skills](https://agentskills.io/clients)), [AGENTS.md](https://agents.md/), skill-samlingene [mattpocock/skills](https://github.com/mattpocock/skills), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), [obra/superpowers](https://github.com/obra/superpowers), [anthropics/skills](https://github.com/anthropics/skills) og [vercel-labs/skills](https://github.com/vercel-labs/skills). Demo: [Fargeskalaer](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) inneholder `Skill.md` og en [zip-pakke](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/fargeskalaer-tematiske-kart.zip).


---

# 18. Kritisk vurdering og ansvar

> **Kort sagt:**
> - En agent leverer en ferdig analyse med kart på minutter. Det gjør det vanskeligere, ikke lettere, å oppdage når den er feil.
> - Feilene endrer seg med hver ny modell. Det som varer, er fagkunnskapen og vanen med å stille spørsmål, ikke en sjekkliste.
> - Tre vaner: gjør deg opp en mening først, spør hvordan det kunne vært feil, og se det fra en annens ståsted.
> - Agenten tar ikke ansvar. Du må kunne si hva KI gjorde, og hva du selv vurderte.

## 18.1 Dømmekraft i stedet for oppskrift

Feilene endrer seg med hver ny modell og hvert nytt verktøy. En sjekkliste fanger gårsdagens feil. Det som varer, er fagkunnskapen (koordinatsystem, operasjoner, data) og vanen med å stille spørsmål. Det farligste resultatet er det som ser profesjonelt ut og bekrefter det du trodde fra før.

## 18.2 Tre vaner

1. **Gjør deg opp en mening før du ser svaret.** Hvor mange bygg tror du ligger mer enn 5 km fra en brannstasjon? Et grovt anslag gjør at du reagerer når svaret er 10 ganger for stort.
2. **Spør hvordan det kunne vært feil.** Tenk deg at analysen viste seg å være feil om et halvt år. Hva var mest sannsynlig årsak: dataene, metoden, koden eller spørsmålet?
3. **Se det fra en annens ståsted.** Hva ville brannsjefen, en innbygger i distriktet eller en kollega som ikke liker konklusjonen, spurt om?

## 18.3 Hvor skjevheter kommer fra

| Kilde | Eksempel |
|---|---|
| Data | Ujevn dekning, og hvem som er registrert |
| Modell | Kjenner Oslo bedre enn Bykle, og bekrefter gjerne det du antyder (se «samme spørsmål, ulike steder» i vedlegg A) |
| Metode | Aggregeringsenhet, terskler og luftlinje |
| Oss selv | Vi stoler for mye på maskinen |

Se [Haklay (2010)](https://doi.org/10.1068/b35097) om kvaliteten på frivillig innsamlet geografisk informasjon, [Manvi mfl. (2024)](https://arxiv.org/abs/2402.02680) om geografiske skjevheter i språkmodeller og [Parasuraman og Manzey (2010)](https://doi.org/10.1177/0018720810376055) om overdreven tillit til automatisering.

## 18.4 La verktøyene trene deg, ikke erstatte deg

Skills som grill-me, interview-me og discernment-nudge er laget for å få deg til å tenke, ikke for å tenke for deg. Be agenten forklare *hvorfor*, ikke bare hva. Hvis du ikke kan forklare analysen til en kollega, er du ikke ferdig. Risikoen ved å slutte å øve er at ferdighetene som trengs for å vurdere svaret, er de samme som agenten tar over.

## 18.5 Når passer KI, og når passer det ikke?

| Passer | Passer dårlig |
|---|---|
| Du kan vurdere svaret selv | Du ikke kan vurdere svaret |
| Arbeidet er repetitivt | Feil rammer enkeltpersoner |
| Utkast og utforsking | Dataene ikke kan deles med leverandøren |

## 18.6 Ansvar og åpenhet

Agenten tar ikke ansvar. Hvem signerer analysen? I en rapport bør det stå hvilke verktøy som er brukt, hva KI gjorde, hva du vurderte selv, og hvordan du gjorde det. Rammer å kjenne til: [EUs KI-forordning](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) (risikonivåer), personvern for lokasjonsdata ([Datatilsynet](https://www.datatilsynet.no/personvern-pa-ulike-omrader/kunstig-intelligens-og-personvern/)), [Digdirs veiledning for ansvarlig bruk av KI](https://www.digdir.no/kunstig-intelligens/ansvarlig-bruk-av-ki/4633) og virksomhetens egne retningslinjer.

Dette kompendiet følger samme prinsipp. Det er skrevet av KI og menneske i fellesskap: Claude (Anthropic, brukt gjennom Claude Code) har skrevet utkast til tekst og struktur, eksempler og kode, og har revidert og kvalitetssikret innholdet. Alexander S. Nossum har bestemt innhold, struktur og kilder, gitt tilbakemeldinger underveis og er faglig ansvarlig. De syntetiske datasettene i [eksempeldata](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) er generert med kode. Datasettene i oppgavene er hentet fra åpne kilder (Geonorge, SSB, Overture Maps og kommunegrenser fra et åpent GitHub-prosjekt) og er ikke laget eller endret av KI. Skriptet i oppgave A.18.1 er laget med vilje for øvelsen. Faglig ansvar ligger hos Alexander, men KI-generert tekst og kode kan inneholde feil som ser riktige ut. Ser du noe som ikke stemmer, si fra.

> **Oppgaver:** «finn feilen», «samme spørsmål, ulike steder» og beskrivelse av KI-bruk i en rapport står i vedlegg A, kapittel 18.

> **Kilder:** [Digdir: veiledning for ansvarlig bruk av KI](https://www.digdir.no/kunstig-intelligens/ansvarlig-bruk-av-ki/4633); [Datatilsynet: kunstig intelligens og personvern](https://www.datatilsynet.no/personvern-pa-ulike-omrader/kunstig-intelligens-og-personvern/); Haklay, M. (2010): *How good is volunteered geographical information? A comparative study of OpenStreetMap and Ordnance Survey datasets*, Environment and Planning B 37(4); Manvi, R. mfl. (2024): *Large Language Models are Geographically Biased*; Parasuraman, R. og Manzey, D. (2010): *Complacency and bias in human use of automation: An attentional integration*, Human Factors 52(3).


---

# 19. Fra problemstilling til prosjektskisse

> **Kort sagt:**
> - Et godt prosjekt starter i et problem og en bruker, ikke i et verktøy. Skriv først hva som skal bli bedre, for hvem, og hvordan du vil se at det ble det.
> - En skisse har seks deler: problem, data, løsningsskisse, kompleksitet, risiko og alternativer. Hver del bruker kapitlene i dette kompendiet.
> - Skill det som er enkelt (kjente verktøy og standardmetoder) fra det som er vanskelig (datakvalitet, tilgang, drift, personvern, vurdering av KI-resultater).
> - Bygg en liten prototype av den risikable delen, med åpne eller syntetiske data. Den viser hva du faktisk vet.

Dette kapittelet samler kompendiet i en metode du kan bruke når du skal initiere, bestille eller følge opp et geografisk IT- eller KI-prosjekt. Du skal ikke gjennomføre prosjektet, bare vise hvordan det kan planlegges og hvor det er vanskelig.

## 19.1 Problem, brukere og behov

Beskriv problemstillingen slik at en som kan geografisk IT, men ikke kjenner virksomheten din, forstår den: Hvem er brukerne? Hva gjør de i dag? Hva er behovet, og hva er vanskelig? Forklar fagbegreper, aktører og data fra virksomheten, og bruk gjerne et konkret eksempel. Plasser problemet: er det *nærhet, tetthet eller dekning* (kapittel 12), *ruting* (kapittel 11), *visualisering* (kapittel 3), *dataforvaltning* (kapittel 6–8) eller en kombinasjon?

## 19.2 Data og datakilder

Gå gjennom spørsmålene i kapittel 6.1 for hvert datasett: eier, lisens, ferskhet, nøyaktighet, dekning, koordinatsystem og format. Oppgi konkrete kilder (kapittel 5) og drøft hva som må *produseres* fordi det ikke finnes. Vurder om dataene kan deles med en KI-leverandør (kapittel 18.5).

## 19.3 Løsningsskisse

Lag en overordnet figur som viser hvordan teknologiene henger sammen: konseptskisse, arkitekturdiagram eller flytskisse. Velg mønster etter kapittel 15.2 (frontend-only, API + database, 3-lags med kartserver, caching), og forklar valget i ett steg om gangen. Skisser hvor KI kommer inn: som verktøy som skriver kode og analyser (kapittel 16), eller som en del av selve løsningen. Figurene er det sentrale i skissen, så kommenter hva som er viktig å tenke på i hvert steg.

## 19.4 Kompleksitet: hva er enkelt, hva er vanskelig?

| Ofte enkelt | Ofte vanskelig |
|---|---|
| Vise data på kart med et bakgrunnskart (kap. 3, 5, 9) | Få tilgang til og vedlikeholde riktige, ferske data (kap. 5, 6) |
| Standardoperasjoner: buffer, kobling, aggregering (kap. 10) | Velge og forsvare metode og parametere: terskel, avstandsmål, aggregeringsenhet (kap. 12.4) |
| Konvertere og lagre i åpne formater (kap. 7, 14) | Datakvalitet, ugyldige geometrier, koordinatsystem som stemmer (kap. 2, 6) |
| La en agent skrive første utkast til kode og spørringer (kap. 16–17) | Vurdere om resultatet er riktig, og hvem som står ansvarlig (kap. 18) |
| Prototype som én HTML-fil (kap. 15) | Drift, tilgangsstyring, personvern og skalering (kap. 8, 15) |

Begrunn vurderingene dine med teorien: *hvorfor* er det enkelt eller vanskelig akkurat her?

## 19.5 Risiko, begrensninger og omfang

| Risiko | Spørsmål | Se |
|---|---|---|
| Datakvalitet | Er dataene gode nok til formålet, og for hvem? | Kap. 6 |
| Personvern og sikkerhet | Kan posisjoner knyttes til personer? Hva avslører visualiseringen? | Kap. 1, 18 |
| KI-feil | Stille feil, hallusinering, utdatert kunnskap. Hvordan kontrolleres svaret? | Kap. 16, 18 |
| Avhengighet av andre | Hva skjer hvis en tjeneste går ned eller endrer vilkår? | Kap. 5, 15 |
| Kostnad og kompetanse | Hva koster drift og lisenser, og hvem kan vedlikeholde løsningen? | Kap. 13 |

Vurder hver risiko etter sannsynlighet, omfang og konsekvens. Si også hvilke begrensninger løsningen har og hvor stort prosjektet er (omfang: noen dager, uker eller måneder, og hvilke kompetanser som trengs).

## 19.6 Alternative løsninger

Beskriv minst ett alternativ og vurder fordeler og ulemper: ulike teknologivalg (åpen kildekode eller kommersiell plattform, kapittel 13.5), *bygge selv eller kjøpe*, *trinnvis eller samlet innføring*, og luftlinje mot vegnett i analysen. Den enkleste løsningen som oppfyller kravene vinner (kapittel 15.3).

## 19.7 Prototype og proof of concept

- Velg den delen som er mest risikabel eller mest lærerik, ikke nødvendigvis den enkleste.
- Bruk en KI-agent til å lage den, og beskriv hva prototypen viser, hva som er forenklet, og hva du måtte korrigere underveis.
- Bruk åpne eller syntetiske data. Ikke legg konfidensielle data eller personopplysninger i prototypen eller i KI-verktøy.
- Velg et format som viser prototypen best: notebook (for eksempel Colab), HTML-artifact, kart, video eller skjermbilder. Test at lenker virker for andre enn deg.

## 19.8 Fra skisse til kravspesifikasjon

Når skissen er på plass, kan den gjøres om til krav. En kort kravspesifikasjon har typisk disse delene:

| Del | Innhold |
|---|---|
| Mål og brukere | Hva skal bli bedre, for hvem, og hvordan måles det? |
| Funksjonelle krav | Hva skal løsningen gjøre? Spørsmål den skal kunne svare på, kartlag, analyser, eksport. |
| Data | Kilder, format, koordinatsystem, oppdateringsfrekvens, lisens og kvalitetskrav. |
| Kvalitet og validering | Hvordan avgjør vi at resultatet er riktig nok? Testdata, fasit, stikkprøver. |
| Arkitektur og drift | Mønster, hosting, tilgangsstyring, sikkerhetskopi, hvem drifter. |
| Personvern og KI | Hva sendes hvor? Hvilke KI-verktøy brukes, og hvordan dokumenteres bruken? |
| Avgrensning | Hva er *ikke* med? Trinn, omfang og beslutningspunkter. |

> **Oppgaver:** skriv en prosjektskisse for en problemstilling fra din egen virksomhet, se vedlegg A, kapittel 19.

> **Kilder:** Kapittelet bygger på de øvrige kapitlene i kompendiet. Se særlig 6, 12, 15 og 18.


---

# Oppgaver

*Vedlegg A*

Her er øvingsoppgaver til kapitlene, uten fasit. Poenget er at du selv skal finne ut hva som må sjekkes. Korte oppgaver kan løses på egenhånd. De lengre (A.12, A.17 og A.18) er skrevet for en KI-agent som Claude Code, men virker med andre agenter (GitHub Copilot, Codex CLI, Gemini CLI). De har samme oppbygning: *mål*, *steg*, *vurder* og *refleksjon*, og vurder-delen er åpne spørsmål.

Terminal er valgfritt. Kommandoene har en kommentar på hver linje (linjer som starter med `#`) som forklarer hva de gjør. Du kan kjøre dem selv, gjøre det samme i nettleser og filutforsker, eller be agenten gjøre det for deg: «Lag prosjektmappen, last ned dataene og legg dem i `data/`.» De lengre oppgavene forutsetter at `uv`, `git` og en agent er installert (se kapittel 17.1). Oppgave A.17.1 er et godt sted å starte, siden de andre bruker de samme dataene.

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

Gjør A.17.1 først for å sette opp prosjektmappen. De tre oppgavene under bruker dataene i Data til de lengre oppgavene.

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
2. Last ned bygningspunkt og brannstasjoner (se Data) og legg dem i `data/`.
3. Lag `CLAUDE.md` (eller `AGENTS.md`) med malen i kapittel 17.1, og tilpass den til filnavnene dine.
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


---

# Eksperimenter og eksempler

*Vedlegg B*

Dette er demoene og eksperimentene kompendiet viser til. De ligger i to åpne repoer. [is930-demoer](https://github.com/alexanno/is930-demoer) inneholder små, frittstående nettsider som kjører rett i nettleseren ([publisert her](https://alexanno.github.io/is930-demoer/)). [IS930-forelesningsdev](https://github.com/alexanno/IS930-forelesningsdev/) inneholder eksempeldata, notebooks og samtaler med en KI-agent.

## B.1 Demoer (is930-demoer)

| Demo | Viser | Kapittel |
|---|---|---|
| [Tabell eller kart?](https://alexanno.github.io/is930-demoer/Tabell%20eller%20kart/index.html) | Samme 59 punkter som WKT-tabell og som kart (smiley) | 1 |
| [AIS-animasjon](https://alexanno.github.io/is930-demoer/AIS-eksempel/ais_animasjon.html) | AIS-signaler time for time, og hull i sporet | 1 |
| [Projeksjonsinstrumentet](https://alexanno.github.io/Projeksjonsinstrumentet/) og [EPSG-guessr](https://alexanno.github.io/Projeksjonsinstrumentet/epsg-guessr.html) | Katalog over projeksjoner, Tissots indikatriks, gjettespill | 2 |
| [Tematisk kartografi](https://alexanno.github.io/is930-demoer/Tematisk%20kartografi/index.html) | Fem metoder (choropleth, proporsjonale sirkler, dot density, kartogram, heatmap) med ekte data | 3 |
| [Fargeskalaer for tematiske kart](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) | Fargeskalaer, klassetall, fargesynssimulering, eksport, og en nedlastbar `Skill.md` | 3, 17 |
| [Økosystemet: gamle kartet](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-gammelt-kart.html) og [soner og kort](https://alexanno.github.io/is930-demoer/geografiske-okosystem-i-norge/okosystem-soner-og-kort.html) | Aktørene i norsk geodataforvaltning | 4 |
| [Ulike bakgrunnskart](https://alexanno.github.io/is930-demoer/Ulike%20bakgrunnskart/index.html) | Ni bakgrunnskart side om side med synkronisert zoom | 3, 5 |
| [Frontend-only kartapp](https://alexanno.github.io/is930-demoer/Frontend-only%20kartapp/index.html) | Én HTML-fil mot Kartverket, Geonorge og OSM, uten backend | 15 |

## B.2 Eksperimenter og eksempeldata (IS930-forelesningsdev)

| Mappe | Innhold | Kapittel |
|---|---|---|
| [`eksempeldata/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) | Syntetiske GeoPackage-filer i EPSG:25833 rundt Kristiansand: bygg, vassdrag, kommuner, grunnkrets, brannstasjon, eiendom, faresone | 6, 10, 14 |
| [`claude-code-eksempler/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/claude-code-eksempler) | Tre samtaler med Claude Code (ogr2ogr, DuckDB, QGIS-prosjekt) som HTML | 17 |
| [`resultater/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/resultater) | Skriptene og SQL-spørringene fra samtalene, og et ferdig QGIS-prosjekt | 10, 17 |
| [`klyngeanalyse/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/klyngeanalyse) | Notebook: kNN, rutetelling, KDE, DBSCAN og k-means på serveringssteder, med PostGIS-ekvivalenter | 12 |
| [`osmnx-demo/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/osmnx-demo) | Notebook: gatenett, vekter, A-til-B, flerstopp, isokroner, betweenness og gateorientering | 11 |
| [`SunRun/`](https://github.com/alexanno/IS930-forelesningsdev/tree/main/SunRun) | Notebook: løpeturer med sol som kriterium (solposisjon, bygningsskygge, kostnadsfunksjon) | 11 |

Notebookene har hver sin `pyproject.toml` og `uv.lock`. Kjør dem med `uv` (kapittel 14.5), eller åpne `.ipynb`-filen i VS Code eller Jupyter. Første kjøring henter data fra OpenStreetMap og kan ta flere minutter; svarene lagres lokalt (cache). Data fra OpenStreetMap er © OpenStreetMap-bidragsytere (ODbL), og bakgrunnskart fra Kartverket er CC BY 4.0.


---

# Om kurset og endringslogg

*Vedlegg C*

Kompendiet er utviklet i tilknytning til **IS-930 Introduksjon til geografisk IT og kunstig intelligens**, et videreutdanningsemne (2,5 studiepoeng) ved Universitetet i Agder, høst 2026. Emnet er heldigitalt (Zoom og Canvas) og har tre samlinger. Emneansvarlig er Alexander S. Nossum. Du trenger ikke følge kurset for å bruke kompendiet.

## C.1 Læringsmål

Etter emnet skal du kunne:

- **Kunnskap:** kjenne sentrale begreper, standarder og prinsipper innen geografisk IT; nasjonale og internasjonale datakilder for vektordata (Geonorge, Norge digitalt, SSB, OpenStreetMap, Overture Maps); vanlige formater, projeksjoner og lagringsstrukturer; relevante verktøy, biblioteker og API-tjenester; og hvordan KI-agenter og -teknikker kan brukes på geografiske problemstillinger.
- **Ferdigheter:** identifisere relevante datasett og teknologier for en problemstilling; bruke KI-verktøy effektivt med presise instruksjoner basert på faglig forståelse; vurdere kvalitet og rimelighet i svar og analyser fra KI-verktøy; utarbeide en skisse og kravspesifikasjon for et geografisk IT-prosjekt; og kommunisere med fagpersoner, leverandører og dataeiere.
- **Generell kompetanse:** ha tilstrekkelig oversikt til å initiere, bestille og følge opp et geografisk IT- eller KI-prosjekt, og forstå mulighetsrommet og begrensningene ved KI-verktøy på geografiske data.

## C.2 Samlinger og kapitler

| Samling (2026) | Tema | Kapitler |
|---|---|---|
| Introduksjonswebinar 6. oktober | Orientering | Forord |
| Samling 1, 22. oktober | Introduksjon til geografisk IT: datakilder, norsk økosystem, formater, API-standarder, visualisering, første møte med KI-agenter | 1–5, 7, 9, 16 |
| Samling 2, 3. november | Teknologi og databehandling: arkitektur, verktøy, biblioteker, datakvalitet, geografiske operasjoner, spatial SQL | 6, 8, 10, 11, 13–15 |
| Samling 3, 17. november | Analyse og KI: nærhet, tetthet og dekning, klyngeanalyse, ruteberegning, oppsett og skills, kritisk vurdering | 11, 12, 16–19 |

Programvare i emnet: Zoom, QGIS (på Mac også GDAL via Homebrew), Google-konto (Colab) og Claude Pro anbefalt. Valgfritt: VS Code, Claude Code, Node.js, uv, Cloudflare-konto. Vurdering er mappeinnlevering (refleksjonsoppgave og prosjektoppgave/-skisse), bestått/ikke bestått. KI-verktøy er tillatt og anbefalt, men bruken skal dokumenteres. Prosjektskissen i kapittel 19 er generalisert fra prosjektoppgaven.

## C.3 Endringslogg

| Versjon | Dato | Endringer |
|---|---|---|
| 1.0 | november 2026 | Fullstendig revisjon som frittstående kompendium. Delinndeling. Kapittel 11 utvidet (nettverksanalyse, SunRun). Kapittel 12 utvidet med klyngeanalyse. Kapittel 16 delt i 16 (agenter) og 17 (oppsett og skills). Nytt kapittel 19 (prosjektskisse). Nye vedlegg A (oppgaver), B (eksperimenter) og C. Kilder med lenker i alle kapitler, absolutte demolenker, rettede kapittelhenvisninger og utvidet ordliste. |
| 0.6 | 17. november 2026 | Modul 3: nærhet, tetthet og dekning (kap. 12), kritisk vurdering (kap. 17), oppsett og skills (kap. 16). |
| 0.5 | 2. november 2026 | Modul 1 og 2 (kap. 1–16): første samlede utgave. |


---

# Ordliste

- **A*:** Algoritme for korteste vei som bruker et anslag på gjenstående avstand for å søke raskere enn Dijkstra.
- **Aggregering:** Telle/summere objekter per område eller slå områder sammen (dissolve).
- **AIS:** Automatic Identification System; sendere skip bruker til å melde posisjon, fart og kurs.
- **API:** Grensesnitt som lar programmer hente data eller kalle tjenester hos hverandre, ofte over HTTP.
- **Attributt:** Egenskap knyttet til et geografisk objekt, lagret i tabell.
- **Bakgrunnskart:** Ferdig stilt kart (raster eller vektortiler) som legges under egne data.
- **Buffer:** Sone av gitt avstand rundt et objekt.
- **Choropleth:** Tematisk kart der flater farges etter klasser.
- **Cloud native:** Formater laget for å leses direkte fra objektlagring med range requests.
- **COG:** Cloud Optimized GeoTIFF; raster som kan leses i utdrag via HTTP.
- **CRS:** Coordinate Reference System; koordinatsystem (datum + evt. projeksjon).
- **CSW:** Catalogue Service for the Web; OGC-tjeneste for metadatasøk.
- **DBSCAN:** Klyngealgoritme som grupperer punkter etter tetthet, finner klynger i vilkårlig form og markerer enkeltpunkter som støy. Krever `eps` og minste antall punkter.
- **De-facto-standard:** Utbredt praksis uten formell standardisering (XYZ-tiles, MVT, ArcGIS REST).
- **Dekningsanalyse:** Beregner hvor stor andel av befolkning eller areal som nås av en tjeneste, ofte med isokroner og befolkning på rutenett.
- **Dijkstra:** Algoritme for korteste vei i en graf med ikke-negative kostnader. Brukes til ruter, isokroner og tilgjengelighet.
- **Dissolve:** Slå sammen flater som deler en attributtverdi.
- **Dot density:** Kart der hver prikk representerer et fast antall enheter.
- **DuckDB:** Innebygd analysedatabase med spatial-utvidelse.
- **Edge betweenness:** Hvor mange korteste veier mellom tilfeldige punktpar som går gjennom en kant. Måler hvor kritisk en strekning er.
- **EPSG:** Registeret over koordinatsystemkoder (f.eks. 4326, 25833).
- **EUREF89:** Norsk realisering av det europeiske referansesystemet ETRS89; grunnlag for UTM 32/33.
- **FKB:** Felles kartdatabase; detaljerte Geovekst-data (FKB-A til D).
- **FlatGeobuf:** Binært vektorformat med spatial indeks.
- **GDAL / OGR:** Bibliotek og verktøy for lesing og skriving av raster- og vektorformater.
- **GeoJSON:** JSON-basert vektorformat (RFC 7946), [lengdegrad, breddegrad].
- **Geokoding:** Å gjøre en adresse eller et stedsnavn om til koordinater.
- **Geonorge:** Norges geodataportal og kartkatalog.
- **GeoPackage:** OGC-standard fildatabase på SQLite (.gpkg).
- **GeoParquet:** Kolonnebasert format for vektordata, bygget på Parquet.
- **Geovekst:** Samarbeid om å etablere og forvalte geodata (FKB).
- **Graf:** Noder og kanter med kostnad; grunnlag for ruteberegning.
- **H3:** Heksagonalt rutenett i flere oppløsninger, brukt til å aggregere punkter.
- **Hallusinering:** At en språkmodell finner opp fakta, datasett, URL-er eller lag som ikke finnes.
- **Harness:** Agentverktøyet rundt en språkmodell (for eksempel Claude Code) som gir den verktøy, tillatelser og en løkke. Ulike harnesser kan gi ulike resultater med samme modell.
- **Heatmap:** Glatt tetthetsflate beregnet fra punkter (kernel density).
- **Instruksjonsfil:** Fil (`AGENTS.md` eller `CLAUDE.md`) som agenten leser ved hver oppstart. Gjelder alltid.
- **ISO 19115 / 19157:** Standarder for henholdsvis metadata og datakvalitet.
- **Isokron:** Område man rekker innen en gitt reisetid.
- **K-means:** Klyngealgoritme som deler alle punkter i et gitt antall (k) grupper. Har ingen støy og gir gjerne runde, jevnt store klynger.
- **Kartogram:** Kart der geografi forvrenges eller forlates slik at størrelsen viser verdien (Dorling).
- **KDE:** Kernel density estimation; glatter punkter til en kontinuerlig tetthetsflate. Bandwidth styrer glattingen.
- **Klasse / klassifisering:** Inndeling av verdier i grupper (like intervaller, kvantiler, Jenks).
- **Klyngeanalyse:** Metoder som grupperer objekter etter likhet eller nærhet (f.eks. DBSCAN og k-means).
- **kNN:** *k nearest neighbours*: de k nærmeste naboene til et punkt. Brukes til nærhetsanalyse.
- **Kostnadsfunksjon:** Regelen som gir hver kant i en graf en kostnad (lengde, tid, komfort, sol). Bestemmer hva «best rute» betyr.
- **Lokaliseringsanalyse:** Analyse av hvor neste enhet bør ligge for å øke dekningen mest.
- **MCP:** Model Context Protocol; åpen protokoll som kobler KI-agenter til verktøy og data.
- **Metadata:** Data om data: innhold, opphav, kvalitet, lisens, CRS.
- **MVT:** Mapbox Vector Tiles; mest brukte vektortileformat.
- **NLOD:** Norsk lisens for offentlige data.
- **NN2000:** Gjeldende norsk høydesystem.
- **Normalisere:** Dele på areal eller innbyggertall slik at områder kan sammenlignes.
- **NVDB:** Nasjonal vegdatabank.
- **Objektlagring:** Lagring av filer som objekter i skyen (S3, Azure Blob, Google Cloud Storage), lest via HTTP.
- **OGC:** Open Geospatial Consortium; standardiseringsorgan for geografisk informasjon.
- **OGC API:** Moderne REST/JSON-baserte etterfølgere til WMS/WFS m.fl.
- **Orientation entropy:** Mål for hvor ordnet retningene i et gatenett er. Lav verdi gir rutenett, høy verdi uregelmessig by.
- **Overlay:** Kombinere to lag (intersection, union, difference …).
- **Overture Maps:** Åpne globale kartdata i ett skjema, seks temaer.
- **Plugin:** Innpakning av skills, instruksjoner, kommandoer og MCP-servere.
- **PMTiles:** Hele flispyramiden i én fil, til statisk hosting.
- **PostGIS:** Geografisk utvidelse til PostgreSQL.
- **Projeksjon:** Matematisk metode for å avbilde jordoverflaten på et plan.
- **Range request:** HTTP-forespørsel om bare en del av en fil. Gjør at cloud native-formater kan leses i utdrag.
- **Raster:** Rutenett av celler med verdier.
- **Romlig indeks:** Datastruktur (R-tre, GiST) som gir rask romlig søking.
- **Romlig kobling:** Spatial join; koble attributter basert på geografisk relasjon.
- **Shapefile:** Eldre ESRI-vektorformat bestående av flere filer.
- **Simple Features:** OGC-standarden for geometrityper (punkt, linje, polygon og samlinger) som ST_-funksjonene bygger på.
- **Skill:** Mappe med SKILL.md som gir en agent fagkunnskap og arbeidsflyt ved behov.
- **SOSI:** Norsk utvekslingsformat for geografiske data fra Kartverket.
- **Spatial SQL:** SQL med romlige funksjoner (`ST_Buffer`, `ST_Intersects` …), for eksempel i PostGIS og DuckDB.
- **Språkmodell (LLM):** Modell trent på store tekstmengder som genererer tekst og kode. Grunnlaget for KI-agenter.
- **STAC:** SpatioTemporal Asset Catalog; katalogisering av satellittdata.
- **Stille feil:** Resultat som kjører uten feilmelding og ser riktig ut, men er feil.
- **Tile (flis):** Ferdig utsnitt av et kart i en flispyramide, som bilde (raster) eller vektordata (MVT). Adresseres med z/x/y.
- **Tissots indikatriks:** Sirkler på kartet som viser en projeksjons forvrengning.
- **TSP:** Handelsreisendes problem: beste rekkefølge for å besøke flere steder og komme tilbake.
- **UTM:** Universal Transverse Mercator: inndeling i soner med meterbasert koordinatsystem. I Norge brukes sone 32, 33 og 35 (EUREF89).
- **uv:** Verktøy som installerer Python og pakker, låser versjonene og gjør analysen reproduserbar.
- **Vektor:** Punkter, linjer og flater med attributter.
- **WFS / WMS / WMTS / WCS:** Klassiske OGC-tjenester for henholdsvis vektorobjekter, kartbilder, fliser og raster.
- **WGS 84:** Globalt geografisk koordinatsystem (EPSG:4326) brukt av GPS. Lengde/bredde i grader.
- **WKT:** Well-Known Text: tekstformat for geometrier, for eksempel `POINT(10 59)`.


---

# Litteratur og kilder

Hvert kapittel avsluttes med en kildeliste med lenker. Her er de viktigste verkene samlet.

## Lærebok

- Rød, J. K. (2023): *GIS – Verktøy for å forstå verden*, 2. utgave, Fagbokforlaget. [Fagbokforlaget](https://fagbokforlaget.no/produkt/9788245045222-gis). Særlig kapittel 1, 2, 3, 4, 7, 16 og 17.

## Artikler og bøker

- Battersby, S. E., Finn, M. P., Usery, E. L. og Yamamoto, K. H. (2014): *Implications of Web Mercator and Its Use in Online Mapping*, Cartographica 49(2).
- Boeing, G. (2019): *Urban spatial order: Street network orientation, configuration, and entropy*, Applied Network Science 4(67).
- Brewer, C. og Harrower, M.: [ColorBrewer 2.0](https://colorbrewer2.org), Pennsylvania State University.
- Haklay, M. (2010): [*How good is volunteered geographical information? A comparative study of OpenStreetMap and Ordnance Survey datasets*](https://doi.org/10.1068/b35097), Environment and Planning B 37(4).
- Janowicz, K., Gao, S., McKenzie, G., Hu, Y. og Bhaduri, B. (2020): [*GeoAI: spatially explicit artificial intelligence techniques for geographic knowledge discovery and beyond*](https://doi.org/10.1080/13658816.2020.1730848), International Journal of Geographical Information Science 34(4).
- Manvi, R., Khanna, S., Burke, M., Lobell, D. og Ermon, S. (2024): [*Large Language Models are Geographically Biased*](https://arxiv.org/abs/2402.02680).
- Parasuraman, R. og Manzey, D. (2010): [*Complacency and bias in human use of automation: An attentional integration*](https://doi.org/10.1177/0018720810376055), Human Factors 52(3).
- Rey, S., Arribas-Bel, D. og Wolf, L.: [*Geographic Data Science with Python*](https://geographicdata.science/book/).

## Standarder og spesifikasjoner

- [OGC GeoPackage Encoding Standard](https://docs.ogc.org/is/12-128r19/12-128r19.html); [RFC 7946 (GeoJSON)](https://datatracker.ietf.org/doc/html/rfc7946); [OGC API](https://ogcapi.ogc.org/) og [OGC Standards](https://www.ogc.org/standards/); [GeoParquet](https://geoparquet.org/); [STAC](https://stacspec.org/).
- [Kartverket: standarder](https://www.kartverket.no/geodataarbeid/standarder) (SOSI, ISO 19115 og 19157); [NLOD 2.0](https://data.norge.no/nlod/no/2.0).
- [Agent Skills-spesifikasjonen](https://agentskills.io/specification); [Model Context Protocol](https://modelcontextprotocol.io/); [AGENTS.md](https://agents.md/).

## Tilleggskilder fra nett (brukt i gule felt)

- [Geonorge: kodeliste for koordinatsystem](https://register.geonorge.no/kodelister/byggesoknad/koordinatsystem)
- [epsg.io: EPSG:25833](https://epsg.io/25833.json); [spatialreference.org: EPSG:5973](https://spatialreference.org/ref/epsg/5973/)
- [Esri ArcGIS Pro: Mercator](https://doc.esri.com/en/arcgis-pro/3.7/help/mapping/properties/mercator.html) (viser til Battersby et al. 2014)
- [Atlas GIS Basics: Mercator, UTM, Lambert and Friends](https://atlas.co/courses/gis-basics/common-projections-mercator-utm-lambert/)
- [Atlas GIS Basics: Classification Methods](https://atlas.co/courses/gis-basics/classification-methods/)
