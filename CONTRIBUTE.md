# Bidra og vedlikeholde

Denne filen er for deg som vil rette, utvide eller publisere kompendiet. Er du bare bruker, se [README.md](README.md).

## Hva ligger hvor

```
.
├── docs/                         # kompendiet (index.html + bilder/), også GitHub Pages
├── skills/geo-it-ki/             # skillen
│   ├── SKILL.md                  #   grunnregler og tabell over filer (håndskrevet)
│   └── references/               #   ett kapittel per fil (generert)
├── skills/geo-quiz/              # quiz for studenter (håndskrevet, leser references/ i geo-it-ki)
├── skills/geo-julekalender/      # adventskalender for studenter (håndskrevet, leser references/ i geo-it-ki)
├── chatgpt/                      # instruksjoner, kunnskapsfiler og samlet tekstutgave
├── .claude-plugin/               # Claude Code: plugin.json og marketplace.json
├── kompendium-geo-ki.zip         # hele pluginen som zip (generert av scripts/bygg_pluginpakke.py)
├── plugin.json                   # portabelt pluginmanifest (OpenAI/Agent Plugins)
├── .agents/plugins/              # marketplace for Codex/ChatGPT
├── scripts/html_til_markdown.py  # genererer references/ og chatgpt/ fra docs/index.html
├── AGENTS.md  CLAUDE.md          # for agenter som leser eller jobber i repoet
└── .github/workflows/sjekk.yml   # sjekker at genererte filer er oppdatert
```

## Arbeidsgang

- Kompendiet (`docs/index.html`) er en enkelt HTML-fil som redigeres for hånd. Følg stilen og kapittelmalen som allerede finnes: `h2` med `id="kN"`, «Kort sagt»-boks, nummererte `h3`, og en kildeliste med lenker til slutt.
- Etter endringer: kjør `python3 scripts/html_til_markdown.py` (bare Python 3, ingen pakker), og commit også de genererte filene. GitHub Action `sjekk.yml` feiler ellers. Rediger aldri `skills/geo-it-ki/references/` eller `chatgpt/kunnskap/` for hånd.
- Etter `html_til_markdown.py`: kjør `python3 scripts/bygg_pluginpakke.py` og commit `kompendium-geo-ki.zip`. Den samler hele pluginen (manifest og alle skills) i én zip, og GitHub Action feiler hvis den er utdatert. Rediger den aldri for hånd.
- Hold tabellen i `skills/geo-it-ki/SKILL.md` i takt med filnavnene.
- Valider pluginen: `claude plugin validate .`
- Meld feil og forslag som issues. Fakta skal ha kilde. Priser, versjoner og stjernetall endrer seg, så sjekk dem før du retter.

## Publisering

Repoet ligger på [github.com/alexanno/kompendium-geografisk-it-ki](https://github.com/alexanno/kompendium-geografisk-it-ki), og `main` er standardgrenen. Slik er det satt opp:

- **Kompendiet på nett:** GitHub Pages leser mappen `docs/` på `main` (*Settings → Pages → Deploy from a branch → `main` og `/docs`*). Siden får adressen [alexanno.github.io/kompendium-geografisk-it-ki](https://alexanno.github.io/kompendium-geografisk-it-ki/).
- **Claude Code:** marketplace og plugin hentes direkte fra repoet (se «Kom i gang» i [README](README.md)). Nye versjoner når brukerne ved neste `/plugin marketplace update`. Øk `version` i `.claude-plugin/plugin.json` og `plugin.json` når du gir ut en ny versjon.
- **skills.sh og andre agenter:** `npx skills add alexanno/kompendium-geografisk-it-ki` leser `skills/` fra det offentlige repoet. En eventuell oppføring i skills.sh sin katalog følger deres egne regler.

Når du endrer kompendiet: rediger `docs/index.html`, kjør `python3 scripts/html_til_markdown.py`, og commit alt til `main`. GitHub Action `sjekk.yml` feiler hvis de genererte filene ikke er med.

## Lisens for bidrag

Bidrag gis under samme lisens som resten av repoet, [CC BY 4.0](LICENSE).
