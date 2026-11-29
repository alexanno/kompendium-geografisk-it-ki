# Kompendium: Geografisk IT og kunstig intelligens

Et frittstående norsk kompendium som forklarer geografisk IT for deg med teknisk bakgrunn men uten GIS-bakgrunn, og hvordan KI-agenter kan brukes på geografiske data. Det dekker koordinatsystemer og projeksjoner, tematiske kart, norske datakilder (Geonorge, Kartverket, SSB), formater, spatial SQL (DuckDB og PostGIS), geografiske operasjoner, ruter og nettverksanalyse, nærhet, tetthet og dekning, verktøy og arkitektur, KI-agenter (instruksjoner, skills, MCP) og kritisk vurdering av KI-resultater.

**Versjon 1.0 (november 2026). Skrevet av Claude (Anthropic) i samarbeid med Alexander S. Nossum.** Kompendiet er utviklet i tilknytning til emnet IS-930 ved Universitetet i Agder, men kan leses uavhengig av kurset.

Repoet inneholder to ting:

1. **Kompendiet for mennesker**: én HTML-fil med 19 kapitler, oppgaver, ordliste og kilder.
2. **En LLM-utgave**: en skill og plugin (`geo-it-ki` i `kompendium-geo-ki`) som lar KI-agenter slå opp i kompendiet kapittel for kapittel, uten å laste alt på en gang.

## Kom i gang: les kompendiet

- **På nett:** [alexanno.github.io/kompendium-geografisk-it-ki](https://alexanno.github.io/kompendium-geografisk-it-ki/) (krever at GitHub Pages er slått på for `docs/`, se [Publisering](#publisering)).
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

### Sjekk at det virker

Spør for eksempel: «Jeg skal buffre bygg i EPSG:4326 med 100 meter. Hva er problemet, og hva bør jeg gjøre?» En agent som bruker skillen skal nevne at avstander regnes i koordinatsystemets enhet (grader i 4326) og anbefale et projisert CRS i meter, og vise til kompendiets kapittel 2.2 eller 10. Mangler svaret dette, ble ikke skillen lastet. Sjekk at den er installert og at agenten er startet på nytt.

## Hva ligger hvor

```
.
├── docs/                         # kompendiet (index.html + bilder/), også GitHub Pages
├── skills/geo-it-ki/             # skillen
│   ├── SKILL.md                  #   grunnregler og tabell over filer (håndskrevet)
│   └── references/               #   ett kapittel per fil (generert)
├── chatgpt/                      # instruksjoner, kunnskapsfiler og samlet tekstutgave
├── .claude-plugin/               # Claude Code: plugin.json og marketplace.json
├── plugin.json                   # portabelt pluginmanifest (OpenAI/Agent Plugins)
├── .agents/plugins/              # marketplace for Codex/ChatGPT
├── scripts/html_til_markdown.py  # genererer references/ og chatgpt/ fra docs/index.html
├── AGENTS.md  CLAUDE.md          # for agenter som leser eller jobber i repoet
└── .github/workflows/sjekk.yml   # sjekker at genererte filer er oppdatert
```

## Bidra og vedlikehold

- Kompendiet (`docs/index.html`) er en enkelt HTML-fil som redigeres for hånd. Følg stilen og kapittelmalen som allerede finnes: `h2` med `id="kN"`, «Kort sagt»-boks, nummererte `h3`, og en kildeliste med lenker til slutt.
- Etter endringer: kjør `python3 scripts/html_til_markdown.py` (bare Python 3, ingen pakker), og commit også de genererte filene. GitHub Action `sjekk.yml` feiler ellers. Rediger aldri `skills/geo-it-ki/references/` eller `chatgpt/kunnskap/` for hånd.
- Hold tabellen i `skills/geo-it-ki/SKILL.md` i takt med filnavnene.
- Valider pluginen: `claude plugin validate .`
- Meld feil og forslag som issues. Fakta skal ha kilde. Priser, versjoner og stjernetall endrer seg, så sjekk dem før du retter.

## Publisering

1. Opprett repoet `kompendium-geografisk-it-ki` på GitHub (eller endre navn og lenker: søk etter `alexanno/kompendium-geografisk-it-ki` i README, `docs/index.html` og manifestene).
2. Slå på GitHub Pages: *Settings → Pages → Deploy from a branch → `main` og mappen `/docs`*.
3. For [skills.sh](https://skills.sh/): installasjon med `npx skills add alexanno/kompendium-geografisk-it-ki` fungerer direkte fra et offentlig repo. Oppføring i katalogen avhenger av skills.sh sine egne regler.

## Om bruk av KI i dette kompendiet

Claude (Anthropic) har skrevet utkast til tekst og struktur, eksempler og kode, og har revidert og kvalitetssikret innholdet. Alexander S. Nossum har bestemt innhold, struktur og kilder og er faglig ansvarlig. KI-generert tekst og kode kan inneholde feil som ser riktige ut. Kodeeksempler er kort illustrerende og bør testes mot egne data. Se kapittel 18.6 i kompendiet.

## Lisens

Ikke valgt ennå. Legg til en `LICENSE`-fil før repoet gjøres offentlig. Kompendiet lenker til og siterer korte utdrag fra tredjepartskilder, og demoene og eksempeldata i andre repoer har egne vilkår.
