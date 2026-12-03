#!/usr/bin/env python3
"""Build a static copy of the BDMP Encoding Manual for GitHub Pages.

Reads the WordPress→Jekyll export in this folder (the *.md files with
WordPress shortcodes) and writes plain HTML to ./docs.  Only the
information pages are published: the forum, log-in and account pages are
left out.  Standard library only:

    python3 build.py
"""

import csv
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
SITE_NAME = "BDMP Encoding Manual"

# --------------------------------------------------------------------------
# Site structure: (source file, output path, children)
# Output paths are directories; each page becomes <path>/index.html.
# --------------------------------------------------------------------------

HEADER_TAGS = ["teiheader", "filedesc", "titlestmt", "publicationstmt",
               "sourcedesc", "encodingdesc", "profiledesc"]
GENERAL_REMARKS = ["markup", "elements-and-tags", "attributes-and-their-values",
                   "special-case-xmlid", "entities", "spacing"]


def text_tags():
    d = os.path.join(ROOT, "the-tags", "encoding-text")
    names = [f[:-3] for f in os.listdir(d) if f.endswith(".md")]
    return sorted(names, key=lambda n: n.lower())


def tree():
    return [
        ("sample-page-2.md", "", []),
        ("general-remarks.md", "general-remarks",
         [(f"general-remarks/{n}.md", f"general-remarks/{n}", []) for n in GENERAL_REMARKS]),
        ("the-tags.md", "the-tags", [
            ("the-tags/encoding-header.md", "the-tags/encoding-header",
             [(f"the-tags/encoding-header/{n}.md", f"the-tags/encoding-header/{n}", [])
              for n in HEADER_TAGS]),
            ("the-tags/encoding-text.md", "the-tags/encoding-text",
             [(f"the-tags/encoding-text/{n}.md", f"the-tags/encoding-text/{n}", [])
              for n in text_tags()]),
            ("the-tags/what-to-do-with.md", "the-tags/what-to-do-with", [
                ("the-tags/what-to-do-with/doodles.md", "the-tags/what-to-do-with/doodles", []),
                ("diagram.md", "the-tags/what-to-do-with/diagram", []),
                ("the-tags/what-to-do-with/open-variants.md", "the-tags/what-to-do-with/open-variants", []),
                ("the-tags/what-to-do-with/transpositions.md", "the-tags/what-to-do-with/transpositions", []),
            ]),
            ("the-tags/4-validation.md", "the-tags/4-validation", []),
        ]),
        ("more-info.md", "more-info", [
            ("more-info/about-the-manual.md", "more-info/about-the-manual", []),
            ("how-to/how-to-read-the-manual.md", "more-info/how-to-read-the-manual", []),
            ("more-info/useful-links.md", "more-info/useful-links", []),
            ("more-info/news-and-updates.md", "more-info/news-and-updates", []),
            ("more-info/contact.md", "more-info/contact", []),
        ]),
    ]


NEWS_PATH = "more-info/news-and-updates"

# Old slugs that do not match a file name.
SLUG_ALIASES = {
    "147-2": "body",
    "entries": "entities",
    "encoding-text": "encoding-text",
}

# Links to these old pages are removed (the link text is kept).
DROPPED = re.compile(r"(post_type=forum|/forums?/|/log-in|wp-login|wp-admin|"
                     r"how-to-use-the-(forum|website)|known-issues|/tutorials)")

# --------------------------------------------------------------------------
# Reading the export
# --------------------------------------------------------------------------


def read_page(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        raw = f.read()
    meta, body = {}, raw
    m = re.match(r"---\n(.*?)\n---\n?(.*)", raw, re.S)
    if m:
        body = m.group(2)
        key = None
        for line in m.group(1).splitlines():
            km = re.match(r"([a-z_]+):\s*(.*)", line)
            if km:
                key, val = km.group(1), km.group(2).strip()
                if len(val) >= 2 and val[0] == val[-1] and val[0] in "'\"":
                    val = val[1:-1].replace("''", "'")
                meta[key] = val
    meta["title"] = html.unescape(meta.get("title", ""))
    return meta, body


# --------------------------------------------------------------------------
# XML syntax highlighting for [xml] blocks
# --------------------------------------------------------------------------

TOKEN = re.compile(r"<!--.*?-->|<\?.*?\?>|</?[A-Za-z_][\w:.-]*(?:\s+[^<>]*?)?/?>|&#?\w+;", re.S)
ATTR = re.compile(r'([\w:.-]+)(\s*=\s*)("[^"]*"|\'[^\']*\')')


def hl_tag(tag):
    e = html.escape
    if tag.startswith("<!--"):
        return f'<span class="x-c">{e(tag)}</span>'
    if tag.startswith("<?"):
        return f'<span class="x-pi">{e(tag)}</span>'
    if tag.startswith("&"):
        return f'<span class="x-ent">{e(tag)}</span>'
    m = re.match(r"(</?)([\w:.-]+)(.*?)(/?>)$", tag, re.S)
    if not m:
        return e(tag)
    open_, name, attrs, close = m.groups()
    out, pos = [], 0
    for am in ATTR.finditer(attrs):
        out.append(e(attrs[pos:am.start()]))
        out.append(f'<span class="x-an">{e(am.group(1))}</span>{e(am.group(2))}'
                   f'<span class="x-av">{e(am.group(3))}</span>')
        pos = am.end()
    out.append(e(attrs[pos:]))
    return (f'<span class="x-t">{e(open_)}{e(name)}</span>' + "".join(out) +
            f'<span class="x-t">{e(close)}</span>')


def render_xml(attrs, content):
    # Inside the shortcode the code is HTML-escaped once; a few blocks were
    # escaped twice (&amp;lt;).  Undo that, then unescape to get raw XML.
    content = content.replace("&amp;lt;", "&lt;").replace("&amp;gt;", "&gt;")
    content = re.sub(r"</?p[^>]*>", "", content)
    code = html.unescape(content).replace("\r", "")
    code = code.replace(" ", " ")
    lines = code.split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    code = "\n".join(lines).expandtabs(4)
    out, pos = [], 0
    for m in TOKEN.finditer(code):
        out.append(html.escape(code[pos:m.start()]))
        out.append(hl_tag(m.group(0)))
        pos = m.end()
    out.append(html.escape(code[pos:]))
    highlighted = "".join(out)
    hl = set()
    hm = re.search(r'highlight="([\d,\s-]+)"', attrs or "")
    if hm:
        for part in hm.group(1).split(","):
            part = part.strip()
            if "-" in part:
                a, b = part.split("-")
                hl.update(range(int(a), int(b) + 1))
            elif part:
                hl.add(int(part))
    # Spans never cross a newline except comments; wrap lines for highlighting.
    if hl:
        rendered = []
        for i, line in enumerate(highlighted.split("\n"), 1):
            cls = ' class="hl"' if i in hl else ""
            rendered.append(f'<span{cls}>{line}</span>')
        highlighted = "\n".join(rendered)
    return f'<pre class="code"><code>{highlighted}</code></pre>'


# --------------------------------------------------------------------------
# [table] shortcode (Easy Table plugin: CSV rows, first row is the header)
# --------------------------------------------------------------------------


def render_table(attrs, content):
    content = re.sub(r"</?p[^>]*>", "\n", content)
    # Styling spans and title attributes only get in the way of CSV parsing
    content = re.sub(r"</?span[^>]*>|<b>\s*</b>", "", content)
    content = re.sub(r'\s+title="[^"]*"', "", content)
    rows = []
    for ln in content.split("\n"):
        ln = ln.strip()
        if not ln:
            continue
        # In "Label:,values" tables a line without a label continues the previous row
        if rows and re.match(r"Rules\s*,", rows[0]) and not re.match(r"[A-Za-z ]+:?\s*,", ln):
            rows[-1] += ln
        else:
            rows.append(ln)
    parsed = []
    for row in rows:
        cells = next(csv.reader([row], skipinitialspace=True))
        parsed.append([c.strip() for c in cells])
    if not parsed:
        return ""
    ncols = len(parsed[0])
    if ncols == 2:  # "Label:,value" rows: split only on the first comma
        parsed = [parsed[0]] + [[r.split(",", 1)[0].strip(), r.split(",", 1)[1].strip() if "," in r else ""]
                                for r in rows[1:]]
    # Drop columns that are empty everywhere (entities table has a blank first column)
    width = max(len(r) for r in parsed)
    parsed = [r + [""] * (width - len(r)) for r in parsed]
    keep = [i for i in range(width) if any(r[i] for r in parsed)]
    parsed = [[r[i] for i in keep] for r in parsed]

    def cell(c):
        # Validation tables separate elements with "|"
        if "|" in c and "<a" in c or c.count("|") > 1:
            items = [x.strip() for x in c.split("|") if x.strip()]
            return '<span class="taglist">' + "".join(f"<span>{x}</span>" for x in items) + "</span>"
        return c

    head = "".join(f"<th>{c}</th>" for c in parsed[0])
    body = "".join("<tr>" + "".join(
        (f"<th scope=\"row\">{cell(c)}</th>" if j == 0 and ncols == 2 else f"<td>{cell(c)}</td>")
        for j, c in enumerate(r)) + "</tr>" for r in parsed[1:])
    cls = "validation" if ncols == 2 else "data"
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


# --------------------------------------------------------------------------
# Body conversion
# --------------------------------------------------------------------------

BLOCK_LINE = re.compile(
    r"^\s*(</?(h[1-6]|ul|ol|li|hr|div|table|thead|tbody|tr|td|th|pre|blockquote|article|section|figure)\b"
    r"|\x00\d+\x00$|\[/?ebs-[^\]]*\]$|<a name=\"[^\"]*\">\s*</a>$)", re.I)


def autop(text):
    """A small wpautop: wrap runs of inline lines in <p>, keep block lines."""
    out, para = [], []

    def flush():
        if para:
            joined = "<br>\n".join(para).strip()
            if joined and joined not in ("&nbsp;",):
                out.append(f"<p>{joined}</p>")
            para.clear()

    for line in text.split("\n"):
        s = line.strip()
        if not s or s == "&nbsp;":
            flush()
        elif BLOCK_LINE.match(s):
            flush()
            out.append(s)
        else:
            para.append(s)
    flush()
    return "\n".join(out)


class Ctx:
    tabset = 0


def convert_tabs(m, ctx):
    inner = m.group(1)
    set_id = ctx.tabset
    ctx.tabset += 1
    parts = re.findall(r'\[ebs-tab ([^\]]*)\](.*?)\[/ebs-tab\]', inner, re.S)
    nav, panes = [], []
    active_idx = 0
    for i, (attrs, _) in enumerate(parts):
        if 'active="active"' in attrs:
            active_idx = i
    for i, (attrs, content) in enumerate(parts):
        tm = re.search(r'title="([^"]*)"', attrs)
        title = tm.group(1) if tm else f"Tab {i + 1}"
        pid = f"pane-{set_id}-{i}"
        sel = "true" if i == active_idx else "false"
        nav.append(f'<button type="button" role="tab" aria-selected="{sel}" '
                   f'aria-controls="{pid}" id="{pid}-tab">{title}</button>')
        hidden = "" if i == active_idx else " hidden"
        panes.append(f'<div class="tab-pane" role="tabpanel" id="{pid}" '
                     f'aria-labelledby="{pid}-tab" data-title="{html.escape(title)}"{hidden}>\n{content}\n</div>')
    return ('<div class="tabs">\n<div class="tab-list" role="tablist">' + "".join(nav) +
            "</div>\n" + "\n".join(panes) + "\n</div>")


def convert_body(body, src):
    placeholders = []

    def stash(html_):
        placeholders.append(html_)
        return f"\n\x00{len(placeholders) - 1}\x00\n"

    # Wrapper markup copied from the old theme (blog posts)
    body = re.sub(r"</?(article|div)[^>]*>", "\n", body)
    body = body.replace("\r\n", "\n")
    # Link titles only repeat the link text (and some contain raw "<"), drop them
    body = re.sub(r'(<a\b[^>]*?)\s+title="[^"]*"', r"\1", body)
    body = body.replace("\u00a0", " ")  # stray non-breaking spaces from the WP editor
    body = re.sub(r"\[xml([^\]]*)\](.*?)\[/xml\]", lambda m: stash(render_xml(m.group(1), m.group(2))), body, flags=re.S)
    body = re.sub(r"\[table([^\]]*)\](.*?)\[/table\]", lambda m: stash(render_table(m.group(1), m.group(2))), body, flags=re.S)

    # Old WordPress warning about its own highlighter bug: no longer applies.
    body = re.sub(r"\[ebs-panel-footer\]<strong>WARNING:</strong> due to a bug in the Wordpress.*?\[/ebs-panel-footer\]",
                  "", body, flags=re.S)

    # Rebuild paragraphs from scratch
    body = re.sub(r"<p[^>]*>|</p>", "\n\n", body)
    body = re.sub(r"(\[/?ebs-[^\]]*\])", r"\n\1\n", body)
    body = re.sub(r"(<hr[^>]*>|<h[1-6][^>]*>.*?</h[1-6]>|</?[ou]l[^>]*>)", r"\n\1\n", body, flags=re.S)
    body = autop(body)

    # Shortcodes → HTML
    ctx = Ctx()
    body = re.sub(r"\[ebs-tabs[^\]]*\](.*?)\[/ebs-tabs\]", lambda m: convert_tabs(m, ctx), body, flags=re.S)

    def button(m):
        a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        return f'<p><a class="button" href="{a.get("link", "#")}">{a.get("title", "Download")}</a></p>'
    body = re.sub(r"\[ebs-button ([^\]]*)\]", button, body)
    body = re.sub(r'\[ebs-panel style="([^"]*)"\]', r'<div class="panel \1">', body)
    body = re.sub(r"\[ebs-panel\]", '<div class="panel panel-info">', body)
    for part in ("header", "content", "footer"):
        body = body.replace(f"[ebs-panel-{part}]", f'<div class="panel-{part}">')
        body = body.replace(f"[/ebs-panel-{part}]", "</div>")
    body = body.replace("[/ebs-panel]", "</div>")
    body = body.replace("<p><div", "<div").replace("</div></p>", "</div>")

    body = re.sub(r"\x00(\d+)\x00", lambda m: placeholders[int(m.group(1))], body)

    # Cleanup of WordPress inline styling
    body = re.sub(r'\s*style="text-align: justify;"', "", body)
    body = re.sub(r'\s*style="padding-left: 30px;"', "", body)
    body = re.sub(r'\s*class="(p1|s1)"', "", body)
    body = re.sub(r"<h5>\s*</h5>|<p>\s*</p>", "", body)
    body = re.sub(r'<a name="([^"]*)">\s*</a>', r'<a id="\1" class="anchor"></a>', body)
    body = re.sub(r'<p><a id="([^"]*)" class="anchor"></a></p>', r'<a id="\1" class="anchor"></a>', body)
    body = re.sub(r'<img ([^>]*?)\s*/>', r'<img \1 loading="lazy">', body)

    leftovers = re.findall(r"\[/?(?:ebs-[a-z-]+|xml|table)[^\]]*\]", body)
    if leftovers:
        print(f"  ! leftover shortcodes in {src}: {leftovers[:3]}", file=sys.stderr)
    return body


# --------------------------------------------------------------------------
# Links and assets
# --------------------------------------------------------------------------


class Site:
    def __init__(self):
        self.pages = []       # dicts: src, path, title, meta, body, parent, children
        self.by_slug = {}
        self.by_id = {}
        self.assets = set()
        self.posts = []
        self.warnings = []

    def add(self, src, path, children, parent=None):
        meta, body = read_page(src)
        page = {"src": src, "path": path, "title": meta["title"], "meta": meta,
                "raw": body, "parent": parent, "children": []}
        self.pages.append(page)
        slug = path.rsplit("/", 1)[-1] if path else "home"
        self.by_slug.setdefault(slug.lower(), page)
        self.by_id[meta.get("id")] = path
        for c in children:
            page["children"].append(self.add(*c, parent=page))
        return page

    def resolve(self, href, here, src):
        """Return the new href for an old one, or None to unlink."""
        h = html.unescape(href)
        if h.startswith(("mailto:", "#")):
            return href
        h = re.sub(r"^https?://(bdmpmanual\.uantwerpen\.be|uahost\.uantwerpen\.be/bdmp)", "", h)
        if re.match(r"^[a-z]+:", h):
            return href
        if DROPPED.search(h):
            return None
        h = h.replace("/index.php/", "/").replace("/EncodingManual/", "/")
        path, _, frag = h.partition("#")
        frag = "#" + frag if frag else ""
        if path.startswith("/wp-content/"):
            self.assets.add(path.lstrip("/"))
            return rel(here, path.lstrip("/"), is_file=True)
        target = None
        idm = re.search(r"page_id=(\d+)", path)
        if idm:
            target = self.by_id.get(idm.group(1))
        elif path.strip("/") == "":
            target = ""
        else:
            slug = path.strip("/").split("/")[-1].lower()
            slug = SLUG_ALIASES.get(slug, slug)
            if slug in self.by_slug:
                target = self.by_slug[slug]["path"]
            elif slug in self.post_slugs:
                target, frag = NEWS_PATH, "#" + slug
        if target is None:
            self.warnings.append(f"{src}: unresolved link {href}")
            return None
        return rel(here, target) + frag


def rel(here, target, is_file=False):
    """Relative URL from page directory `here` to `target`."""
    r = os.path.relpath(target or ".", here or ".")
    if is_file:
        return r
    return "./" if r == "." else r + "/"


def rewrite_links(body, page, site):
    here = page["path"]

    def a_tag(m):
        attrs, inner = m.group(1), m.group(2)
        hm = re.search(r'href="([^"]*)"', attrs)
        if not hm:
            return m.group(0)
        new = site.resolve(hm.group(1), here, page["src"])
        if new is None:
            return inner
        attrs = attrs.replace(hm.group(0), f'href="{new}"')
        attrs = re.sub(r'\s*rel="nofollow"', "", attrs)
        if new.startswith("http"):
            attrs += ' rel="noopener"'
        return f"<a{attrs}>{inner}</a>"

    body = re.sub(r"<a(\s[^>]*)>(.*?)</a>", a_tag, body, flags=re.S)

    def src_attr(m):
        new = site.resolve(m.group(1), here, page["src"])
        return f'src="{new}"' if new else m.group(0)
    body = re.sub(r'src="([^"]*)"', src_attr, body)
    return body


# --------------------------------------------------------------------------
# Page-specific edits (things that only made sense on the WordPress site)
# --------------------------------------------------------------------------


def page_fixes(src, body):
    if src == "more-info/contact.md":
        # "Subscribe" needed a WordPress account
        body = re.sub(r"<p[^>]*>If you would like us to keep you posted.*?</p>\s*", "", body, flags=re.S)
    if src == "the-tags/the-tags.md" or src == "the-tags.md":
        body = body.replace("in the sidebar on your right", "in the sidebar")
    body = re.sub(r"\s*\(in the sidebar on the righthand side of each page\)", " (at the top of each page)", body)
    body = re.sub(r"in the sidebar on (your|the) right(hand side)?", "in the sidebar", body)
    return body


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------


def esc(s):
    return html.escape(s, quote=True)


def nav_tree(site, page, items, depth=0):
    out = ["<ul>"]
    for it in items:
        cur = it is page
        on_path = cur or is_ancestor(it, page)
        cls = ' class="current"' if cur else ""
        aria = ' aria-current="page"' if cur else ""
        out.append(f'<li{cls}><a href="{rel(page["path"], it["path"])}"{aria}>{esc(it["title"])}</a>')
        if it["children"] and (on_path or depth == 0 and it["parent"] is not None):
            out.append(nav_tree(site, page, it["children"], depth + 1))
        out.append("</li>")
    out.append("</ul>")
    return "".join(out)


def is_ancestor(a, p):
    while p is not None:
        if p is a:
            return True
        p = p["parent"]
    return False


def section_of(page):
    while page["parent"] is not None:
        page = page["parent"]
    return page


def render(site, page, top):
    here = page["path"]
    root = rel(here, "")
    section = section_of(page)
    topnav = "".join(
        f'<a href="{rel(here, t["path"])}"{" aria-current=\"true\"" if t is section else ""}>'
        f'{esc("Home" if t["path"] == "" else t["title"])}</a>' for t in top)

    sidebar = ""
    if section["path"] != "":
        sidebar = (f'<nav class="sidebar" aria-label="Section">'
                   f'<p class="sidebar-title"><a href="{rel(here, section["path"])}">{esc(section["title"])}</a></p>'
                   f'{nav_tree(site, page, section["children"])}</nav>')

    crumbs = []
    p = page["parent"]
    while p is not None:
        crumbs.insert(0, f'<a href="{rel(here, p["path"])}">{esc(p["title"])}</a>')
        p = p["parent"]
    crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb">{" › ".join(crumbs)}</nav>' if crumbs else ""

    children = ""
    if page["children"] and page["path"] != "":
        children = ('<ul class="child-list">' + "".join(
            f'<li><a href="{rel(here, c["path"])}">{esc(c["title"])}</a></li>' for c in page["children"]) + "</ul>")

    title = page["title"]
    doc_title = SITE_NAME if page["path"] == "" else f"{title} · {SITE_NAME}"
    layout = "with-sidebar" if sidebar else "no-sidebar"
    return f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(doc_title)}</title>
<link rel="stylesheet" href="{root}assets/style.css">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
</head>
<body data-root="{root}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="inner">
    <a class="brand" href="{root}"><span class="brand-mark">&lt;/&gt;</span> {SITE_NAME}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="topnav">Menu</button>
    <nav id="topnav" class="topnav" aria-label="Main">{topnav}</nav>
    <div class="search" role="search">
      <input type="search" id="search" placeholder="Search the manual…" aria-label="Search the manual" autocomplete="off">
      <ul id="search-results" class="search-results" hidden></ul>
    </div>
  </div>
</header>
<div class="page {layout}">
  {sidebar}
  <main id="main">
    {crumb_html}
    <h1>{esc(title)}</h1>
    <div class="content">
{page["html"]}
{children}
    </div>
  </main>
</div>
<footer class="site-footer">
  <div class="inner">
    <p>The BDMP Encoding Manual is the encoding resource of the <a href="https://www.beckettarchive.org" rel="noopener">Beckett Digital Manuscript Project</a>, Centre for Manuscript Genetics, University of Antwerp.</p>
  </div>
</footer>
<script src="{root}assets/search-index.js"></script>
<script src="{root}assets/site.js"></script>
</body>
</html>
"""


def build_news(site):
    posts = []
    for f in sorted(os.listdir(os.path.join(ROOT, "_posts")), reverse=True):
        if not f.endswith(".md"):
            continue
        meta, body = read_page(os.path.join("_posts", f))
        slug = meta.get("permalink", "").strip("/").split("/")[-1] or f[11:-3]
        posts.append({"slug": slug, "title": meta["title"], "date": meta["date"][:10], "raw": body,
                      "src": "_posts/" + f})
    return posts


def fmt_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")


def plain_text(h):
    t = re.sub(r"<pre.*?</pre>", " ", h, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    site = Site()
    top = [site.add(*t) for t in tree()]
    posts = build_news(site)
    site.post_slugs = {p["slug"] for p in posts}

    for page in site.pages:
        body = convert_body(page["raw"], page["src"])
        body = page_fixes(page["src"], body)
        if page["path"] == NEWS_PATH:
            parts = []
            for post in posts:
                pb = convert_body(post["raw"], post["src"])
                pb = rewrite_links(pb, {"path": NEWS_PATH, "src": post["src"]}, site)
                parts.append(f'<article class="post" id="{post["slug"]}"><h2>{esc(post["title"])}</h2>'
                             f'<p class="post-date"><time datetime="{post["date"]}">{fmt_date(post["date"])}</time></p>'
                             f"{pb}</article>")
            body += "\n".join(parts)
        page["html"] = rewrite_links(body, page, site)

    index = []
    for page in site.pages:
        dest = os.path.join(OUT, page["path"], "index.html")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(render(site, page, top))
        sec = section_of(page)
        index.append({"t": page["title"], "u": page["path"] + "/" if page["path"] else "",
                      "s": "" if sec is page else sec["title"],
                      "x": plain_text(page["html"])[:4000]})

    # Static assets
    shutil.copytree(os.path.join(ROOT, "site-assets"), os.path.join(OUT, "assets"))
    with open(os.path.join(OUT, "assets", "search-index.js"), "w", encoding="utf-8") as f:
        f.write("window.SEARCH_INDEX=" + json.dumps(index, ensure_ascii=False) + ";\n")

    missing = []
    for a in sorted(site.assets):
        srcf = os.path.join(ROOT, a)
        if os.path.isfile(srcf):
            dst = os.path.join(OUT, a)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(srcf, dst)
        else:
            missing.append(a)

    with open(os.path.join(OUT, ".nojekyll"), "w") as f:
        f.write("")

    print(f"Built {len(site.pages)} pages, {len(posts)} news posts, {len(site.assets) - len(missing)} assets → {OUT}")
    for w in site.warnings:
        print("  ! " + w, file=sys.stderr)
    for m in missing:
        print("  ! missing asset " + m, file=sys.stderr)


if __name__ == "__main__":
    main()
