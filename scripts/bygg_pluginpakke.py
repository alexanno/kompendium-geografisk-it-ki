#!/usr/bin/env python3
"""Pakker hele pluginen (Claude Code / Claude.ai) som kompendium-geo-ki.zip.

Bare standardbibliotek. Kjør fra repoets rot, etter scripts/html_til_markdown.py:
    python3 scripts/bygg_pluginpakke.py
Zip-filen har .claude-plugin/plugin.json i roten og kan lastes opp under Plugins i Claude.
Den inneholder bare det pluginen trenger (manifest, skills, lisens, AGENTS.md, README), ikke kompendiets
HTML-side, ChatGPT-filer, skript eller marketplace-filer. Pakken er deterministisk (fast tidsstempel og rekkefølge).
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UT = ROOT / "kompendium-geo-ki.zip"
TID = (2026, 1, 1, 0, 0, 0)
MED = [".claude-plugin/plugin.json", "skills", "plugin.json", "LICENSE", "README.md", "AGENTS.md", "CLAUDE.md"]

filer = []
for m in MED:
    p = ROOT / m
    filer += sorted(f for f in p.rglob("*") if f.is_file()) if p.is_dir() else [p]
filer.sort(key=lambda f: f.relative_to(ROOT).as_posix())
with zipfile.ZipFile(UT, "w", zipfile.ZIP_DEFLATED) as z:
    for p in filer:
        info = zipfile.ZipInfo(p.relative_to(ROOT).as_posix(), TID)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, p.read_bytes())
print(f"{len(filer)} filer pakket i {UT.name} ({UT.stat().st_size // 1024} kB)")
