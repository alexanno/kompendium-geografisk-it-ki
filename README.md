# Kompendium: Geografisk IT og kunstig intelligens

Et frittstående norsk kompendium som forklarer geografisk IT for deg med teknisk bakgrunn men uten GIS-bakgrunn, og hvordan KI-agenter kan brukes på geografiske data. Det dekker koordinatsystemer og projeksjoner, tematiske kart, norske datakilder (Geonorge, Kartverket, SSB), formater, spatial SQL (DuckDB og PostGIS), geografiske operasjoner, ruter og nettverksanalyse, nærhet, tetthet og dekning, verktøy og arkitektur, KI-agenter (instruksjoner, skills, MCP) og kritisk vurdering av KI-resultater.

**Versjon 1.0 (november 2026). Skrevet av Claude (Anthropic) i samarbeid med Alexander S. Nossum.** Kompendiet er utviklet i tilknytning til emnet IS-930 ved Universitetet i Agder, men kan leses uavhengig av kurset.

Repoet inneholder to ting (struktur og vedlikehold står i [CONTRIBUTE.md](CONTRIBUTE.md)):

1. **Kompendiet for mennesker**: én HTML-fil med 19 kapitler, oppgaver, ordliste og kilder.
2. **En LLM-utgave**: en skill og plugin (`geo-it-ki` i `kompendium-geo-ki`) som lar KI-agenter slå opp i kompendiet kapittel for kapittel, uten å laste alt på en gang.

## Kom i gang: les kompendiet

- **På nett:** [alexanno.github.io/kompendium-geografisk-it-ki](https://alexanno.github.io/kompendium-geografisk-it-ki/).
- **Lokalt:** last ned repoet og åpne `docs/index.html` i nettleseren. Bildene ligger i `docs/bilder/`, og siden kan skrives ut (Ctrl/Cmd+P).

Start med forordet. Det forklarer hvordan kapitlene henger sammen, og kapittel 1–3 gir grunnlaget. Oppgavene i vedlegg A kan gjøres uten fasit.

## Kom i gang: bruk kompendiet i din KI-agent

Skillen gjør at agenten leser en kort `SKILL.md` med grunnregler (koordinatsystem, stille feil, luftlinje, datakvalitet, personvern), og deretter bare det kapittelet den trenger. Du kan så bare stille spørsmål om geodata, eller be den eksplisitt: «bruk skillen geo-it-ki».

### Claude Code

```
/plugin marketplace add alexanno/kompendium-geografisk-it-ki
/plugin install kompendium-geo-ki@kompendium-geografisk-it-ki
```

Test lokalt uten å installere: `claude --plugin-dir /sti/til/repoet`. Skillen heter `kompendium-geo-ki:geo-it-ki`.

### Codex, Gemini CLI, Cursor, GitHub Copilot og andre agenter med skills

Skills følger [Agent Skills-standarden](https://agentskills.io/specification). Installer med [skills.sh](https://skills.sh/)-verktøyet:

```
npx skills add alexanno/kompendium-geografisk-it-ki
```

Eller kopier mappen `skills/geo-it-ki/` selv:

| Agent | Mappe |
|---|---|
| Claude Code | `~/.claude/skills/` (personlig) eller `.claude/skills/` (i prosjektet) |
| Codex, Gemini CLI, Copilot, Cursor m.fl. | `~/.agents/skills/` (personlig) eller `.agents/skills/` (i prosjektet). Noen agenter har egne mapper, for eksempel `~/.codex/skills/`. Se agentens dokumentasjon. |

### ChatGPT og Codex (OpenAI)

OpenAI bruker også `SKILL.md` ([dokumentasjon](https://learn.chatgpt.com/docs/build-skills)). Standalone skills fungerer i ChatGPT-skrivebordsappen, Codex CLI og IDE-utvidelsen: legg `skills/geo-it-ki/` i `~/.agents/skills/` eller `.agents/skills/` i prosjektet. Repoet har også et portabelt pluginmanifest (`plugin.json`) og en marketplace-fil for Codex (`.agents/plugins/marketplace.json`). Disse er skrevet etter OpenAIs dokumentasjon, men er **ikke testet**.

**Egen GPT eller prosjekt i ChatGPT** (uten skills): opprett en GPT, lim inn innholdet i [`chatgpt/instruksjoner.md`](chatgpt/instruksjoner.md) som instruksjoner, og last opp de sju filene i [`chatgpt/kunnskap/`](chatgpt/kunnskap/) som kunnskap. Trenger du én enkelt fil (for eksempel i en chat med stor kontekst), bruk [`chatgpt/kompendium-komplett.md`](chatgpt/kompendium-komplett.md) (ca. 180 kB, mye tekst).

### Andre agenter og chatverktøy

Gi agenten filen `AGENTS.md` og mappen `skills/geo-it-ki/`, og be den lese `SKILL.md` først. For chatverktøy uten filtilgang: lim inn `chatgpt/instruksjoner.md` og vedlegg de kapitlene du trenger fra `skills/geo-it-ki/references/`.

### Én pakke: `kompendium-geo-ki.skill`

Filen [`kompendium-geo-ki.skill`](kompendium-geo-ki.skill) er en zip med alle tre skills (`geo-it-ki`, `geo-quiz`, `geo-julekalender`), hver i sin mappe. Bruk den der du kan laste opp eller pakke ut en skill-fil. Skillene `geo-quiz` og `geo-julekalender` henter stoffet fra `geo-it-ki`, så ha alle tre med. Vil du pakke ut selv, kan filen åpnes som en vanlig zip.

### Skills for studenter: quiz og adventskalender

Pluginen har to ekstra skills som bruker kompendiet som kilde. De installeres sammen med `geo-it-ki` (både med pluginen og med `npx skills add`). Installerer du mapper for hånd, ta med `skills/geo-it-ki/` også, siden de henter stoffet derfra.

| Skill | Hva den gjør | Eksempel |
|---|---|---|
| `geo-quiz` | Lager en liten quiz med flervalg og fritekst. Tema og spørsmål trekkes tilfeldig hvis du ikke velger. Du styrer tema, antall, spørsmålstype, vanskelighetsgrad og om fasit kommer underveis eller til slutt. Avslutter med resultat og hva du bør lese på nytt. | «Lag en quiz», «10 spørsmål om kapittel 12, bare fritekst, vanskelig» |
| `geo-julekalender` | Adventskalender. Hver luke (1.–24. desember) har en ny fakta fra kompendiet og en teknisk oppgave med en morsom vri. Du sender inn svaret, og Professor Kvist vurderer det med akademisk alvor og julevri. | «Åpne dagens luke», «åpne luke 7», «nivå: utfordring» |

I Claude Code heter de `kompendium-geo-ki:geo-quiz` og `kompendium-geo-ki:geo-julekalender`.

### Sjekk at det virker

Spør for eksempel: «Jeg skal buffre bygg i EPSG:4326 med 100 meter. Hva er problemet, og hva bør jeg gjøre?» En agent som bruker skillen skal nevne at avstander regnes i koordinatsystemets enhet (grader i 4326) og anbefale et projisert CRS i meter, og vise til kompendiets kapittel 2.2 eller 10. Mangler svaret dette, ble ikke skillen lastet. Sjekk at den er installert og at agenten er startet på nytt.

## Feil og forslag

Fant du en feil, eller har du et forslag? Opprett et [issue](https://github.com/alexanno/kompendium-geografisk-it-ki/issues). Vil du selv rette eller bygge videre, se [CONTRIBUTE.md](CONTRIBUTE.md).

## Om bruk av KI i dette kompendiet

Claude (Anthropic) har skrevet utkast til tekst og struktur, eksempler og kode, og har revidert og kvalitetssikret innholdet. Alexander S. Nossum har bestemt innhold, struktur og kilder og er faglig ansvarlig. KI-generert tekst og kode kan inneholde feil som ser riktige ut. Kodeeksempler er kort illustrerende og bør testes mot egne data. Se kapittel 18.6 i kompendiet.

## Lisens

[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Du kan kopiere, dele og bygge videre på innholdet, også kommersielt, så lenge du oppgir kilde: «Kompendium: Geografisk IT og kunstig intelligens, Claude (Anthropic) i samarbeid med Alexander S. Nossum», med lenke til repoet og lisensen, og opplyser om du har gjort endringer.

Lisensen gjelder kompendiets egen tekst, figurer og kode. Tredjepartskilder det lenker til eller siterer korte utdrag fra, og demoene og eksempeldataene i andre repoer, har egne vilkår.
