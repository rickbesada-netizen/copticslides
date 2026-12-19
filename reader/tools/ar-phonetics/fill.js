// fill ar_lat (pronunciation) into the reader data from vocalized Arabic
const fs=require('fs'),path=require('path');
const A=require('/home/claude/copticslides/reader/js/ar-phon.js');
const T=require('/home/claude/copticslides/reader/js/translit.js');
const V=JSON.parse(fs.readFileSync('/home/claude/work/ar/vocalized.json','utf8'));
const lat=t=>A.arabicToPhonetic(V[t]||t, w=>T.arabicToLatin(w));
const root='/home/claude/copticslides/reader/data';
let n=0;
function walk(x){
  if(Array.isArray(x)) return x.forEach(walk);
  if(x&&typeof x==='object'){
    if(typeof x.ar==='string' && !('ar_lat' in x) && V[x.ar]!==undefined){ x.ar_lat=lat(x.ar); n++; }
    for(const v of Object.values(x)) walk(v);
  }
}
const files=[];(function ls(d){for(const f of fs.readdirSync(d)){const p=path.join(d,f);if(fs.statSync(p).isDirectory()){if(!/bible-/.test(f))ls(p);}else if(p.endsWith('.json')&&!p.endsWith('/synaxarium.json'))files.push(p);}})(root);
for(const f of files){
  const raw=fs.readFileSync(f,'utf8'); const d=JSON.parse(raw);
  if(f.endsWith('synaxarium-2026.json')){
    for(const day of Object.values(d.days)) for(const s of day.stories){ if(s.ar){ s.ar.tlat=lat(s.ar.title); s.ar.lat=s.ar.paras.map(lat); } }
  } else walk(d);
  const compact=!/\n/.test(raw.slice(0,2000));
  fs.writeFileSync(f, compact?JSON.stringify(d):JSON.stringify(d,null,raw.includes('\n  ')?2:0));
}
console.log('rows',n);
