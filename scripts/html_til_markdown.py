#!/usr/bin/env python3
"""Lager referansefilene i skills/geo-it-ki/references/ fra kompendium/index.html.

Bare standardbibliotek. Kjør fra repoets rot:
    python3 scripts/html_til_markdown.py
Skriptet overskriver filene i references/ og chatgpt/kunnskap/. Rediger kompendiet (HTML), ikke de genererte filene.
"""
import re, sys, html
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KILDE = ROOT / "docs" / "index.html"
UT = ROOT / "skills" / "geo-it-ki" / "references"
VOID = {"meta", "link", "img", "br", "hr", "input", "path", "rect", "circle", "line", "ellipse",
        "polygon", "polyline", "stop", "use"}


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def cls(self):
        return set(self.attrs.get("class", "").split())


class Tre(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rot = Node("root", [])
        self.cur = self.rot

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


def tekst(n):
    if isinstance(n, str):
        return n
    if n.tag in ("svg", "script", "style"):
        return ""
    return "".join(tekst(k) for k in n.kids)


FILER = {}  # id -> filnavn (fylles før konvertering)


def lenke(href):
    if href.startswith("#"):
        id_ = href[1:]
        if id_ in FILER:
            return FILER[id_]
        return None
    return href


def inline(n):
    if isinstance(n, str):
        return re.sub(r"\s+", " ", n)
    t = n.tag
    if t in ("svg", "script", "style", "img"):
        return ""
    inner = "".join(inline(k) for k in n.kids)
    if t in ("strong", "b"):
        return f"**{inner.strip()}**" if inner.strip() else ""
    if t == "em":
        return f"*{inner.strip()}*" if inner.strip() else ""
    if t == "code":
        return "`" + tekst(n).replace("`", "'") + "`"
    if t == "br":
        return " "
    if t == "a":
        h = lenke(n.attrs.get("href", ""))
        if h is None or not inner.strip():
            return inner
        return f"[{inner.strip()}]({h})"
    return inner


def tabell(n):
    rader = []
    def samle(x):
        for k in x.kids:
            if isinstance(k, str):
                continue
            if k.tag == "tr":
                rader.append([re.sub(r"\s+", " ", inline(c)).strip().replace("|", "\\|")
                              for c in k.kids if not isinstance(c, str) and c.tag in ("td", "th")])
            elif k.tag in ("thead", "tbody", "table", "div"):
                samle(k)
    samle(n)
    if not rader:
        return ""
    bredde = max(len(r) for r in rader)
    rader = [r + [""] * (bredde - len(r)) for r in rader]
    ut = ["| " + " | ".join(rader[0]) + " |", "|" + "---|" * bredde]
    ut += ["| " + " | ".join(r) + " |" for r in rader[1:]]
    return "\n".join(ut) + "\n\n"


def liste(n, nivå=0):
    ut = []
    nr = 0
    for li in n.kids:
        if isinstance(li, str) or li.tag != "li":
            continue
        nr += 1
        mark = f"{nr}." if n.tag == "ol" else "-"
        deler, under = [], []
        for k in li.kids:
            if not isinstance(k, str) and k.tag in ("ul", "ol"):
                under.append(liste(k, nivå + 1))
            elif not isinstance(k, str) and k.tag == "pre":
                under.append(blokk(k, nivå + 1))
            else:
                deler.append(inline(k))
        linje = "  " * nivå + f"{mark} " + re.sub(r"\s+", " ", "".join(deler)).strip()
        ut.append(linje)
        ut += [u.rstrip("\n") for u in under]
    return "\n".join(ut) + "\n\n"


def blokk(n, nivå=0):
    kode = tekst(n).strip("\n")
    pre = "  " * nivå
    kode = "\n".join(pre + l if l else l for l in kode.split("\n"))
    return f"{pre}```\n{kode}\n{pre}```\n\n"


def figur(n):
    bildetekst = ""
    alt = []
    for k in walk(n):
        if k.tag == "figcaption":
            bildetekst = re.sub(r"\s+", " ", inline(k)).strip()
        elif k.tag == "img" and k.attrs.get("alt"):
            alt.append(k.attrs["alt"])
        elif k.tag == "svg" and k.attrs.get("aria-label"):
            alt.append(html.unescape(re.sub(r"<[^>]+>", "", k.attrs["aria-label"])))
    ren = re.sub(r"[*\s]+", " ", bildetekst)
    alt = [a for a in alt if re.sub(r"\s+", " ", a)[:40] not in ren]
    beskr = (" Figuren viser: " + "; ".join(alt) + ".") if alt else ""
    return f"> *[Figur utelatt i tekstutgaven]* {bildetekst}{beskr}\n\n"


def walk(n):
    for k in n.kids:
        if not isinstance(k, str):
            yield k
            yield from walk(k)


INLINE = {"a", "strong", "em", "code", "b", "span", "br"}


def barn(kids):
    """Slår sammen løpende inline-innhold til ett avsnitt."""
    ut, buf = [], []
    def tøm():
        s = re.sub(r"\s+", " ", "".join(buf)).strip()
        if s:
            ut.append(s + "\n\n")
        buf.clear()
    for k in kids:
        if isinstance(k, str) or k.tag in INLINE:
            buf.append(inline(k))
        else:
            tøm()
            ut.append(block(k))
    tøm()
    return "".join(ut)


def kasse(n, etikett):
    kids = [k for k in n.kids if not (not isinstance(k, str) and k.tag == "span" and "t" in k.cls())]
    br = barn(kids).strip()
    br = re.sub(r"^\*\*(Kort sagt|Kilder:?)\*\*:?\s*", "", br)
    if not br:
        return ""
    sep = "\n" if br.startswith(("- ", "1. ")) else " "
    return "\n".join("> " + l if l else ">" for l in (f"**{etikett}**" + sep + br).split("\n")) + "\n\n"


def block(n):
    if isinstance(n, str):
        s = n.strip()
        return s + "\n\n" if s else ""
    t, c = n.tag, n.cls()
    if t in ("script", "style", "nav", "svg"):
        return ""
    if t == "h1":
        return f"# {inline(n).strip()}\n\n"
    if t == "h2":
        for k in n.kids:
            if not isinstance(k, str) and k.tag == "span" and "del" in k.cls():
                n.kids.remove(k)
                break
        return f"# {inline(n).strip()}\n\n"
    if t == "h3":
        return f"## {inline(n).strip()}\n\n"
    if t == "h4":
        return f"### {inline(n).strip()}\n\n"
    if t == "p":
        s = re.sub(r"\s+", " ", inline(n)).strip()
        if not s:
            return ""
        if "oppg" in c:
            return f"> **Oppgaver:** {s.replace('**Oppgaver:**', '').strip()}\n\n"
        if "sc" in c:
            return ""
        return s + "\n\n"
    if t in ("ul", "ol"):
        return liste(n)
    if t == "pre":
        return blokk(n)
    if t == "table":
        return tabell(n)
    if t == "figure":
        return figur(n)
    if t == "dl":
        ut, term = [], None
        for k in n.kids:
            if isinstance(k, str):
                continue
            if k.tag == "dt":
                term = re.sub(r"\s+", " ", inline(k)).strip()
            elif k.tag == "dd":
                ut.append(f"- **{term}:** " + re.sub(r"\s+", " ", inline(k)).strip())
        return "\n".join(ut) + "\n\n"
    if t == "div":
        if "sammendrag" in c:
            return kasse(n, "Kort sagt:")
        if "web" in c:
            return kasse(n, "Utdypning fra nett (ikke fra grunnmaterialet):")
        if "demo" in c:
            return kasse(n, "Demo/eksempel:")
        if "kilder" in c:
            return kasse(n, "Kilder:")
        return barn(n.kids)
    if t in ("main", "header", "section", "root", "body", "html", "head", "figcaption", "span", "li", "div", "a",
             "strong", "em", "code", "b"):
        if t in ("a", "strong", "em", "code", "b", "span"):
            s = inline(n).strip()
            return s + "\n\n" if s else ""
        return "".join(block(k) for k in n.kids)
    return "".join(block(k) for k in n.kids)


def slug(s):
    s = s.lower()
    for a, b in (("æ", "ae"), ("ø", "o"), ("å", "a")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:64]


def hoved():
    kilde = KILDE.read_text(encoding="utf-8")
    p = Tre()
    p.feed(kilde)
    main = next(n for n in walk(p.rot) if n.tag == "main")
    # grupper: alt mellom h2-er
    grupper, cur = [], None
    for k in main.kids:
        if not isinstance(k, str) and k.tag == "h2":
            cur = {"h2": k, "inn": []}
            grupper.append(cur)
        elif cur is not None:
            cur["inn"].append(k)
    meta = []
    for g in grupper:
        h2 = g["h2"]
        id_ = h2.attrs.get("id", "")
        tittel = re.sub(r"\s+", " ", "".join(tekst(k) for k in h2.kids if not (not isinstance(k, str) and "del" in k.cls()))).strip()
        del_ = next((tekst(k).strip() for k in h2.kids if not isinstance(k, str) and "del" in k.cls()), "")
        m = re.match(r"(\d+)\.", tittel)
        if m:
            fn = f"k{int(m.group(1)):02d}-{slug(tittel[m.end():])}.md"
        elif id_.startswith("vedlegg-"):
            fn = f"vedlegg-{id_[-1]}-{slug(tittel)}.md"
        else:
            fn = f"{id_}.md"
        FILER[id_] = fn
        meta.append((id_, tittel, del_, fn, g))
    # ids inne i kapitlene (h3/h4 med id) peker til samme fil
    for id_, tittel, del_, fn, g in meta:
        for k in walk(Node("x", [], None) if False else _wrap(g)):
            if k.attrs.get("id"):
                FILER.setdefault(k.attrs["id"], fn)
    UT.mkdir(parents=True, exist_ok=True)
    for f in UT.glob("*.md"):
        f.unlink()
    oversikt = []
    for id_, tittel, del_, fn, g in meta:
        body = "".join(block(k) for k in g["inn"])
        body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
        sammendrag = ""
        mm = re.search(r"> \*\*Kort sagt:\*\*(.*?)\n\n", body, flags=re.S)
        if mm:
            sammendrag = re.sub(r"\n> ?", "\n", mm.group(1)).strip()
        h3 = re.findall(r"^## (.+)$", body, flags=re.M)
        topp = f"<!-- Generert fra docs/index.html. Ikke rediger her. -->\n# {tittel}\n"
        if del_:
            topp += f"\n*{del_}*\n"
        (UT / fn).write_text(topp + "\n" + body, encoding="utf-8")
        oversikt.append((id_, tittel, del_, fn, sammendrag, h3))
    return oversikt


def _wrap(g):
    n = Node("x", [], None)
    n.kids = [g["h2"]] + g["inn"]
    return n


def bygg_chatgpt(ov):
    """Samler referansefilene i få store filer (ChatGPT tillater få kunnskapsfiler per GPT)
    og i én samlet fil. Lenker mellom filer blir vanlig tekst."""
    kn = ROOT / "chatgpt" / "kunnskap"
    kn.mkdir(parents=True, exist_ok=True)
    for f in kn.glob("*.md"):
        f.unlink()
    for f in (ROOT / "chatgpt").glob("kompendium-komplett.md"):
        f.unlink()

    def les(fn):
        t = (UT / fn).read_text(encoding="utf-8")
        t = re.sub(r"^<!--.*?-->\n", "", t)
        return re.sub(r"\[([^\]]+)\]\([^)\s]+\.md\)", r"\1", t).strip() + "\n"

    grupper, navn = [], None
    for id_, tittel, del_, fn, _, _ in ov:
        if id_ == "forord":
            grupper.append(("forord-og-oversikt", [fn]))
            continue
        if id_.startswith("vedlegg-") or id_ in ("glossar", "litteratur"):
            if grupper[-1][0] != "vedlegg-ordliste-litteratur":
                grupper.append(("vedlegg-ordliste-litteratur", []))
        elif del_:
            grupper.append((slug(del_), []))
        grupper[-1][1].append(fn)
    grupper[0][1].append("00-oversikt.md")
    alle = []
    for i, (navn, filer) in enumerate(grupper):
        deler = [les(f) for f in filer]
        (kn / f"{i + 1:02d}-{navn}.md").write_text("\n\n---\n\n".join(deler), encoding="utf-8")
        alle += deler
    (ROOT / "chatgpt" / "kompendium-komplett.md").write_text(
        "# Kompendium: Geografisk IT og kunstig intelligens (v1.0, komplett tekstutgave)\n\n"
        + "\n\n---\n\n".join(alle), encoding="utf-8")
    print(len(grupper), "kunnskapsfiler og kompendium-komplett.md skrevet til", ROOT / "chatgpt")


if __name__ == "__main__":
    ov = hoved()
    rader = ["<!-- Generert fra docs/index.html. Ikke rediger her. -->",
             "# Oversikt: kapitler, kort sagt og seksjoner", "",
             "Les denne først. Slå deretter opp bare filen eller seksjonen du trenger.", ""]
    for id_, tittel, del_, fn, sammendrag, h3 in ov:
        if id_ in ("forord",):
            continue
        rader.append(f"## [{tittel}]({fn})" + (f"  ({del_})" if del_ else ""))
        if sammendrag:
            rader.append("")
            rader.append(sammendrag)
        if h3:
            rader.append("")
            rader.append("Seksjoner: " + "; ".join(h3))
        rader.append("")
    (UT / "00-oversikt.md").write_text("\n".join(rader), encoding="utf-8")
    print(len(ov), "filer skrevet til", UT)
    bygg_chatgpt(ov)
