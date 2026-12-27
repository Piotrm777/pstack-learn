#!/usr/bin/env python3
"""Verify Batch 2 content and the built site. Run after npm run build."""
import json, re, sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit, unquote, urljoin
from bs4 import BeautifulSoup

root = Path(__file__).resolve().parent.parent
dist = root / "docs/.vitepress/dist"
m = json.loads((root / "SITE_MAP.json").read_text())
errors = []
def err(msg):
    errors.append(msg)

def html_file(url_path):
    p = unquote(url_path).lstrip("/")
    candidates = [dist / p / "index.html"] if (not p or p.endswith("/")) else [
        dist / p, dist / (p + ".html"), dist / p / "index.html"]
    return next((c for c in candidates if c.is_file()), None)

def page_url(p, lang):
    s = "/" if p["id"] == "home" else "/" + re.sub(r"/index$", "/", p["id"])
    return ("/en" + s) if lang == "en" else s

cache = {}
def soup(f):
    f = f.resolve()
    if f not in cache:
        cache[f] = BeautifulSoup(f.read_text(), "html.parser")
    return cache[f]

TICK = chr(96)
def inline(text):
    return Counter(re.findall(TICK + "([^" + TICK + "\n]+)" + TICK, text))

def norm(s):
    return s.replace("\r\n", "\n").strip()

batch = [p for p in m["pages"] if p["batch"] == 2]
counts = Counter()
placeholder = re.compile(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER|Placeholder|placeholder)\b|(?i:lorem ipsum)|\[\[copy-code-|@@[a-z-]+")

for p in batch:
    for lang in ("pl", "en"):
        f = root / p[lang]
        if not f.is_file():
            err("Missing page: " + p[lang]); continue
        counts[lang] += 1
        text = f.read_text()
        for match in placeholder.finditer(text):
            err(f"Placeholder {match.group(0)!r} in {p[lang]}")
        if "<GuideBox>" not in text or 'class="doc-tag"' not in text:
            err("Missing overview wrapper or tag: " + p[lang])
        h = html_file(page_url(p, lang))
        if not h:
            err("Missing built page: " + p[lang]); continue
        doc = soup(h).select_one(".vp-doc")
        if doc is None:
            err("Missing rendered content: " + p[lang]); continue
        if not doc.select_one(".guide-box"):
            err("Missing rendered overview: " + p[lang])
        for s in p["sources"]:
            raw = (root / "docs/sources" / s).read_text()
            upstream = Path(m["upstream"]) / s
            if upstream.exists() and upstream.read_bytes() != (root / "docs/sources" / s).read_bytes():
                err("Source differs from upstream: " + s)
            details = doc.select("details.source-doc")
            rendered = [norm(d.select_one("pre").get_text()) for d in details if d.select_one("pre")]
            if norm(raw) not in rendered:
                err(f"Rendered original missing or altered: {p[lang]} <- {s}")
            else:
                counts["originals"] += 1
            if p["id"] not in ("playbooks/bug-fix", "principles/fix-root-causes"):
                if "<<< @/sources/" + s + " " not in text:
                    err("Missing source snippet: " + p[lang])

            body = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S).strip()
            if lang == "pl":
                tr = text.split("## Tłumaczenie", 1)[-1].split("## Oryginał", 1)[0]
                src_codes = inline(raw)
                tr_codes = inline(tr)
                missing = src_codes - tr_codes
                if missing:
                    err(f"Inline code missing in translation {p[lang]}: {dict(missing)}")
                def lists(t):
                    return sum(1 for line in t.splitlines() if re.match(r"\s*(?:[-*]|\d+\.)\s+", line))
                if lists(body) != lists(tr):
                    err(f"List item count differs: {p[lang]}: {lists(body)} source, {lists(tr)} translated")
                ratio = len(tr.split()) / max(1, len(body.split()))
                if ratio < 0.75:
                    err(f"Translation suspiciously short: {p[lang]} ({ratio:.2f})")
            else:
                # The assembler removes the repeated H1 from principle pages.
                if p["section"] == "principles" and body.startswith("# "):
                    body = "\n".join(body.splitlines()[1:])
                # Every source line should appear in the English documentation.
                main = text.split("## Original documentation", 1)[-1]
                if p["id"] in ("playbooks/bug-fix", "principles/fix-root-causes"):
                    inc = re.search(r"<!--@include: (.*?)\{(\d+),\}-->", main)
                    if not inc:
                        err("Missing English include: " + p[lang])
                    else:
                        included = (f.parent / inc.group(1)).resolve().read_text().splitlines()
                        main = "\n".join(included[int(inc.group(2)) - 1:])
                        # The sample Bug fix page starts its include after the repeated title.
                        if p["id"] == "playbooks/bug-fix":
                            body = "\n".join(body.splitlines()[1:])
                for line in body.splitlines():
                    if not line.strip():
                        continue
                    expected = line.replace("<", "&lt;").replace("{{", "&#123;&#123;")
                    if line not in main and expected not in main:
                        # Links and inline-code escaping can change individual lines.
                        if "](" in line or TICK in line:
                            simplified = re.sub(r"\]\([^)]*\)", "]", line)
                            if simplified in re.sub(r"\]\([^)]*\)", "]", main):
                                continue
                            unescaped = main.replace("&lt;", "<").replace("&#123;&#123;", "{{")
                            if simplified == "" or simplified in re.sub(r"\]\([^)]*\)", "]", unescaped):
                                continue
                        err(f"English line missing in {p[lang]}: {line[:120]}")

# Check every built HTML page for links, anchors, and external resources.
links = anchors = external_resources = 0
built = sorted(dist.rglob("*.html"))
for f in built:
    rel = f.relative_to(dist).as_posix()
    current = "/" + rel
    d = soup(f)
    for tag in d.find_all(["script", "img", "iframe", "source", "video", "audio", "link", "embed", "object"]):
        attrs = ["src", "href", "data", "srcset", "poster"]
        for attr in attrs:
            val = tag.get(attr)
            if not val:
                continue
            if isinstance(val, list):
                val = " ".join(val)
            if re.match(r"(?:https?:)?//", val):
                external_resources += 1
                err(f"External resource in {rel}: <{tag.name} {attr}={val}>")
    for a in d.find_all("a", href=True):
        href = a["href"]
        u = urlsplit(href)
        if u.scheme or u.netloc:
            continue
        links += 1
        target_path = unquote(u.path)
        if not target_path:
            target = f
        else:
            absolute = urljoin(current, u.path)
            target = html_file(absolute)
        if target is None:
            err(f"Broken link in {rel}: {href}"); continue
        if re.match(r"/(en/)?skills/", urlsplit(urljoin(current, href)).path):
            err(f"Link to Batch 3 skill page in {rel}: {href}")
        if u.fragment and target.suffix == ".html":
            anchors += 1
            if soup(target).find(id=unquote(u.fragment)) is None:
                err(f"Missing anchor in {rel}: {href}")

for css in dist.rglob("*.css"):
    for match in re.finditer(r"""(?:url\(\s*['"]?|@import\s*['"])((?:https?:)?//[^'")\s]+)""", css.read_text()):
        external_resources += 1
        err(f"External CSS resource in {css.relative_to(dist)}: {match.group(1)}")

# Navigation: every Batch 2 page must appear in both sidebars and both top navs.
for lang in ("pl", "en"):
    home = html_file(("/en" if lang == "en" else "") + "/playbooks/")
    d = soup(home)
    side = {a["href"] for a in d.select(".VPSidebar a[href]")}
    top = {a["href"] for a in d.select(".VPNavBar a[href]")}
    def contains(links_set, url):
        target = html_file(url)
        return any(html_file(urlsplit(x).path) == target for x in links_set)
    for p in batch:
        if not contains(side, page_url(p, lang)):
            err(f"Missing from {lang} sidebar: {p['id']}")
    for section in ("playbooks", "principles"):
        url = ("/en" if lang == "en" else "") + "/" + section + "/"
        if not contains(top, url):
            err(f"Missing from {lang} top navigation: {url}")
        index = html_file(url)
        linked = {html_file(urlsplit(a["href"]).path) for a in soup(index).select(".vp-doc a[href]") if not urlsplit(a["href"]).scheme}
        for p in batch:
            if p["section"] == section and p["sources"] and html_file(page_url(p, lang)) not in linked:
                err(f"Missing from {lang} {section} index: {p['id']}")
    for p in m["pages"]:
        if p["batch"] in (0, 1):
            for l in ("pl", "en"):
                if not (root / p[l]).exists():
                    err("Missing earlier page: " + p[l])

print(f"Batch 2 pages: {len(batch)}; PL files: {counts['pl']}; EN files: {counts['en']}")
print(f"Verified rendered originals: {counts['originals']}")
print(f"Built HTML files checked: {len(built)}")
print(f"Internal links checked: {links}; anchor links checked: {anchors}")
print(f"External resources: {external_resources}")
print(f"Errors: {len(errors)}")
for e in errors:
    print("ERROR:", e)
sys.exit(1 if errors else 0)
