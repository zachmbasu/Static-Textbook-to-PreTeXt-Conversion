// Numerical check: boxplotExplorer must reproduce the book's split-halves
// quartiles for the Example 25 data (Q1=25.5, M=71, Q3=109.5, fence 235.5).
const { JSDOM } = require("jsdom");
const dom = new JSDOM(`<!DOCTYPE html><body><div id="b" class="jxgbox" style="width:800px;height:500px"></div></body>`, { pretendToBeVisual: true });
dom.window.matchMedia = () => ({matches:false,media:'',onchange:null,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){},dispatchEvent(){return false;}});
Object.defineProperty(globalThis,'navigator',{value:{userAgent:'node',appVersion:'5.0',appName:'Netscape',platform:'Linux',language:'en',vendor:''},configurable:true,writable:true});
global.matchMedia = dom.window.matchMedia;
global.window = dom.window; global.document = dom.window.document;
global.HTMLElement = dom.window.HTMLElement; global.Element = dom.window.Element;
global.SVGElement = dom.window.SVGElement; global.getComputedStyle = dom.window.getComputedStyle;
const JXG = require("jsxgraph"); global.JXG = JXG; dom.window.JXG = JXG;
require("./source/external/figures/statplots.js");
global.StatPlots = dom.window.StatPlots || global.StatPlots;
require("./source/external/figures/statplots-interactive.js");

const data = [2,3,4,9,9,13,19,24,27,35,36,37,40,48,56,59,71,76,86,90,92,97,
              102,102,108,111,146,147,147,166,181,226,264];
const b = global.StatPlots.boxplotExplorer({ id: "b", data, xLabel: "hours" });
const texts = Object.values(b.objects).filter(o => o.elType === 'text')
  .map(t => { try { return typeof t.plaintext === 'string' ? t.plaintext : ''; } catch(e){ return ''; } });
const statline = texts.find(s => /Q1 =/.test(s)) || "";
const fenceline = texts.find(s => /fences/.test(s)) || "";
console.log("readout:", statline);
console.log("readout:", fenceline);
const okQ = /Q1 = 25.5/.test(statline) && /M = 71/.test(statline) && /Q3 = 109.5/.test(statline);
const okF = /235.5/.test(fenceline) && /1 outlier/.test(fenceline) && /264/.test(fenceline);
console.log(okQ ? "OK  quartiles match the book" : "FAIL quartiles");
console.log(okF ? "OK  fence and outlier match the book" : "FAIL fences");
process.exit(okQ && okF ? 0 : 1);
