#!/usr/bin/env node
// Assembles bilingual pages from content/<id>.md and the synced upstream files.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const map = JSON.parse(fs.readFileSync(path.join(root, 'SITE_MAP.json'), 'utf8'));
const contentDir = path.join(root, 'content');
const GH = 'https://github.com/cursor/plugins/blob/main/pstack/';
const GHT = 'https://github.com/cursor/plugins/tree/main/pstack/';
const T = String.fromCharCode(96);

const byId = new Map(map.pages.map(p => [p.id, p]));
const bySource = new Map();
for (const p of map.pages) {
  p.sources.forEach((s, i) => { if (!bySource.has(s)) bySource.set(s, { p, i }); });
}

function walk(d) {
  if (!fs.existsSync(d)) return [];
  return fs.readdirSync(d, { withFileTypes: true }).flatMap(e =>
    e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
}
const contents = new Map();
for (const f of walk(contentDir)) {
  if (!f.endsWith('.md')) continue;
  const id = path.relative(contentDir, f).replace(/\.md$/, '');
  if (!byId.has(id)) throw new Error('Content has no SITE_MAP entry: ' + id);
  contents.set(id, f);
}

function exists(p) {
  return contents.has(p.id) || fs.existsSync(path.join(root, p.pl));
}
function url(p, lang) {
  let s = p.id === 'home' ? '/' : '/' + p.id;
  s = s.replace(/\/index$/, '/');
  return (lang === 'en' ? '/en' : '') + s;
}
function anchor(s) {
  return 'source-' + path.basename(s).replace(/\.[^.]+$/, '').toLowerCase().replace(/[^a-z0-9]+/g, '-');
}

function resolveLink(target, source, lang) {
  if (/^(https?:|mailto:|#)/.test(target)) return target;
  if (target.startsWith('site:')) {
    const [id, hash] = target.slice(5).split('#');
    const p = byId.get(id);
    if (!p) throw new Error('Unknown site link: ' + target);
    if (!exists(p)) throw new Error('Link to unbuilt page: ' + target);
    return url(p, lang) + (hash ? '#' + hash : '');
  }
  if (target.startsWith('/')) return target;
  if (!source) return target;
  const [raw, hash] = target.split('#');
  let resolved = path.posix.normalize(path.posix.join(path.posix.dirname(source), raw));
  if (resolved.endsWith('/')) resolved = resolved.slice(0, -1);
  const hit = bySource.get(resolved);
  if (hit && exists(hit.p)) {
    return url(hit.p, lang) + (hit.i > 0 ? '#' + anchor(resolved) : (hash ? '#' + hash : ''));
  }
  const abs = path.join(map.upstream, resolved);
  if (fs.existsSync(abs) && fs.statSync(abs).isDirectory()) {
    if (resolved === 'skills/poteto-mode/playbooks' && byId.has('playbooks/index')) return url(byId.get('playbooks/index'), lang);
    const idx = bySource.get(resolved + '/README.md');
    if (idx && exists(idx.p)) return url(idx.p, lang);
    return GHT + resolved;
  }
  if (fs.existsSync(abs)) return GH + resolved + (hash ? '#' + hash : '');
  throw new Error('Unresolved link ' + target + ' in ' + source);
}

function fenceTracker() {
  let fence = null;
  return line => {
    const fm = line.match(/^\s*(`{3,}|~{3,})/);
    if (fm) {
      if (!fence) { fence = fm[1][0]; return true; }
      if (fm[1][0] === fence) { fence = null; return true; }
    }
    return !!fence;
  };
}

function processText(text, source, lang) {
  const inFence = fenceTracker();
  return text.split('\n').map(line => {
    if (inFence(line)) return line;
    const saved = [];
    const keep = s => { saved.push(s); return '\u0001' + (saved.length - 1) + '\u0001'; };

    let s = line.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, (all, alt, target) => {
      const m = target.match(/(?:^|\/)images\/([^/]+)$/);
      if (m) return keep('![' + alt + '](' + (process.env.SITE_BASE || '/') + 'guide-images/' + m[1] + ')');
      return keep(all);
    });
    s = s.replace(/\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)/g, (all, label, target) => {
      const resolved = resolveLink(target, source, lang);
      return keep('[' + label + '](' + resolved + ')');
    });
    s = s.replace(/(`+)(.+?)\1/g, all => keep(all));
    s = s.replace(/<\/?(?:details|summary|br|FlowDiagram|ArchitectureDiagram|LifecycleDiagram|GuideBox|SourceDoc|CatalogGrid|SectionHero)\b[^>]*>/g, all => keep(all));
    if (!source) s = s.replace(/<\/?(?:div|span|a|h3|p|code|strong)\b[^>]*>/g, all => keep(all));
    s = s.replace(/</g, '&lt;').replace(/\{\{/g, '&#123;&#123;');
    for (let n = 0; n < 3; n++) s = s.replace(/\u0001(\d+)\u0001/g, (_, i) => saved[Number(i)]);
    return s;
  }).join('\n');
}

function splitFrontmatter(t) {
  const m = t.match(/^---\n([\s\S]*?)\n---\n/);
  if (!m) return { fm: null, body: t };
  return { fm: m[1], body: t.slice(m[0].length) };
}

function normalizeHeadings(body) {
  const inFence = fenceTracker();
  let dropped = false;
  const out = [];
  for (const line of body.split('\n')) {
    if (!inFence(line)) {
      const h = line.match(/^(#{1,6})\s+(.*)$/);
      if (h) {
        if (!dropped && h[1].length === 1) { dropped = true; continue; }
        out.push('#'.repeat(Math.min(6, h[1].length + 1)) + ' ' + h[2]);
        continue;
      }
    }
    out.push(line);
  }
  return out.join('\n').trim();
}


function headings(text) {
  const inFence = fenceTracker();
  const result = [];
  text.split('\n').forEach((line, index) => {
    if (!inFence(line)) {
      const m = line.match(/^(#{1,6})\s+(.*)$/);
      if (m) result.push({ index, level: m[1].length, text: m[2] });
    }
  });
  return result;
}

function slug(text) {
  return text
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/\x60/g, '')
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^\w\s-]/g, '')
    .trim()
    .replace(/\s+/g, '-');
}

function addAnchors(translated, raw, source, used) {
  const { body } = splitFrontmatter(raw);
  let original = headings(body);
  if (original.length && original[0].level === 1) original = original.slice(1);
  const target = headings(translated);
  if (original.length !== target.length) {
    console.warn('Heading count differs in ' + source + ': ' + original.length + ' original, ' + target.length + ' translated');
    return translated;
  }
  const lines = translated.split('\n');
  target.forEach((h, i) => {
    const base = slug(original[i].text);
    const count = used.get(base) || 0;
    used.set(base, count + 1);
    lines[h.index] = lines[h.index] + ' {#' + base + (count ? '-' + count : '') + '}';
  });
  return lines.join('\n');
}

function parse(file) {
  const t = fs.readFileSync(file, 'utf8');
  const parts = {};
  let cur = null;
  for (const line of t.split('\n')) {
    const m = line.match(/^@@([a-z0-9-]+)\s*$/);
    if (m) { cur = m[1]; parts[cur] = []; continue; }
    if (cur) parts[cur].push(line);
    else if (line.trim()) throw new Error('Text before first section in ' + file);
  }
  return Object.fromEntries(Object.entries(parts).map(([k, v]) => [k, v.join('\n').trim()]));
}

function snippet(s, en) {
  const ext = path.extname(s).slice(1);
  const lang = ext === 'md' ? 'md' : ext === 'yaml' ? 'yaml' : 'text';
  const label = en ? 'Raw source file — pstack 0.15.51' : 'Oryginał angielski — pstack 0.15.51';
  return [
    '<details class="source-doc">',
    '<summary><span>' + label + '</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>',
    '',
    '<div class="source-doc__path">' + s + '</div>',
    '',
    '<<< @/sources/' + s + ' {' + lang + '}',
    '',
    '</details>'
  ].join('\n');
}

let count = 0;
for (const [id, file] of contents) {
  const p = byId.get(id);
  const c = parse(file);
  for (const lang of ['pl', 'en']) {
    const en = lang === 'en';
    const title = p.title[lang].split(T).join('');
    const guide = c[lang + '-guide'];
    if (!guide) throw new Error('Missing ' + lang + ' guide: ' + id);
    const batch2 = p.section === 'playbooks' || p.section === 'principles' || p.section === 'skills';
    const kindPl = p.section === 'playbooks' ? 'Playbook' : p.section === 'skills' ? 'Skill narzędziowy' : 'Zasada';
    const kindEn = p.section === 'playbooks' ? 'playbook' : p.section === 'skills' ? 'tool skill' : 'principle';
    let defaultDesc = title;
    if (batch2 && p.sources.length) {
      defaultDesc = en
        ? 'The ' + p.title.en + ' ' + kindEn + ' from pstack ' + map.pstackVersion + ' — a short guide and the original documentation.'
        : kindPl + ' ' + p.title.en + ' z pstack ' + map.pstackVersion + ' — omówienie, pełne tłumaczenie i angielski oryginał.';
    }
    let out = '---\ntitle: ' + JSON.stringify(title) + '\ndescription: ' + JSON.stringify(c[lang + '-desc'] || defaultDesc) + '\n---\n\n';
    out += '# ' + p.title[lang] + '\n\n';
    if (batch2) {
      const label = p.section === 'playbooks' ? 'Playbook' : p.section === 'skills' ? (en ? 'Tool skill' : 'Skill narzędziowy') : (en ? 'Principle' : 'Zasada');
      const ident = p.section === 'playbooks' || p.section === 'skills' ? path.posix.basename(p.id) : 'principle-' + path.posix.basename(p.id);
      if (p.sources.length) out += '<span class="doc-tag">' + label + ' · <code>' + ident + '</code></span>\n\n';
      else out += '<span class="doc-tag">' + p.title[lang] + ' · pstack ' + map.pstackVersion + '</span>\n\n';
    }
    out += '<GuideBox>\n\n' + processText(guide, null, lang) + '\n\n</GuideBox>\n\n';

    const pageAnchors = new Map();
    if (p.sources.length === 0) {
      if (!c[lang]) throw new Error('Missing ' + lang + ' body: ' + id);
      out += processText(c[lang], null, lang) + '\n';
    } else {
      out += '## ' + (en ? 'Original documentation' : 'Tłumaczenie') + '\n\n';
      p.sources.forEach((s, i) => {
        const raw = fs.readFileSync(path.join(root, 'docs/sources', s), 'utf8');
        if (i > 0) {
          out += '## ' + (en ? 'Additional file: ' : 'Dodatkowy plik: ') + T + path.posix.basename(s) + T + ' {#' + anchor(s) + '}\n\n';
        }
        if (en) {
          if (s.endsWith('.yaml')) {
            out += T.repeat(3) + 'yaml\n' + raw.trimEnd() + '\n' + T.repeat(3) + '\n\n';
          } else {
            const { fm, body } = splitFrontmatter(raw);
            if (fm) {
              const d = fm.match(/^description:\s*(.*)$/m);
              if (d) {
                let desc = d[1].trim();
                if (/^[>|][+-]?$/.test(desc)) {
                  const rest = fm.slice(fm.indexOf(d[0]) + d[0].length).split('\n').slice(1);
                  const continuation = [];
                  for (const line of rest) {
                    if (!/^\s+\S/.test(line)) break;
                    continuation.push(line.trim());
                  }
                  desc = continuation.join(' ');
                }
                if (desc.startsWith('"') && desc.endsWith('"')) desc = desc.slice(1, -1);
                out += '**Description:** ' + processText(desc, s, lang) + '\n\n';
              }
            }
            let b = p.section === 'playbooks' ? body.trim() : normalizeHeadings(body);
            let n = 0;
            b = b.replace(/^`{3}mermaid\n[\s\S]*?^`{3}\s*$/gm, () => {
              const key = 'diagram-' + (++n);
              if (!c[key]) throw new Error('Missing ' + key + ' for ' + id);
              return c[key];
            });
            out += processText(b, s, lang) + '\n\n';
          }
        } else {
          const key = i === 0 ? 'pl' : 'pl-' + (i + 1);
          if (!c[key]) throw new Error('Missing ' + key + ' translation: ' + id);
          const blocks = raw.match(/^\x60{3}[^\n]*\n[\s\S]*?^\x60{3}[ \t]*$/gm) || [];
          const translated = c[key].replace(/^\[\[copy-code-(\d+)\]\]$/gm, (_, n) => {
            const block = blocks[Number(n) - 1];
            if (!block) throw new Error('Missing code block ' + n + ' in ' + s);
            return block;
          });
          if (p.section === 'principles') {
            // The Polish principle template adds a description heading and keeps the original title.
            const hs = headings(translated);
            const lines = translated.split('\n');
            const originalTitle = headings(splitFrontmatter(raw).body)[0];
            if (hs.length !== 2 || !originalTitle) throw new Error('Unexpected principle headings in ' + id);
            lines[hs[0].index] += ' {#description}';
            lines[hs[1].index] += ' {#' + slug(originalTitle.text) + '}';
            out += processText(lines.join('\n'), s, lang) + '\n\n';
          } else {
            out += processText(addAnchors(translated, raw, s, pageAnchors), s, lang) + '\n\n';
          }
        }
      });
      out += '## ' + (en ? 'Raw source' : 'Oryginał') + '\n\n';
      for (const s of p.sources) out += snippet(s, en) + '\n\n';
      if (c[lang + '-after']) out += processText(c[lang + '-after'], null, lang) + '\n';
    }
    const dest = path.join(root, p[lang]);
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.writeFileSync(dest, out.trimEnd() + '\n');
    count++;
  }
}
console.log('Assembled ' + count + ' localized pages.');
