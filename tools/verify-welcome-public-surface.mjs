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

/* Presentation-specific reading controls: verify the built DOM contract and execute
 * its existing selector wiring without evaluating candidate page JavaScript.
 * This is not real-browser rendering or assistive-technology validation. */
const readAttrs = tag => Object.fromEntries([...tag.matchAll(/\s([\w:-]+)(?:="([^"]*)")?(?=\s|\/?>)/g)].map(m => [m[1], m[2] ?? '']));
const readTagged = attr => [...portal.matchAll(/<(?:section|div|button|g|article|a)\b[^>]*>/g)].map(m => readAttrs(m[0])).filter(a => Object.hasOwn(a, attr));
const expected = [
  {prefix:'core-', ids:['core-1','core-2','core-3','core-4','core-5']},
  {prefix:'brain-source-', ids:['brain-source-1','brain-source-2','brain-source-3']},
];
const choices = readTagged('data-pick');
const panels = readTagged('data-panel');
const marks = readTagged('data-mark');
const controlRows = readTagged('data-controls');
assert.equal(readTagged('data-selector').length, 2, 'Expected two independent reading surfaces');
assert.equal(controlRows.length, 2, 'Expected two independent control groups');
assert(controlRows.every(a => Object.hasOwn(a,'hidden') && a.role === 'group'), 'Controls must be hidden until enhancement and keyboard-labelled');
assert.deepEqual(choices.map(a => a['data-pick']), expected.flatMap(g => g.ids));
assert.deepEqual(panels.map(a => a.id), expected.flatMap(g => g.ids));
assert.deepEqual(marks.map(a => a['data-mark']), expected.flatMap(g => g.ids));
assert(choices.every(a => a.type === 'button' && a['aria-controls'] === a['data-pick']), 'A native selector must control its exact panel');
assert(panels.every(a => !Object.hasOwn(a,'hidden')), 'No-JavaScript reading entries must be initially visible');
const ids = [...portal.matchAll(/\sid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(ids.length,new Set(ids).size,'Duplicate portal IDs');
const coreDestinations = ['welcome-to-github','agent-foundations','zero-entropy-lab','Axiom-0','reflective-continuum'];
for (const [i, repo] of coreDestinations.entries()) {
  const panel = portal.match(new RegExp('<article id="core-' + (i+1) + '"[^>]*>[\\s\\S]*?<\\/article>'));
  assert(panel?.[0].includes('href="https://github.com/lostlight530/'+repo+'"'), 'Incorrect independent repository reading link: '+repo);
}
const brainDestinations = [
  'https://github.com/lostlight530/welcome-to-github/tree/b7f69e6a94f99465cec0a47ffce7d90c56d91091/docs/brain',
  'https://github.com/lostlight530/welcome-to-github/tree/26689b59a5112c414844d6ea7314fbeb7b9a2f80/docs/brain',
  'https://github.com/lostlight530/welcome-to-github/blob/main/docs/brain/README.md'
];
for (const [i, url] of brainDestinations.entries()) {
  const panel = portal.match(new RegExp('<a class="row" data-panel id="brain-source-' + (i+1) + '"[^>]*>'));
  assert(panel?.[0].includes('href="'+url+'"'), 'Incorrect Brain reading source: '+url);
}
const bilingualLabels = [...portal.matchAll(/<button\b[^>]*data-pick="[^"]+"[^>]*>([\s\S]*?)<\/button>/g)].map(m=>[...m[1].matchAll(/<span\b[^>]*>/g)].map(x=>readAttrs(x[0])).find(a=>a['data-zh']&&a['data-en']));
assert.equal(bilingualLabels.length,8);
assert(bilingualLabels.every(a=>a?.['data-zh']&&a?.['data-en']),'Each native reading choice needs both visible languages');
const titleLines=[...portal.matchAll(/<span class="hero-title-line"[^>]*data-zh="([^"]+)" data-en="([^"]+)">/g)];
assert.deepEqual(titleLines.map(m=>m[1]),['Agent / Agentic Systems','研究软件体系'],'Portal Chinese heading must preserve its phrase boundaries');
assert.deepEqual(titleLines.map(m=>m[2]),['Research software for','Agent and Agentic Systems'],'Portal English heading must preserve its phrase boundaries');
const publicGuide = read('docs/public-surface/README.md');
for (const doc of [readme, publicGuide]) for (const anchor of ['#system','#brain']) assert(doc.includes(anchor),'Reading navigation must be documented: '+anchor);
assert.equal(yearbook,read('public/yearbook/index.html'),'Vite public Yearbook artifact must preserve its separate source');
// The candidate HTML is input data, never executable code in this gate.
// The maintained portal has exactly one plain inline script. ASCII folding
// finds the fixed tag boundaries case-insensitively without shifting offsets;
// this is a source-shape check, not HTML sanitization or script execution.
function readInlinePortalScript(html){
  const foldedPortal=Array.from(html,c=>c>='A'&&c<='Z'?c.toLowerCase():c).join('');
  const scriptStart=foldedPortal.indexOf('<script>');
  const scriptEnd=foldedPortal.indexOf('</script>',scriptStart+8);
  assert(scriptStart>=0&&scriptEnd>scriptStart,'Missing maintained inline portal code');
  assert.equal(foldedPortal.indexOf('<script'),scriptStart,'Unexpected preceding script tag');
  assert.equal(foldedPortal.indexOf('<script',scriptStart+8),-1,'Unexpected additional script tag');
  assert.equal(foldedPortal.indexOf('</script'),scriptEnd,'Unexpected preceding closing script tag');
  assert.equal(foldedPortal.indexOf('</script',scriptEnd+9),-1,'Unexpected additional closing script tag');
  return html.slice(scriptStart+8,scriptEnd).replace(/\s+/g,'');
}
const inlineScript=readInlinePortalScript(portal);
assert.equal(readInlinePortalScript('<SCRIPT>x</SCRIPT>'),'x','Uppercase script fixture');
assert.equal(readInlinePortalScript('<ScRiPt>x</sCrIpT>'),'x','Mixed-case script fixture');
assert.throws(()=>readInlinePortalScript('<script>x</script><SCRIPT>y</SCRIPT>'),/additional script tag/,'Reject extra uppercase script');
for (const marker of [
  "document.querySelectorAll('[data-selector]')",
  "root.querySelectorAll('[data-pick]')",
  "root.querySelectorAll('[data-mark]')",
  "root.querySelectorAll('[data-panel]')",
  "p.addEventListener('click',function(){select(p.getAttribute('data-pick'))})",
  "m.addEventListener('click',function(){select(m.getAttribute('data-mark'))})",
  "p.setAttribute('aria-pressed',String(p.getAttribute('data-pick')===id))",
  "m.toggleAttribute('data-active',m.getAttribute('data-mark')===id)",
  "panel.hidden=panel.id!==id",
  "select(picks[0].getAttribute('data-pick'));controls.hidden=false",
  'document.documentElement.lang=lang==="zh"?"zh-CN":"en"',
  'node.textContent=node.getAttribute("data-"+lang)',
  'button.addEventListener("click",function(){lang=lang==="zh"?"en":"zh";applyLanguage()})'
]) assert(inlineScript.includes(marker),'Public reading handler contract missing: '+marker);
record.readingControls=choices.length;
record.readingMarks=marks.length;
record.readingPanels=panels.length;
record.bilingualReadingLabels=bilingualLabels.length;
record.readingHandlerMarkers=13;
console.log(JSON.stringify({ outcome: 'SOURCE_AND_DIST_ROUTE_PASS', checks: record, caveat: 'External HTTP, real-browser navigation/layout and assistive-technology interactions NOT_VERIFIED' }, null, 2));
