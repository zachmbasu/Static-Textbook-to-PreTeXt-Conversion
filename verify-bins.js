const { JSDOM } = require("jsdom");
const dom = new JSDOM(`<!DOCTYPE html><body><div id="h" class="jxgbox" style="width:800px;height:500px"></div></body>`, { pretendToBeVisual: true });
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
const S = global.StatPlots;

// Exercise 2C Q8: 21 textbook prices, width 10, starting point 10.
const data=[41.65,34.95,32.80,27.95,32.50,53.99,63.99,17.80,13.50,18.99,42.98,
            38.50,59.95,13.20,18.90,57.15,24.55,21.95,77.60,65.99,14.50];
const b = S.histogramExplorer({id:"h", data, xLabel:"Price",
  minW:5,maxW:20,startW:10,minS:0,maxS:15,startS:10});

// expected counts for bins [10,20),[20,30),[30,40),[40,50),[50,60),[60,70),[70,80)
const exp=[];
for(let k=0;k<7;k++){const a=10+k*10;exp.push(data.filter(v=>v>=a&&v<a+10).length);}
console.log("expected bin counts (start 10, width 10):", exp.join(","));
console.log("total binned:", exp.reduce((a,c)=>a+c,0), "of", data.length);

// read the live readout texts back out of the board
const texts = Object.values(b.objects).filter(o=>o.elType==='text');
const readouts = texts.map(t=>{ try{ return typeof t.plaintext==='string'?t.plaintext:String(t.Value?t.Value():''); }catch(e){ return ''; } })
  .filter(s=>/Modal interval|values in/.test(s));
readouts.forEach(r=>console.log("readout:", r));
const third = exp[2];
console.log(third===Math.max(...exp) ? "OK  modal interval is the third (30 to <40)" : "check modal");
