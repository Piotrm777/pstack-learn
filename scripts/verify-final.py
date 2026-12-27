#!/usr/bin/env python3
"""Verify the complete bilingual site. Run after npm run build."""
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

batch = list(m["pages"])
if len(batch) != 115:
    err(f"Expected 115 pages in SITE_MAP.json, found {len(batch)}")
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
            original_text = "\n".join((root / "docs/sources" / s).read_text() for s in p["sources"])
            if match.group(0).lower() == "placeholder" and "placeholder" in original_text.lower():
                continue
            err(f"Placeholder {match.group(0)!r} in {p[lang]}")
        if p["id"] != "home" and "<GuideBox>" not in text:
            err("Missing overview wrapper: " + p[lang])
        if p["section"] in ("playbooks", "principles", "skills") and 'class="doc-tag"' not in text:
            err("Missing tag: " + p[lang])
        h = html_file(page_url(p, lang))
        if not h:
            err("Missing built page: " + p[lang]); continue
        doc = soup(h).select_one(".vp-doc")
        if doc is None:
            if p["id"] == "home" and soup(h).select_one(".home"):
                continue
            err("Missing rendered content: " + p[lang]); continue
        if p["id"] != "home" and not doc.select_one(".guide-box"):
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
                # Natural-language example prompts and labels are translated for Polish readers.
                translated_examples = {
                    "you press play [while the file loads]",
                }
                for code in list(missing):
                    if code in translated_examples:
                        del missing[code]
                    elif p["id"] == "skills/poteto-help" and s.endswith("references/recipes.md") and " " in code:
                        # Example prompts are translated; preserve the slash commands inside them.
                        commands = re.findall(r"(?<![\w/])/[a-z][a-z-]*", code)
                        if all(command in tr for command in commands):
                            del missing[code]
                if p["id"] == "guide/02-poteto-mode" and s.endswith("02-poteto-mode.md"):
                    # The source H1 is replaced by the localized page title.
                    if missing.get("/poteto-mode") == 1 and raw.splitlines()[0].startswith("# "):
                        del missing["/poteto-mode"]
                if missing:
                    err(f"Inline code missing in translation {p[lang]}: {dict(missing)}")
                def lists(t):
                    return sum(1 for line in t.splitlines() if re.match(r"\s*(?:[-*]|\d+\.)\s+", line))
                if s == p["sources"][0]:
                    combined = "\n".join(
                        re.sub(r"\A---\n.*?\n---\n", "", (root / "docs/sources" / x).read_text(), flags=re.S).strip()
                        for x in p["sources"])
                    if lists(combined) != lists(tr):
                        err(f"List item count differs: {p[lang]}: {lists(combined)} source, {lists(tr)} translated")
                combined_words = sum(len((root / "docs/sources" / x).read_text().split()) for x in p["sources"])
                ratio = len(tr.split()) / max(1, combined_words)
                # Very short skills contain proportionally many untranslated YAML metadata fields.
                if combined_words < 100:
                    visible = []
                    for x in p["sources"]:
                        source_text = (root / "docs/sources" / x).read_text()
                        fm_match = re.match(r"\A---\n(.*?)\n---\n", source_text, re.S)
                        if fm_match:
                            desc = re.search(r"^description:\s*(.*)$", fm_match[1], re.M)
                            if desc:
                                visible.append(desc[1])
                            source_text = source_text[fm_match.end():]
                        visible.append(source_text)
                    ratio = len(tr.split()) / max(1, len(" ".join(visible).split()))
                if ratio < 0.75:
                    err(f"Translation suspiciously short: {p[lang]} ({ratio:.2f})")
            else:
                # The assembler removes the first H1 and shifts the remaining headings.
                if p["section"] != "playbooks":
                    normalized = []
                    dropped = False
                    in_fence = False
                    for line in body.splitlines():
                        if re.match(r"^\s*(?:\x60{3}|~{3,})", line):
                            in_fence = not in_fence
                        hm = None if in_fence else re.match(r"^(#{1,6})\s+(.*)$", line)
                        if hm:
                            if not dropped and len(hm[1]) == 1:
                                dropped = True
                                continue
                            line = "#" * min(6, len(hm[1]) + 1) + " " + hm[2]
                        normalized.append(line)
                    body = "\n".join(normalized)
                    body = re.sub(r"^\x60{3}mermaid\n[\s\S]*?^\x60{3}\s*$", "", body, flags=re.M)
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
        if u.fragment and target.suffix == ".html":
            anchors += 1
            if soup(target).find(id=unquote(u.fragment)) is None:
                err(f"Missing anchor in {rel}: {href}")

for css in dist.rglob("*.css"):
    for match in re.finditer(r"""(?:url\(\s*['"]?|@import\s*['"])((?:https?:)?//[^'")\s]+)""", css.read_text()):
        external_resources += 1
        err(f"External CSS resource in {css.relative_to(dist)}: {match.group(1)}")


# Additional checks for the complete site.
def code_blocks(text):
    return re.findall(r"^\x60{3}[^\n]*\n[\s\S]*?^\x60{3}[ \t]*$", text, re.M)

def heading_count(text):
    text = re.sub(r"^\x60{3}[^\n]*\n[\s\S]*?^\x60{3}[ \t]*$", "", text, flags=re.M)
    return len(re.findall(r"^#{1,6}\s+", text, re.M))

strict_placeholder = re.compile(
    r"(?-i:\b(?:TODO|TBD|FIXME)\b)|coming soon|wkrótce|lorem ipsum|\[\[copy-code-|@@[a-z][a-z0-9-]*|"
    r"w przygotowaniu|wersja poglądowa|preview version|sample available|dostępny przykład|"
    r"serwis powstaje etapami|the site is being built in stages|will be added next|zostaną dodane w kolejnych",
    re.I)

notes = []
for p in m["pages"]:
    for lang in ("pl", "en"):
        f = root / p[lang]
        if not f.is_file():
            continue
        text = f.read_text()
        for match in strict_placeholder.finditer(text):
            word = match.group(0)
            # Preserve faithful upstream wording: autopilot-full says to push soon after starting.
            if p["id"] == "playbooks/autopilot-full" and lang == "pl" and word.lower() == "wkrótce":
                context = text[match.start():match.start()+22]
                if context.lower().startswith("wkrótce po rozpoczęciu"):
                    notes.append(f"Faithful translation retained in {p[lang]}: {context!r}")
                    continue
            err(f"Placeholder or unfinished note {word!r} in {p[lang]}")
        h = html_file(page_url(p, lang))
        if not h:
            continue
        d = soup(h)
        html = d.find("html")
        expected_lang = "en" if lang == "en" else "pl"
        if not html or not str(html.get("lang", "")).startswith(expected_lang):
            err(f"Wrong rendered language: {p[lang]}")
        doc = d.select_one(".vp-doc")
        if lang == "pl" and p["sources"]:
            box = doc.select_one(".guide-box") if doc else None
            title = box.select_one(".guide-box__title") if box else None
            if not title or title.get_text(strip=True) != "Omówienie":
                err("Missing Polish OMÓWIENIE: " + p[lang])
            if "## Tłumaczenie" not in text or "## Oryginał" not in text:
                err("Missing translation or original section: " + p[lang])
                continue
            tr = text.split("## Tłumaczenie", 1)[1].split("## Oryginał", 1)[0]
            if len(tr.split()) < 10:
                err("Empty Polish translation: " + p[lang])
            if not re.search(r"[ąćęłńóśźż]", tr, re.I):
                err("Translation does not appear to be Polish: " + p[lang])
            if not doc.select("details.source-doc"):
                err("Missing collapsible original: " + p[lang])
            counts["translated"] += 1
        if lang == "en" and p["sources"]:
            box = doc.select_one(".guide-box") if doc else None
            title = box.select_one(".guide-box__title") if box else None
            if not title or title.get_text(strip=True) != "Overview":
                err("Missing English OVERVIEW: " + p[lang])
        if p["section"] == "skills" and p["sources"]:
            guide = text.split("<GuideBox>", 1)[-1].split("</GuideBox>", 1)[0]
            labels = ["**Po co jest ten skill.**", "**Kiedy go użyć.**", "**Co daje w praktyce.**"] if lang == "pl" else [
                "**Purpose.**", "**When to use it.**", "**What it gives you.**"]
            for label in labels:
                if label not in guide:
                    err(f"Missing {label} in {p[lang]}")
            if lang == "pl":
                tr = text.split("## Tłumaczenie", 1)[-1].split("## Oryginał", 1)[0]
                expected_codes = []
                expected_heads = 0
                for i, s in enumerate(p["sources"]):
                    raw = (root / "docs/sources" / s).read_text()
                    body = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S).strip()
                    expected_codes += code_blocks(raw)
                    hs = heading_count(body)
                    first = re.search(r"^#{1,6}\s+", re.sub(r"^\x60{3}[^\n]*\n[\s\S]*?^\x60{3}[ \t]*$", "", body, flags=re.M), re.M)
                    cleaned = re.sub(r"^\x60{3}[^\n]*\n[\s\S]*?^\x60{3}[ \t]*$", "", body, flags=re.M)
                    first_line = cleaned[first.start():].splitlines()[0] if first else ""
                    if first_line.startswith("# "):
                        hs -= 1
                    expected_heads += hs + (1 if i > 0 else 0)
                    fm = re.match(r"\A---\n(.*?)\n---\n", raw, re.S)
                    if fm and "**Opis:**" not in tr:
                        err("Missing translated description: " + p[lang])
                if code_blocks(tr) != expected_codes:
                    err("Code blocks differ in translation: " + p[lang])
                if heading_count(tr) != expected_heads:
                    err(f"Heading count differs: {p[lang]}: {heading_count(tr)} translated, {expected_heads} expected")
                if "§" in text or "\\x60" in text:
                    err("Leftover editing marker: " + p[lang])
            else:
                if re.search(r"\*\*Description:\*\*\s*[>|]", text):
                    err("Unparsed multiline description: " + p[lang])

# Check local image, script, and stylesheet references.
for f in built:
    d = soup(f)
    rel = f.relative_to(dist).as_posix()
    for tag in d.find_all(["script", "img", "link", "source", "video", "audio"]):
        for attr in ("src", "href"):
            val = tag.get(attr)
            if not val or re.match(r"(?:https?:)?//|data:|mailto:", val):
                continue
            u = urlsplit(val)
            if u.path and html_file(urljoin("/" + rel, u.path)) is None:
                err(f"Broken local resource in {rel}: {val}")
    for tag in d.find_all(style=True):
        if re.search(r"url\(\s*['\"]?(?:https?:)?//", tag["style"]):
            external_resources += 1
            err(f"External inline style resource in {rel}")

# JavaScript should not load external scripts, styles, or fonts at runtime.
for js in dist.rglob("*.js"):
    content = js.read_text(errors="ignore")
    for match in re.finditer(r"""(?:import\s*\(|fetch\s*\()\s*['"](https?://[^'"]+)""", content):
        external_resources += 1
        err(f"External runtime resource in {js.relative_to(dist)}: {match.group(1)}")

catalog = json.loads((root / "docs/.vitepress/catalog.json").read_text())
for section in ("playbooks", "principles", "skills"):
    ids = [i["id"] for c in catalog[section] for i in c["items"]]
    expected = [p["id"] for p in m["pages"] if p["section"] == section and p["sources"]]
    if sorted(ids) != sorted(expected):
        err(f"Catalog does not match SITE_MAP for {section}")
for p in m["pages"]:
    if p["section"] == "skills" and p["sources"]:
        found = [c for c in catalog["skills"] if any(i["id"] == p["id"] for i in c["items"])]
        if len(found) != 1 or p.get("category", {}).get("id") != found[0]["id"]:
            err("Skill category differs between SITE_MAP and catalog: " + p["id"])

def target_of(href):
    return html_file(urlsplit(href).path)

for lang in ("pl", "en"):
    prefix = "/en" if lang == "en" else ""
    # Check the sidebar and top navigation on every localized content page.
    expected_pages = {html_file(page_url(p, lang)) for p in m["pages"]}
    required_top = [prefix + x for x in (
        "/", "/intro/what-is-pstack", "/structure/architecture", "/guide/", "/benny/",
        "/playbooks/", "/principles/", "/skills/", "/takeaways")]
    checked = 0
    for p in m["pages"]:
        h = html_file(page_url(p, lang))
        if not h:
            continue
        d = soup(h)
        top = {target_of(a["href"]) for a in d.select(".VPNavBar a[href]")}
        for url in required_top:
            if html_file(url) not in top:
                err(f"Missing from {lang} top navigation on {p['id']}: {url}")
        if p["id"] != "home":
            side = {target_of(a["href"]) for a in d.select(".VPSidebar a[href]")}
            missing = expected_pages - side
            if missing:
                err(f"Missing {len(missing)} pages from {lang} sidebar on {p['id']}: " +
                    ", ".join(sorted(str(x.relative_to(dist)) for x in missing if x)[:5]))
            checked += 1
    counts[lang + "-navigation"] = checked

    home = soup(html_file(prefix + "/"))
    home_links = {target_of(a["href"]) for a in home.select(".home a[href]")}
    for path in ("/intro/what-is-pstack", "/structure/architecture", "/playbooks/", "/principles/",
                 "/skills/", "/guide/", "/benny/", "/takeaways"):
        if html_file(prefix + path) not in home_links:
            err(f"Missing homepage link ({lang}): {path}")
    stats = home.select(".home .stats a[href]")
    if len(stats) != 4:
        err(f"Expected 4 linked homepage statistics ({lang}), found {len(stats)}")

    for section in ("playbooks", "principles", "skills"):
        index = soup(html_file(prefix + "/" + section + "/"))
        linked = {target_of(a["href"]) for a in index.select(".vp-doc a[href]") if not urlsplit(a["href"]).scheme}
        for p in m["pages"]:
            if p["section"] == section and p["sources"] and html_file(page_url(p, lang)) not in linked:
                err(f"Missing from {lang} {section} index: {p['id']}")

license_file = root / "LICENSE-pstack"
if not license_file.is_file():
    err("Missing LICENSE-pstack")
else:
    lic = license_file.read_text()
    for required in ("MIT License", "Copyright (c) 2026 Lauren Tan",
                     "The above copyright notice and this permission notice shall be included",
                     'THE SOFTWARE IS PROVIDED "AS IS"'):
        if required not in lic:
            err("License missing text: " + required)
    if license_file.read_bytes() != (root / "docs/sources/LICENSE").read_bytes():
        err("LICENSE-pstack differs from docs/sources/LICENSE")
    up = Path(m["upstream"]) / "LICENSE"
    if up.exists() and up.read_bytes() != license_file.read_bytes():
        err("LICENSE-pstack differs from upstream LICENSE")

search_files = sorted((dist / "assets/chunks").glob("@localSearchIndex*.js"))
for locale in ("root", "en"):
    found = [f for f in search_files if f.name.startswith("@localSearchIndex" + locale + ".")]
    if len(found) != 1 or found[0].stat().st_size < 1000:
        err(f"Missing or empty local search index: {locale}")
    else:
        content = found[0].read_text()
        for required in ("skills/architect", "skills/tdd", "playbooks/feature"):
            if required not in content:
                err(f"Search index {locale} does not contain {required}")

if counts["pl"] != 115 or counts["en"] != 115:
    err("Localized page count is not 115 + 115")

print(f"PL pages: {counts['pl']}/115; EN pages: {counts['en']}/115; total: {counts['pl'] + counts['en']}/230")
print(f"Polish source-backed pages with translation and original: {counts['translated']}")
print(f"Verified rendered originals across both languages: {counts['originals']}")
print(f"Content pages with verified navigation: PL {counts['pl-navigation']}, EN {counts['en-navigation']}")
print(f"Built HTML files checked: {len(built)}")
print(f"Internal links checked: {links}; anchor links checked: {anchors}")
print(f"External resources: {external_resources}")
print("License: " + ("MIT, Lauren Tan" if license_file.is_file() else "missing"))
for f in search_files:
    print(f"Search index: {f.relative_to(root)} ({f.stat().st_size} bytes)")
for n in notes:
    print("NOTE:", n)
print(f"Errors: {len(errors)}")
for e in errors:
    print("ERROR:", e)
sys.exit(1 if errors else 0)
