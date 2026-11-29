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
