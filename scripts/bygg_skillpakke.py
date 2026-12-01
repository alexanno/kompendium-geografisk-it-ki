#!/usr/bin/env python3
"""Pakker alle skills i skills/ til én zip-fil med endelsen .skill.

Bare standardbibliotek. Kjør fra repoets rot, etter scripts/html_til_markdown.py:
    python3 scripts/bygg_skillpakke.py
Resultat: kompendium-geo-ki.skill (mappene geo-it-ki/, geo-quiz/ og geo-julekalender/ på toppnivå).
Pakken er deterministisk (fast tidsstempel og rekkefølge), så den bare endres når innholdet endres.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
UT = ROOT / "kompendium-geo-ki.skill"
TID = (2026, 1, 1, 0, 0, 0)

filer = sorted(p for p in SKILLS.rglob("*") if p.is_file())
with zipfile.ZipFile(UT, "w", zipfile.ZIP_DEFLATED) as z:
    for p in filer:
        info = zipfile.ZipInfo(p.relative_to(SKILLS).as_posix(), TID)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, p.read_bytes())
print(f"{len(filer)} filer pakket i {UT.name} ({UT.stat().st_size // 1024} kB)")
