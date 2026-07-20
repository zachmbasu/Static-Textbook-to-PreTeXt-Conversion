#!/usr/bin/env node
/*
 * Headless verifier for a generated JSXGraph figure.
 *
 *   node verify.js path/to/figure.js
 *
 * Renders the .js against a real JSXGraph 1.12.2 instance inside jsdom (no
 * browser needed) and reports: whether the board builds without error, and the
 * final coordinates of every point/glider/intersection it created. Use this to
 * catch the classic conversion bugs before delivering — a wrong intersection
 * branch shows up immediately as a point sitting in the wrong place, and a
 * thrown error means an undefined reference or bad element spec.
 *
 * Version note: the textbook DEPLOYS on JSXGraph 1.8.0 (the version PreTeXt
 * loads), but this verifier intentionally runs on 1.12.2. JSXGraph 1.8.0's
 * default-axis creation throws under jsdom ("Can't create axis with parent
 * types ...") for any axis:true board — a headless-only quirk that does NOT
 * affect real browsers. The elements this skill emits are API-compatible across
 * 1.8–1.12, so a clean 1.12.2 verify implies a clean 1.8.0 deploy. To verify a
 * specific axis:true figure under 1.8.0, temporarily set axis:false first.
 *
 * Compare the printed coordinates against the points in the original tkz figure
 * (you preserved its coordinates, so derived points should match to ~0.01).
 *
 * One-time setup in the working directory:
 *   npm install jsdom jsxgraph@1.12.2
 *
 * Node 22 note: it ships a read-only global `navigator` with no `appVersion`,
 * which JSXGraph's SVG renderer reads — the shim below redefines it.
 */

const path = require('path');
const fs = require('fs');

const target = process.argv[2];
if (!target) { console.error('usage: node verify.js <figure.js>'); process.exit(2); }

const { JSDOM } = require('jsdom');
// Start with an empty body. The figure decides its own board id (this skill uses
// `jsx-<slug>`), so the container is created on demand in the initBoard wrapper
// below to match whatever id the figure asks for.
const dom = new JSDOM(
  '<!DOCTYPE html><body></body>',
  { pretendToBeVisual: true }
);
const win = dom.window;
win.matchMedia = win.matchMedia || function () {
  return { matches: false, media: '', onchange: null,
    addListener() {}, removeListener() {},
    addEventListener() {}, removeEventListener() {}, dispatchEvent() { return false; } };
};
// Node >=22 exposes a read-only `navigator`; JSXGraph's SVG renderer needs appVersion.
Object.defineProperty(globalThis, 'navigator', {
  value: { userAgent: 'Mozilla/5.0 (X11; Linux) node', appVersion: '5.0 (X11)',
           appName: 'Netscape', platform: 'Linux', language: 'en', vendor: '' },
  configurable: true, writable: true
});
global.window = win;
global.document = win.document;
global.matchMedia = win.matchMedia;
global.SVGElement = win.SVGElement;

// Load the SAME production build the browser/CDN uses (distrib/jsxgraphcore.js),
// not the src ESM. The src module exposes only a partial JXG (no JXG.Math.Geometry
// until the renderer initialises), which makes dynamic-text figures throw in
// headless mode. The distrib bundle assigns the complete JXG to window.JXG as soon
// as it sees a browser-like env (jsdom qualifies), giving exact parity with deploy.
const corePath = path.join(process.cwd(), 'node_modules', 'jsxgraph', 'distrib', 'jsxgraphcore.js');
if (!fs.existsSync(corePath)) {
  console.error('Could not find ' + corePath + '\nRun `npm install jsdom jsxgraph@1.12.2` in this directory first.');
  process.exit(2);
}
eval(fs.readFileSync(corePath, 'utf8'));   // webpack UMD sets win.JXG
const JXG = win.JXG;
global.JXG = JXG;

// Capture the board created by initBoard so we can introspect it afterwards.
let captured = null;
const origInit = JXG.JSXGraph.initBoard.bind(JXG.JSXGraph);
JXG.JSXGraph.initBoard = function (box, attrs) {
  attrs = Object.assign({}, attrs);
  attrs.useMathJax = false;            // skip MathJax in headless mode
  // Ensure a container with the requested id exists, whatever the figure named it.
  if (typeof box === 'string' && !win.document.getElementById(box)) {
    const div = win.document.createElement('div');
    div.id = box;
    div.style.width = '800px';
    div.style.height = '500px';
    win.document.body.appendChild(div);
  }
  const b = origInit(box, attrs);
  captured = b;
  return b;
};
JXG.Options.text.useMathJax = false;

let code = fs.readFileSync(path.resolve(target), 'utf8');
code = code.replace(/JXG\.Options\.text\.useMathJax\s*=\s*true\s*;?/g, '');

try {
  eval(code);
} catch (e) {
  console.error('BUILD ERROR — the figure threw while constructing:\n' + e.stack);
  process.exit(1);
}

if (!captured) { console.error('No board was created (no initBoard call found).'); process.exit(1); }

console.log('Board built OK. Points created:');
const objs = captured.objects;
const POINT_CLASS = 1;   // JXG.OBJECT_CLASS_POINT value (not exported by name on the npm build)
const rows = [];
for (const id in objs) {
  const o = objs[id];
  if (o.elementClass === POINT_CLASS && typeof o.X === 'function') {
    rows.push({ name: o.name || id, x: o.X(), y: o.Y() });
  }
}
rows.sort((a, b) => a.name.localeCompare(b.name));
for (const r of rows) {
  console.log('  ' + r.name.padEnd(6) + ' (' + r.x.toFixed(3) + ', ' + r.y.toFixed(3) + ')');
}
if (!rows.length) console.log('  (none — figure may be circles/curves only)');
console.log('\nVerification complete: no runtime errors. Compare coordinates above to the tkz source.');
