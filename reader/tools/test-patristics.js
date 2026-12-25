const assert = require('node:assert/strict');
const api = require('../js/patristics.js');
const catalogue = api.prepare(require('../data/fathers.json'));
const at=(book,chapter,verse)=>api.match(catalogue,book,chapter,verse);
const has=(m,id)=>m.entries.some(e=>e.item.id===id);
assert.ok(has(at('Matthew',5,3),'chrys-poor'));
assert.deepEqual(at('Matthew',5,44).entries.map(e=>e.ref.relation),['direct','related']);
assert.ok(has(at('Luke',18,13),'ammon-merciful'));
assert.ok(has(at('Luke',18,14),'shenouda-prayer'));
assert.ok(has(at('Matthew',28,19),'severus-trinity'));
assert.ok(has(at('Hebrews',11,6),'philoxenus-faith'));
assert.ok(has(at('Psalm',46,10),'arsenius-quiet'));
assert.equal(has(at('John',3,15),'chrys-gods-love'),false);
assert.ok(has(at('John',3,16),'chrys-gods-love'));
assert.deepEqual(at('Unknown book',1,1),{entries:[],readings:[]});
for (const item of catalogue.entries) {
  assert.ok(item.en && item.ar && item.work && item.workAr && item.topic.en && item.topic.ar);
  assert.ok(item.refs.every(ref=>['direct','cites','related'].includes(ref.relation)));
}
for (const [book,chapter,verse] of [['Acts',2,1],['Romans',1,1],['Luke',1,1]]) assert.ok(at(book,chapter,verse).entries.length+at(book,chapter,verse).readings.length>0);
assert.ok(has(at('John',15,4),'malaty-vine'));
assert.ok(has(at('John',15,4),'vid-elijah-union'));
assert.ok(has(at('Romans',8,28),'vid-matthias-romans'));
assert.ok(at('Matthew',5,38).readings.some(x=>x.item.scope==='video'));
assert.ok(at('Genesis',1,1).readings.some(x=>x.item.scope==='citation'));
assert.equal(api.bookResources(catalogue,'Genesis',1).length,2);
assert.equal(api.bookResources(catalogue,'Psalms',75).filter(x=>x.language==='en').length,1);
assert.equal(api.bookResources(catalogue,'Psalms',76).filter(x=>x.language==='en')[0].id,'malaty-en-61');
assert.equal(api.bookResources(catalogue,'John',9).find(x=>x.language==='en').id,'malaty-en-79');
assert.equal(api.bookResources(catalogue,'2 John',1).length,2);
assert.ok(api.bookResources(catalogue,'Tobit',1).some(x=>x.language==='ar'));
assert.ok(!api.bookResources(catalogue,'Unknown book',1).length);
// Exercise rendering and interactions using a minimal in-memory DOM.
class Element {
  constructor(tag) { this.tagName=tag; this.children=[]; this.attributes={};this.value='';this.listeners={};this.open=false; }
  append(...nodes){this.children.push(...nodes);}
  replaceChildren(...nodes){this.children=[...nodes];}
  setAttribute(key,value){this.attributes[key]=value;}
  addEventListener(name,fn){this.listeners[name]=fn;}
}
global.document={createElement:tag=>new Element(tag)};
const all=(el,p)=>[...(p(el)?[el]:[]),...el.children.flatMap(c=>all(c,p))];
const panel=api.versePanel(catalogue,{book:'Matthew',chapter:5,verse:44});
assert.equal(panel.children.length,1);panel.open=true;panel.listeners.toggle();
assert.equal(all(panel,e=>e.className==='fathers-card').length,2);
assert.ok(all(panel,e=>e.className==='fathers-reading').length>0);
const before=panel.children.length;panel.listeners.toggle();assert.equal(panel.children.length,before);
const chapter=api.chapterPanel(catalogue,'Genesis',1,{lang:'ar'});
assert.equal(all(chapter,e=>e.className==='fathers-reading').length,2);
const library=api.renderLibrary(catalogue,{lang:'en'}),input=all(library,e=>e.tagName==='input')[0],tabs=all(library,e=>e.className==='fathers-tabs')[0];
input.value='John 15:4';input.oninput();assert.equal(all(all(library,e=>e.className==='fathers-list')[0],e=>e.className==='fathers-card').length,2);
tabs.children[2].onclick();assert.equal(all(all(library,e=>e.className==='fathers-list')[0],e=>e.className==='fathers-reading').length,2);
input.value='يوحنا ١٥:٤';input.oninput();assert.equal(all(all(library,e=>e.className==='fathers-list')[0],e=>e.className==='fathers-reading').length,2);
delete global.document;
console.log('Patristic catalogue tests passed:',catalogue.entries.length,'teachings,',catalogue.readings.length,'source links');
