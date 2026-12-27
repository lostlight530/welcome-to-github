// Offline, dependency-free contract check for the Vite Pages artifact.
// Checks local route resolution and declared link targets; never asserts HTTP reachability.
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { resolve, join, sep } from 'node:path';

const root = process.cwd();
const dist = resolve(root, 'dist');
const base = new URL('https://lostlight530.github.io/welcome-to-github/');
const read = (relative) => readFileSync(resolve(root, relative), 'utf8');
const built = (relative) => readFileSync(join(dist, relative), 'utf8');
const record = { localLinks: 0, localAnchors: 0, localScripts: 0, externalLinks: 0, dynamicExternalSources: 0, network: 'NOT_VERIFIED', failures: [] };

assert(existsSync(dist), 'Build first: npm run build -- --base=/welcome-to-github/');
const paths = ['index.html', 'yearbook/index.html'];
for (const page of paths) {
  const html = built(page);
  const pageURL = new URL(page, base);
  // Both published pages must use only inline or same-site static scripts.
  // Parse a source reference as a URL; substring matches do not establish its origin.
  for (const script of html.matchAll(/<script\b[^>]*?\ssrc\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))/gi)) {
    const raw = script[1] ?? script[2] ?? script[3];
    const target = new URL(raw, pageURL);
    assert(target.protocol === 'https:' && target.origin === base.origin && !target.username && !target.password, 'External script must not load: ' + raw);
    assert(target.pathname.startsWith(base.pathname), 'Script escaped site base: ' + raw);
    const suffix = decodeURIComponent(target.pathname.slice(base.pathname.length));
    const scriptPath = resolve(dist, suffix);
    assert(scriptPath.startsWith(dist + sep), 'Script escaped build directory: ' + raw);
    assert(existsSync(scriptPath) && statSync(scriptPath).isFile(), 'Missing built script: ' + raw);
    record.localScripts++;
  }
  const ids = new Set([...html.matchAll(/\bid=(["'])([^"']+)\1/g)].map(m => m[2]));
  const anchors = [...html.matchAll(/<a\b[^>]*?\bhref=(["'])(.*?)\1/gs)];
  for (const match of anchors) {
    const raw = match[2];
    if (raw.includes('${')) continue; // Dynamic template is checked in the translations module below.
    const target = new URL(raw, pageURL);
    assert(['https:', 'mailto:'].includes(target.protocol), 'Unexpected scheme: ' + raw);
    if (target.origin !== base.origin) {
      record.externalLinks++;
      continue;
    }
    if (page === 'index.html' && raw === 'https://lostlight530.github.io/zero-entropy-lab/#flow') {
      record.externalLinks++;
      continue; // Explicit cross-repository lifecycle presentation, not a portal-local route.
    }
    assert(target.pathname.startsWith(base.pathname), 'Escaped site base: ' + raw);
    const suffix = decodeURIComponent(target.pathname.slice(base.pathname.length));
    const localFile = suffix === '' || suffix.endsWith('/') ? suffix + 'index.html' : suffix;
    assert(existsSync(join(dist, localFile)), 'Missing artifact for ' + page + ' => ' + raw + ' (dist/' + localFile + ')');
    record.localLinks++;
    if (target.hash) {
      const targetIDs = localFile === page ? ids : new Set([...built(localFile).matchAll(/\bid=(["'])([^"']+)\1/g)].map(m => m[2]));
      assert(targetIDs.has(decodeURIComponent(target.hash.slice(1))), 'Missing anchor ' + page + ' => ' + raw);
      record.localAnchors++;
    }
  }
}
const portal = built('index.html');
const yearbook = built('yearbook/index.html');
const readme = read('README.md');
const translations = built('yearbook/src/scripts/translations.js');
const memorial = 'docs/archaeology/legacy_traces/MEMORIAL.md';
assert(existsSync(join(dist, memorial)), 'Missing published Memorial');
assert(yearbook.includes('href="../' + memorial + '"'), 'Yearbook Memorial route mismatch');
assert(yearbook.includes('id="repo-portal-link" href="../"'), 'No explicit yearbook -> portal route');
assert(portal.includes('href="./yearbook/"'), 'No portal -> yearbook route');
assert(portal.includes('id="brain"') && portal.includes('href="#brain"'), 'Missing Brain history entry');
assert(portal.includes('href="https://lostlight530.github.io/zero-entropy-lab/#flow"'), 'Missing exact sibling lifecycle link');
assert(portal.includes('id="mobile-nav"') && portal.includes('href="#stack"'), 'Narrow-screen sections missing');
// The no-JS initial document is Chinese, matching the default navigation and heading.
assert(portal.includes('<html lang="zh-CN">') && portal.includes('<title>lostlight | Agent Systems 研究软件体系</title>'), 'Initial page language and title disagree');
assert(portal.includes('name="description" content="五个独立 Agent 系统研究软件仓库，聚焦证据、契约、状态与可靠性"'), 'Initial document description language disagrees');
const navigationDestinations = (markup) => [...markup.matchAll(/<a\b[^>]*\bhref="([^"]+)"/g)].map(match => match[1]);
const desktopNavigation = portal.match(/<div class="links">(.*?)<\/div>/s)?.[1];
const disclosureNavigation = portal.match(/<div class="mobile-nav-links"[^>]*>(.*?)<\/div>/s)?.[1];
assert(desktopNavigation && disclosureNavigation, 'Missing responsive navigation');
const desktopDestinations = navigationDestinations(desktopNavigation);
assert.equal(new Set(desktopDestinations).size, desktopDestinations.length, 'Duplicate desktop destinations');
assert.deepEqual(desktopDestinations, navigationDestinations(disclosureNavigation), 'Responsive navigation destinations disagree');
assert(yearbook.includes('aria-expanded="false"') && yearbook.includes("setAttribute('aria-expanded', String(menuOpen))"), 'Yearbook mobile menu state not synchronized');
assert(yearbook.includes("setAttribute('aria-expanded', 'false')"), 'Yearbook menu close state missing');
assert(yearbook.includes('translations.js?v=20261112-badges'), 'Legacy translation cache version changed unexpectedly');
assert(yearbook.includes('legacy-css-fallback'), 'Local stylesheet fallback marker missing');
assert(!yearbook.includes('window.tailwind'), 'Yearbook must not use a runtime Tailwind configuration');
assert(yearbook.includes('rel="stylesheet" href="./yearbook.css"'), 'Missing local Yearbook stylesheet link');
const yearbookCSS = built('yearbook/yearbook.css');
assert(yearbookCSS.length > 0, 'Compiled Yearbook stylesheet is empty');
assert.equal(yearbookCSS, read('public/yearbook/yearbook.css'), 'Published Yearbook stylesheet differs from the local build');
for (const selector of ['.hidden', '.glass', '.border-google-blue\\/30', '.border-google-green\\/30', '.md\\:text-4xl', '.md\\:grid-cols-3', '.text-google-blue']) {
  // .glass is an original custom style in the document, not a Tailwind utility.
  assert(selector === '.glass' ? yearbook.includes('.glass {') : yearbookCSS.includes(selector), 'Yearbook style missing: ' + selector);
}
assert(!portal.includes('yearbook.css'), 'Current portal must not load the Yearbook stylesheet');
assert(portal.includes('href="#main"') && portal.includes('id="main"'), 'Portal skip navigation target missing');
assert(portal.includes('text-wrap:balance') && portal.includes('repeat(auto-fit,minmax(min(100%,12rem),1fr))'), 'Portal responsive typography or independent card layout missing');
for (const line of readme.split('\n').filter(line => /Yearbook|年度回顾/.test(line) && /\]\(https:\/\//.test(line))) {
  const markdownLinks = [...line.matchAll(/\]\((https:\/\/[^)\s]+)\)/g)].map(m => new URL(m[1]));
  assert(
    markdownLinks.some(url =>
      url.origin === base.origin &&
      url.pathname === base.pathname + 'yearbook/' &&
      url.search === '' &&
      url.hash === '' &&
      url.username === '' &&
      url.password === ''
    ),
    'README yearbook link must resolve to the exact same-origin yearbook route: ' + line
  );
}
assert(readme.includes('[Current five-core research portal'), 'Current portal entry absent from README');
const sourceURLs = [...translations.matchAll(/\blink:\s*["'](https:\/\/[^"']+)["']/g)].map(m => m[1]);
assert(sourceURLs.length >= 10, 'Expected bilingual public architecture/practice source list');
for (const url of sourceURLs) { assert(new URL(url).protocol === 'https:', 'Unsafe dynamic URL'); }
record.dynamicExternalSources = new Set(sourceURLs).size;
console.log(JSON.stringify({ outcome: 'SOURCE_AND_DIST_ROUTE_PASS', checks: record, caveat: 'External HTTP, real-browser navigation/layout and assistive-technology interactions NOT_VERIFIED' }, null, 2));
