// Smoke-test every StatPlots builder against real JSXGraph under jsdom.
const { JSDOM } = require("jsdom");
const dom = new JSDOM(`<!DOCTYPE html><body>${
  ["bar","hist","dot","box","par","stem","b2b","norm","hexp","bexp","eg17","eg18","meanmed"]
    .map(id => `<div id="t-${id}" class="jxgbox" style="width:600px;height:400px"></div>`).join("")
}</body>`, { pretendToBeVisual: true });
dom.window.matchMedia = dom.window.matchMedia || function () {
  return { matches:false, media:'', onchange:null, addListener(){}, removeListener(){},
           addEventListener(){}, removeEventListener(){}, dispatchEvent(){return false;} };
};
// Node >=22 exposes a read-only `navigator`; JSXGraph's SVG renderer reads appVersion.
Object.defineProperty(globalThis, 'navigator', {
  value: { userAgent:'Mozilla/5.0 (X11; Linux) node', appVersion:'5.0 (X11)',
           appName:'Netscape', platform:'Linux', language:'en', vendor:'' },
  configurable:true, writable:true
});
global.matchMedia = dom.window.matchMedia;
global.window = dom.window; global.document = dom.window.document;
global.HTMLElement = dom.window.HTMLElement;
global.Element = dom.window.Element; global.SVGElement = dom.window.SVGElement;
global.getComputedStyle = dom.window.getComputedStyle;
const JXG = require("jsxgraph"); global.JXG = JXG; dom.window.JXG = JXG;
require("./source/external/figures/statplots.js");
global.StatPlots = dom.window.StatPlots || global.StatPlots;
require("./source/external/figures/statplots-interactive.js");
const S = dom.window.StatPlots || global.StatPlots;
const cases = {
  bar: () => S.barChart({id:"t-bar", categories:["Pie","Salad","Sandwich"], values:[13,10,7], yLabel:"Frequency", xLabel:"Lunch choice"}),
  hist: () => S.histogram({id:"t-hist", start:170, width:5, freqs:[4,5,13,9,7,1,2], xLabel:"Height (cm)", yLabel:"Frequency"}),
  dot: () => S.dotPlot({id:"t-dot", data:[6,9,5,8,6,4,6,7,6,5], xLabel:"Hours worked"}),
  box: () => S.boxPlot({id:"t-box", min:48,q1:49.5,med:57,q3:59,max:67, xLabel:"Rainfall (mm)"}),
  par: () => S.parallelBoxplots({id:"t-par", groups:[
      {label:"female",min:52,q1:65,med:72,q3:80,max:95},
      {label:"male",min:50,q1:60,med:65,q3:70,max:85,outliers:[40,120]}], xLabel:"Resting pulse rate"}),
  stem: () => S.stemPlot({id:"t-stem", stems:[{stem:0,leaves:[2,5,7]},{stem:1,leaves:[5,7,8,9,9,9,9]},{stem:2,leaves:[4,4,5,5,7,8,8]}], keyText:"key: 1|5 = 15 marks", title:"Marks"}),
  b2b: () => S.backToBackStem({id:"t-b2b", stems:[{stem:3,left:[8],right:[]},{stem:5,left:[9,4,2],right:[8]},{stem:7,left:[4],right:[1,2,4,4,6,8,9,9]}], leftTitle:"1970", rightTitle:"2010", title:"Male life expectancy (years)"}),
  hexp: () => S.histogramExplorer({id:"t-hexp",
      data:[41.65,34.95,32.80,27.95,32.50,53.99,63.99,17.80,13.50,18.99,42.98,
            38.50,59.95,13.20,18.90,57.15,24.55,21.95,77.60,65.99,14.50],
      xLabel:"Price", minW:5, maxW:20, startW:10, minS:0, maxS:15, startS:10}),
  bexp: () => S.boxplotExplorer({id:"t-bexp",
      data:[2,3,4,9,9,13,19,24,27,35,36,37,40,48,56,59,71,76,86,90,92,97,
            102,102,108,111,146,147,147,166,181,226,264], xLabel:"Number of hours"}),
  eg17: () => { const d=document.createElement('div'); d.id='t-eg17'; d.className='jxgbox'; d.style.cssText='width:600px;height:450px'; document.body.appendChild(d); return S.stemPlot({id:'t-eg17', stems:[{stem:0,leaves:[2,5]},{stem:2,leaves:[1,4,5,8]},{stem:3,leaves:[0,3,4,6]},{stem:4,leaves:[0,1,2,5,7]},{stem:5,leaves:[2,4,5,8]},{stem:6,leaves:[3,5,9,9]}], keyText:'key: 1|2 = 12 years', title:'Age (years)'}); },
  eg18: () => { const d=document.createElement('div'); d.id='t-eg18'; d.className='jxgbox'; d.style.cssText='width:600px;height:450px'; document.body.appendChild(d); return S.stemPlot({id:'t-eg18', stems:[{stem:0,leaves:[5,9]},{stem:2,leaves:[1,3,5,8]},{stem:3,leaves:[0,0,4,9,9]},{stem:4,leaves:[0,4,5,8]},{stem:5,leaves:[3,7]},{stem:6,leaves:[3]}], keyText:'key: 1|2 = 12 years', title:'Age (years)'}); },
  norm: () => S.normalCurve({id:"t-norm", sds:1, pctLabel:"68%"}),
};
let ok=0, fail=0;
for (const [k,fn] of Object.entries(cases)) {
  try { const b = fn(); console.log(`  OK      ${k}  (${Object.keys(b.objects).length} objects)`); ok++; }
  catch(e){ console.log(`  FAILED  ${k}: ${e.message}`); fail++; }
}
console.log(`\n${ok} passed, ${fail} failed`);
process.exit(fail?1:0);
