# Kompendium: Geografisk IT og kunstig intelligens

Repoet har et norsk kompendium (`docs/index.html`, v1.0) og en LLM-utgave av det (skill `geo-it-ki` i plugin `kompendium-geo-ki`). Kompendiet er skrevet av Claude (Anthropic) i samarbeid med Alexander S. Nossum.

## Hvis oppgaven gjelder geodata, kart eller romlig analyse

- Les `skills/geo-it-ki/SKILL.md`. Den har grunnreglene (CRS, stille feil, luftlinje, datakvalitet, personvern) og en tabell over hvilken fil i `skills/geo-it-ki/references/` som dekker hvilket emne.
- Les deretter **bare** den referansefilen eller seksjonen oppgaven trenger. Ikke last hele `references/`.
- Gjelder spesielt: koordinatsystemer, norske geodata, formater, spatial SQL (DuckDB/PostGIS), geopandas/GDAL, ruteberegning, nærhet/tetthet/dekning, kartarkitektur og kritisk vurdering av KI-resultater på geografiske data.

## Hvis du jobber i dette repoet

- `docs/index.html` er kilden og redigeres for hånd (én fil, norsk bokmål, `docs/bilder/` ved siden av). Det er også GitHub Pages-siden.
- Alt i `skills/geo-it-ki/references/` og `chatgpt/kunnskap/` samt `chatgpt/kompendium-komplett.md` er **generert**. Ikke rediger det. Etter endring i HTML-en: `python3 scripts/html_til_markdown.py`, og commit resultatet. En GitHub Action feiler hvis de genererte filene ikke er oppdatert.
- Håndskrevne filer: `README.md`, `CONTRIBUTE.md`, `AGENTS.md`, `skills/geo-it-ki/SKILL.md`, `chatgpt/instruksjoner.md`, manifestene (`.claude-plugin/`, `plugin.json`, `.agents/plugins/`). Hold tabellen i `SKILL.md` i takt med filnavnene i `references/`.
- Ikke legg til fakta uten kilde. Kilder med lenker i hvert kapittel. Sjekk lenker og versjoner før du endrer.
- Valider pluginen med `claude plugin validate .`.
- Se `CONTRIBUTE.md` for arbeidsgang, struktur og publisering. `README.md` er bare for brukere.
