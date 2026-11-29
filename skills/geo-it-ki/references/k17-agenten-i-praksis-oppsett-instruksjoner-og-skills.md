<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 17. Agenten i praksis: oppsett, instruksjoner og skills

> **Kort sagt:**
> - Språkmodellen regner ikke, den skriver kode som regner. Oppsettet er derfor kjernen: en prosjektmappe, git, uv og en kort instruksjonsfil.
> - Instruksjonsfilen gjelder alltid. En skill er med bare med beskrivelsen til den trengs. MCP gir verktøy og live data, og plugins pakker det hele sammen.
> - Les skills før du installerer dem: de er instruksjoner (og iblant skript) som agenten følger med dine tillatelser.
> - Lag egne skills fra eget fagfelt, og test dem med og uten på samme oppgave. Spørsmålet er om svarene ble *bedre*, ikke bare annerledes.

Kapittel 16 viste hva en agent er og hvor den svikter. Dette kapittelet viser hvordan du setter opp et arbeidsmiljø du kan bruke videre, og hvordan du gir agenten regler og kunnskap.

## 17.1 Oppsett: agent, uv og instruksjonsfil

Språkmodellen regner ikke, den skriver kode som regner. Derfor er kodekjøring kjernen i oppsettet. Claude Code (terminal, VS Code eller desktop) er hovedeksempelet; GitHub Copilot (gratis for studenter via GitHub Education), Codex CLI og Gemini CLI fungerer etter de samme prinsippene. KI-teknikkene i dette kompendiet er språkmodeller og agenter, pluss klassisk maskinlæring på vektordata (klynger og tetthet, se [kapittel 12](k12-naerhet-tetthet-og-dekning.md)). Bildeanalyse og raster (GeoAI, for eksempel [samgeo](https://samgeo.gishub.org/)) dekkes ikke.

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

> **Oppgaver:** se [vedlegg A, kapittel 17](vedlegg-a-oppgaver.md) (oppsett og første analyse, prøv skills andre har laget, lag en egen skill).

> **Kilder:** [Claude Code: dokumentasjon om oppsett, CLAUDE.md og skills](https://code.claude.com/docs/en/overview), [uv: dokumentasjon om prosjekter og skript](https://docs.astral.sh/uv/), [agentskills.io](https://agentskills.io) ([spesifikasjon](https://agentskills.io/specification), [verktøy som støtter skills](https://agentskills.io/clients)), [AGENTS.md](https://agents.md/), skill-samlingene [mattpocock/skills](https://github.com/mattpocock/skills), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), [obra/superpowers](https://github.com/obra/superpowers), [anthropics/skills](https://github.com/anthropics/skills) og [vercel-labs/skills](https://github.com/vercel-labs/skills). Demo: [Fargeskalaer](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) inneholder `Skill.md` og en [zip-pakke](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/fargeskalaer-tematiske-kart.zip).
