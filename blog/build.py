#!/usr/bin/env python3
"""Génère le blog statique Metal Track dans docs/ à partir de blog/posts/*.md.

Usage : python3 blog/build.py
Les brouillons (blog/drafts/) ne sont jamais publiés : pour publier un article,
déplacez-le de blog/drafts/ vers blog/posts/ puis relancez ce script.
"""
import html, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS, OUT = ROOT / "posts", ROOT.parent / "docs"
SITE = "Metal Track — le blog"

CSS = """body{font:17px/1.65 system-ui,sans-serif;max-width:42rem;margin:0 auto;padding:1rem;color:#222}
a{color:#b45309}header{border-bottom:1px solid #ddd;margin-bottom:1.5rem}
h1,h2{line-height:1.25}.meta{color:#666;font-size:.9rem}li{margin:.3rem 0}"""


def inline(t):
    t = html.escape(t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)


def md(text):
    out, para, items = [], [], []
    def flush():
        nonlocal para, items
        if para: out.append("<p>%s</p>" % inline(" ".join(para))); para = []
        if items: out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(i) for i in items)); items = []
    for line in text.splitlines():
        m = re.match(r"(#{1,3}) (.+)", line)
        if m:
            flush(); n = len(m.group(1)); out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n))
        elif line.startswith("- "):
            if para: flush()
            items.append(line[2:])
        elif not line.strip(): flush()
        else:
            if items: flush()
            para.append(line.strip())
    flush()
    return "\n".join(out)


def parse(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    if not m: raise SystemExit("front matter manquant : %s" % path)
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
    for k in ("title", "date", "description"):
        if k not in meta: raise SystemExit("champ '%s' manquant : %s" % (k, path))
    return meta, m.group(2)


def page(title, body, root=""):
    return ("<!doctype html><html lang=fr><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'>"
            "<title>%s</title><style>%s</style>"
            "<header><a href='%sindex.html'>%s</a></header><main>%s</main></html>"
            % (html.escape(title), CSS, root, SITE, body))


def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    posts = []
    for p in POSTS.glob("*.md"):
        meta, body = parse(p)
        slug = p.stem
        (OUT / slug).mkdir()
        (OUT / slug / "index.html").write_text(page(
            meta["title"] + " — Metal Track",
            "<h1>%s</h1><p class=meta>%s</p>%s" % (html.escape(meta["title"]), meta["date"], md(body)),
            "../"), encoding="utf-8")
        posts.append((meta["date"], slug, meta))
    posts.sort(reverse=True)
    lis = "".join("<li><a href='%s/'>%s</a> <span class=meta>%s</span><br>%s</li>"
                  % (s, html.escape(m["title"]), d, html.escape(m["description"])) for d, s, m in posts)
    (OUT / "index.html").write_text(page(SITE, "<h1>%s</h1><ul>%s</ul>" % (SITE, lis)), encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    print("%d article(s) publié(s) dans %s" % (len(posts), OUT))


main()
