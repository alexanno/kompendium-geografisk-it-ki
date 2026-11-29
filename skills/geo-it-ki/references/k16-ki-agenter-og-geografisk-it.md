<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 16. KI-agenter og geografisk IT

*Del V · KI-agenter og ansvar*

> **Kort sagt:**
> - En KI-agent er en språkmodell som resonnerer, bruker verktøy og jobber i en løkke: planlegge, handle, observere, justere.
> - Agenter kan lite på egen hånd: feil CRS, lange feilkjeder og hallusinering er typiske fallgruver.
> - Fire nivåer for å gi agenten mer: prompt engineering → instruksjoner → skills → MCP. Praktisk oppsett står i [kapittel 17](k17-agenten-i-praksis-oppsett-instruksjoner-og-skills.md).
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
| Skills | Mappe med `SKILL.md` (+ skript/referanser) som lastes ved behov; åpent format (agentskills.io) | Fargeskala-skillen fra demoen «Fargeskalaer» (se [kapittel 17](k17-agenten-i-praksis-oppsett-instruksjoner-og-skills.md)) | Fagkunnskap og arbeidsmetoder modellen mangler |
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

Agenten er en rask, men glemsom praktikant: det den skal huske, må stå i instruksjonsfilen. Den jobber raskt og er sjelden sliten, men tar ikke ansvar for resultatet. Du må kunne nok til å se når svaret er feil, og ha oversikt over datakvalitet og lisenser. Kunnskapen fra de foregående kapitlene (operasjoner, koordinatsystem, lagring, arkitektur, kvalitet) er det som gjør deg i stand til å gi gode oppdrag og kontrollere svarene. Bruk av KI bør dokumenteres, se [kapittel 18.6](k18-kritisk-vurdering-og-ansvar.md).

> **Oppgaver:** test en liten og en stor modell på spørsmål der agenten kan gjette, og sammenlign (se [vedlegg A, kapittel 16](vedlegg-a-oppgaver.md)).

> **Kilder:** [Agent Skills (agentskills.io)](https://agentskills.io/), [Anthropic: Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview), [Anthropic: Prompt engineering](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview), [Model Context Protocol](https://modelcontextprotocol.io/), [Esri: MCP for ArcGIS Location Services](https://developers.arcgis.com/ai/mcp-arcgis-location-services/), [Developers Digest: MCP vs. Agent Skills](https://www.developersdigest.tech/blog/mcp-vs-agent-skills), [GeoBenchX](https://arxiv.org/abs/2503.18129), [GeoHaluBench](https://arxiv.org/html/2507.19586v1), [GISAgentBench](https://arxiv.org/pdf/2608.01645), [Claude Code: Best practices](https://code.claude.com/docs/en/best-practices). Demo: [Fargeskalaer](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html) inneholder `Skill.md`.
