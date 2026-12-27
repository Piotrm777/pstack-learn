#!/usr/bin/env node
// Copies verbatim files from the local MIT-licensed pstack into the site.
// Usage: node scripts/sync-sources.mjs [path-to-pstack]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const map = JSON.parse(fs.readFileSync(path.join(root, 'SITE_MAP.json'), 'utf8'));
const upstream = path.resolve(process.argv[2] || process.env.PSTACK_DIR || map.upstream);

const manifest = JSON.parse(fs.readFileSync(path.join(upstream, 'plugin.json'), 'utf8'));
if (manifest.version !== map.pstackVersion) {
  throw new Error('Expected pstack ' + map.pstackVersion + ', found ' + manifest.version + ' in ' + upstream);
}

function copy(from, to) {
  const src = path.join(upstream, from);
  const dst = path.join(root, to);
  if (!fs.existsSync(src)) throw new Error('Missing upstream file: ' + src);
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  fs.copyFileSync(src, dst);
}

const sources = new Set(map.pages.flatMap(p => p.sources));
for (const s of [...sources].sort()) copy(s, path.join('docs/sources', s));
copy('LICENSE', 'docs/sources/LICENSE');
copy('LICENSE', 'LICENSE-pstack');

// Keep the paths used by the two preview articles.
copy('skills/poteto-mode/playbooks/bug-fix.md', 'docs/sources/bug-fix.md');
copy('skills/principle-fix-root-causes/SKILL.md', 'docs/sources/fix-root-causes.md');

const imageDir = path.join(upstream, 'docs/guide/images');
let images = 0;
if (fs.existsSync(imageDir)) {
  for (const name of fs.readdirSync(imageDir).sort()) {
    if (!/\.(png|jpe?g|webp|svg|gif)$/i.test(name)) continue;
    copy(path.join('docs/guide/images', name), path.join('docs/public/guide-images', name));
    images++;
  }
}

console.log('Synced ' + sources.size + ' source files and ' + images + ' guide images from pstack ' + manifest.version + '.');
