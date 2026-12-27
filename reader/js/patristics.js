/* Historical patristic study index. The scripture text is never modified. */
(function (root) {
  'use strict';
  const alias = b => String(b || '').trim().toLowerCase().replace(/^psalm$/, 'psalms').replace(/^song of solomon$/, 'song of songs');
  const pos = ([c,v]) => Number(c) * 1000 + Number(v);
  const range = r => r.book + ' ' + r.start.join(':') + (pos(r.start) === pos(r.end) ? '' : '–' + (r.start[0] === r.end[0] ? r.end[1] : r.end.join(':')));
  const normal = s => String(s || '').normalize('NFKD').replace(/[\u0300-\u036f\u064b-\u065f\u0670]/g,'').replace(/[أإآ]/g,'ا').replace(/[٠-٩۰-۹]/g,x=>String(x.charCodeAt(0)%16)).toLowerCase();
  function prepare(data) {
    if (!data || !data.authors || !Array.isArray(data.entries) || !Array.isArray(data.readings)) throw Error('Invalid Fathers catalogue');
    const byBook = new Map(), booksByName = new Map(), resources=data.resources||[], ids = new Set();
    for (const [kind, list] of [['entries',data.entries], ['readings',data.readings]]) {
      for (const item of list) {
        if (ids.has(item.id) || !data.authors[item.author] || !/^https:\/\//.test(item.url) || !Array.isArray(item.refs)) throw Error('Invalid Fathers source: ' + item.id);
        ids.add(item.id);
        for (const r of item.refs) {
          if (!r.book || ![...r.start,...r.end].every(n=>Number.isInteger(n)&&n>0) || pos(r.start)>pos(r.end)) throw Error('Invalid verse range: ' + item.id);
          const b=alias(r.book);
          if (!byBook.has(b)) byBook.set(b,[]);
          byBook.get(b).push({kind,item,ref:r});
        }
      }
    }
    for (const item of resources) {
      if (ids.has(item.id)||!data.authors[item.author]||!/^https:\/\//.test(item.url)||!Array.isArray(item.books)) throw Error('Invalid book resource: '+item.id);
      ids.add(item.id);
      for(const name of item.books) {
        const b=alias(name);if(!booksByName.has(b))booksByName.set(b,[]);booksByName.get(b).push(item);
      }
    }
    return {...data,resources,byBook,booksByName};
  }
  function match(index, book, chapter, verse) {
    const p=pos([chapter,verse]), found={entries:[],readings:[]}, seen=new Set();
    for (const v of index.byBook.get(alias(book))||[]) {
      if (p>=pos(v.ref.start)&&p<=pos(v.ref.end)&&!seen.has(v.item.id)) {seen.add(v.item.id);found[v.kind].push(v);}
    }
    const rank={direct:0,cites:1,related:2};
    found.entries.sort((a,b)=>(rank[a.ref.relation]??3)-(rank[b.ref.relation]??3));
    const used=new Set(found.entries.map(e=>e.item.url));
    found.readings=found.readings.filter(e=>{if(used.has(e.item.url))return false;used.add(e.item.url);return true;});
    return found;
  }
  const make = (tag,cls,txt) => {const x=document.createElement(tag);if(cls)x.className=cls;if(txt!=null)x.textContent=txt;return x;};
  const choose = (lang,en,ar) => lang==='ar'?ar:en;
  const names = {direct:['Commentary on this passage','تفسير هذه الآية'],cites:['Scripture cited or discussed','آية يستشهد بها أو يتناولها النص'],related:['Related teaching · thematic link','تعليم مرتبط بالموضوع · ليس تفسيراً مباشراً']};
  const arBooks={'Matthew':'متى','Mark':'مرقس','Luke':'لوقا','John':'يوحنا','Acts':'أعمال الرسل','Romans':'رومية','1 Corinthians':'كورنثوس الأولى','2 Corinthians':'كورنثوس الثانية','Galatians':'غلاطية','Ephesians':'أفسس','Philippians':'فيلبي','Hebrews':'العبرانيين','James':'يعقوب','Psalms':'المزامير','Proverbs':'الأمثال','Daniel':'دانيال','1 Peter':'بطرس الأولى','1 John':'يوحنا الأولى','1 Thessalonians':'تسالونيكي الأولى','Revelation':'رؤيا يوحنا'};
  const showRange=(r,lang,index)=>lang==='ar'?range(r).replace(r.book,index?.bookNamesAr?.[r.book]||arBooks[r.book]||r.book):range(r);
  const format = (item,lang) => choose(lang,...({video:['Video sermon or Bible study','عظة أو دراسة مرئية'],scribd:['Scribd preview or listing','معاينة أو رابط Scribd'],website:['Website','موقع إلكتروني'],book:['Book or written source','كتاب أو مصدر مكتوب']}[item.media]||['Written source','مصدر مكتوب']));
  const scopeLabel = (item,lang) => choose(lang,...({citation:['Biblical citation in historical edition','استشهاد كتابي في الطبعة التاريخية'],passage:['Commentary range or homily opening','نطاق التفسير أو بداية العظة'],video:['Video passage listed by publisher','مقطع كتابي مذكور في وصف الفيديو']}[item.scope]||['Source','مصدر']));
  function bookResources(index,book,chapter) {
    return (index.booksByName.get(alias(book))||[]).filter(x=>!x.chapters||chapter==null||(chapter>=x.chapters[0]&&chapter<=x.chapters[1]));
  }
  function link(url,txt,external=true) {const a=make('a','fathers-link',txt);a.href=url;if(external){a.target='_blank';a.rel='noopener noreferrer';}return a;}
  function source(index,item,lang) {
    const div=make('div','fathers-source');
    div.append(link(item.url,choose(lang,item.work,item.workAr)),make('small','',format(item,lang)+' · '+item.edition));
    return div;
  }
  function card(index,item,lang,selectedRef,onSave) {
    const a=index.authors[item.author], t=item.topic, article=make('article','fathers-card');
    article.append(make('h3','fathers-topic',choose(lang,t.en,t.ar)),make('div','fathers-author',a.en+' · '+a.ar));
    const status=make('div','fathers-kind',choose(lang,item.kind==='historical'?'Historical public-domain English text · indexed verse':item.kind==='quote'?'Historical quotation · Arabic translation':item.kind==='description'?'Summary of published video description · not a transcript':'Paraphrase of the cited source',item.kind==='historical'?'نص تاريخي بالإنجليزية · مفهرس حسب الآية':item.kind==='quote'?'اقتباس تاريخي · ترجمة عربية':item.kind==='description'?'تلخيص وصف الفيديو المنشور · ليس تفريغاً للعظة':'تلخيص بالمعنى من المصدر المذكور'));
    if(selectedRef&&names[selectedRef.relation])status.append(make('span','fathers-relation',choose(lang,...names[selectedRef.relation])));
    article.append(status);
    const texts=make('div','fathers-texts');
    const en=make(item.kind==='quote'||item.kind==='historical'?'blockquote':'p','fathers-en',item.en);en.lang='en';en.dir='ltr';
    const ar=make(item.kind==='quote'?'blockquote':'p','fathers-ar',item.ar);ar.lang='ar';ar.dir='rtl';
    texts.append(...(lang==='ar'?[...(item.ar?[ar]:[]),en]:[en,...(item.ar?[ar]:[])]));article.append(texts,source(index,item,lang));
    if(onSave)article.append(saveButton(index,item,lang,onSave));
    const refs=make('div','fathers-refs');
    for(const r of item.refs) {
      const a=link('/reader/#/doc/'+encodeURIComponent('bible:'+r.book+':'+r.start[0])+'?v='+r.start[1],showRange(r,lang,index),false);
      a.title=names[r.relation]?choose(lang,...names[r.relation]):'';refs.append(a);
    }
    article.append(refs);
    return article;
  }
  function saveButton(index,item,lang,onSave) {
    const b=make('button','study-button study-source-save',choose(lang,'Save source to my notebook','حفظ المرجع في دفتر الدراسة'));b.type='button';b.onclick=()=>{const ok=onSave(item,index.authors[item.author]?.en||'');b.textContent=ok?choose(lang,'✓ Saved on this device','✓ تم الحفظ على الجهاز'):choose(lang,'Storage unavailable','التخزين غير متاح');};return b;
  }
  function reading(index,item,lang,ref,onSave) {
    const row=make('div','fathers-reading'), a=index.authors[item.author];
    row.append(make('strong','',choose(lang,a.en,a.ar)),make('small','fathers-kind',scopeLabel(item,lang)),source(index,item,lang));
    if(ref)row.append(make('small','fathers-range',showRange(ref,lang,index)));
    else if(item.refs.length) {
      const first=item.refs.slice(0,6).map(r=>showRange(r,lang,index)).join(' · ');
      row.append(make('small','fathers-range',first));
      if(item.refs.length>6){const all=make('details','fathers-allrefs');all.append(make('summary','',choose(lang,'All '+item.refs.length+' references','جميع المراجع ('+item.refs.length+')')),make('p','fathers-range',item.refs.map(r=>showRange(r,lang,index)).join(' · ')));row.append(all);}
    }
    if(onSave)row.append(saveButton(index,item,lang,onSave));
    return row;
  }
  function resourceCard(index,item,lang,onSave) {
    const row=make('div','fathers-reading'), a=index.authors[item.author];
    row.append(make('strong','',choose(lang,a.en,a.ar)),source(index,item,lang));
    if(item.books.length)row.append(make('small','fathers-range',choose(lang,'Whole-book resource · not verse-specific','مرجع للسفر بأكمله · ليس تفسيراً لآية بعينها')+' · '+item.books.map(b=>lang==='ar'?index.bookNamesAr?.[b]||b:b).join(' · ')));
    if(item.language)row.append(make('small','fathers-range',item.language==='ar'?'العربية':'English'));
    if(onSave)row.append(saveButton(index,item,lang,onSave));
    return row;
  }
  function chapterPanel(index,book,chapter,{lang='en',onSave}={}) {
    const resources=bookResources(index,book,chapter).slice().sort((a,b)=>(a.language===lang?-1:0)-(b.language===lang?-1:0));
    if(!resources.length)return null;
    const box=make('details','fathers-verse fathers-chapter');
    box.append(make('summary','',choose(lang,'Further reading: '+book+' '+chapter,'مراجع إضافية: '+(index.bookNamesAr?.[book]||book)+' '+chapter)),make('p','fathers-help',choose(lang,'Full-book commentaries from the Coptic Orthodox tradition. Open the relevant chapter in the source.','تفاسير للسفر من التقليد القبطي الأرثوذكسي. افتح الأصحاح المطلوب في المصدر.')));
    for(const item of resources)box.append(resourceCard(index,item,lang,onSave));
    return box;
  }
  function versePanel(index,ref,{lang='en',onSave}={}) {
    const m=match(index,ref.book,ref.chapter,ref.verse);
    if(!m.entries.length&&!m.readings.length)return null;
    const details=make('details','fathers-verse');
    const sum=make('summary','',choose(lang,'From the Fathers','من أقوال الآباء')+' · '+(m.entries.length+m.readings.length));
    details.append(sum);
    let built=false;
    function populate() {
      if(built||!details.open)return;built=true;
      for(const e of m.entries)details.append(card(index,e.item,lang,e.ref,onSave));
      const groups=[
        ['passage','Historical commentary covering this passage','تفاسير تاريخية تتناول هذا المقطع','These ranges may mark the opening verse of a homily.','قد تشير هذه المراجع إلى الآية التي تبدأ بها العظة.'],
        ['citation','Scripture references in historical works','استشهادات كتابية في مؤلفات تاريخية','References are indexed from the historical English edition; the linked work may cite or allude to this verse rather than explain it directly.','مراجع من الطبعة الإنجليزية التاريخية؛ قد يستشهد النص بالآية دون أن يفسّرها مباشرةً.'],
        ['video','Video sermons and Bible studies','عظات ودراسات كتابية مرئية','The passage is identified in the publisher’s title or description; no full transcript is implied.','المقطع مذكور في عنوان الناشر أو وصفه؛ لا يعني ذلك توفر تفريغ كامل.']
      ];
      for(const [scope,en,ar,helpEn,helpAr] of groups) {
        const matches=m.readings.filter(e=>(e.item.scope||'passage')===scope);if(!matches.length)continue;
        const group=make('div','fathers-readings');group.append(make('h4','',choose(lang,en,ar)),make('p','fathers-help',choose(lang,helpEn,helpAr)));
        for(const e of matches)group.append(reading(index,e.item,lang,e.ref,onSave));details.append(group);
      }
      details.append(link('/reader/#/fathers',choose(lang,'Browse all Fathers’ sayings','تصفّح جميع أقوال الآباء'),false));
    }
    details.addEventListener('toggle',populate);
    return details;
  }
  function renderLibrary(index,{lang='en',onSave}={}) {
    const box=make('section','fathers-library');box.dir=lang==='ar'?'rtl':'ltr';
    const sub=make('p','fathers-help',choose(lang,'Teachings from the Desert Fathers, Church Fathers and modern Oriental Orthodox writers, with links to books, historical commentaries and sermons. The English and Arabic summaries are study aids, not official translations. Video descriptions are not transcripts.','تعاليم من آباء البرية وآباء الكنيسة وكتّاب الكنائس الأرثوذكسية الشرقية، مع روابط إلى الكتب والتفاسير والعظات. الملخصات بالإنجليزية والعربية للمساعدة على الدراسة وليست ترجمات معتمدة. أوصاف الفيديو ليست تفريغاً للعظات.'));
    box.append(sub);
    const today=new Date(), day=Date.UTC(today.getFullYear(),today.getMonth(),today.getDate())/86400000;
    const dailyEntries=index.entries.filter(e=>e.kind!=='historical');const daily=dailyEntries[((day%dailyEntries.length)+dailyEntries.length)%dailyEntries.length]||index.entries[0];
    const dailyBox=make('div','fathers-daily');dailyBox.append(make('h2','',choose(lang,'A saying for today','قول اليوم')),card(index,daily,lang,null,onSave));box.append(dailyBox);
    const controls=make('div','fathers-controls'), q=make('input',''), dropdown=make('select','');
    q.type='search';q.placeholder=choose(lang,'Search sayings, Scripture, topics or authors','ابحث في الأقوال أو الآيات أو المواضيع أو الآباء');q.setAttribute('aria-label',q.placeholder);
    dropdown.setAttribute('aria-label',choose(lang,'Filter by author','تصفية حسب الأب'));
    const all=make('option','',choose(lang,'All authors','جميع الآباء'));all.value='';dropdown.append(all);
    for(const [id,a] of Object.entries(index.authors).sort((a,b)=>choose(lang,a[1].en,a[1].ar).localeCompare(choose(lang,b[1].en,b[1].ar)))) {const o=make('option','',choose(lang,a.en,a.ar));o.value=id;dropdown.append(o);}
    const media=make('select','');media.setAttribute('aria-label',choose(lang,'Filter by source type','تصفية حسب نوع المصدر'));
    for(const [id,en,ar] of [['','All source types','جميع أنواع المصادر'],['book','Books and written sources','كتب ومصادر مكتوبة'],['video','Video sermons','عظات مرئية'],['scribd','Scribd','Scribd'],['website','Websites','مواقع إلكترونية']]){const o=make('option','',choose(lang,en,ar));o.value=id;media.append(o);}
    controls.append(q,dropdown,media);box.append(controls);
    const tabs=make('div','fathers-tabs'), sayings=make('button','',choose(lang,'Sayings and teachings','أقوال وتعاليم')), works=make('button','',choose(lang,'Scripture commentary index','فهرس تفاسير الكتاب المقدس'));
    const vols=make('button','',choose(lang,'Books and full resources','الكتب والمراجع الكاملة'));
    sayings.type=works.type=vols.type='button';tabs.append(sayings,works,vols);box.append(tabs);
    const count=make('p','fathers-help'), list=make('div','fathers-list');box.append(count,list);
    let mode='entries',limit=30;
    function update(reset=true) {
      if(reset)limit=30;
      sayings.setAttribute('aria-pressed',String(mode==='entries'));works.setAttribute('aria-pressed',String(mode==='readings'));vols.setAttribute('aria-pressed',String(mode==='resources'));
      const tokens=normal(q.value).trim().split(/\s+/).filter(Boolean);
      const results=index[mode].filter(x=>{
        if(dropdown.value&&x.author!==dropdown.value)return false;if(media.value&&(x.media||'book')!==media.value)return false;
        const a=index.authors[x.author];
        const hay=normal([a.en,a.ar,x.en,x.ar,x.topic?.en,x.topic?.ar,x.work,x.workAr,x.edition,format(x,lang),...(x.books||[]).flatMap(b=>[b,index.bookNamesAr?.[b]]),...x.refs.flatMap(r=>[range(r),showRange(r,'ar',index)])].join(' '));
        const verse=normal(q.value).trim().match(/^(.+?)\s+(\d+):(\d+)$/);
        if(verse){const b=Object.keys(index.bookNamesAr||{}).find(k=>normal(k)===verse[1]||normal(index.bookNamesAr[k])===verse[1]);if(b){if(mode==='resources')return bookResources(index,b,+verse[2]).includes(x);const n=pos([+verse[2],+verse[3]]);return x.refs.some(r=>alias(r.book)===alias(b)&&n>=pos(r.start)&&n<=pos(r.end));}}
        return tokens.every(t=>hay.includes(t));
      });
      count.textContent=choose(lang,results.length+' '+(mode==='entries'?'teachings':'source links'),results.length+' '+(mode==='entries'?'تعليم':'رابط للمصادر'));
      list.replaceChildren();
      if(mode==='readings')list.append(make('p','fathers-help',choose(lang,'Read historical sources and watch listed sermons at their original publishers. Citations and homily openings are distinguished from direct verse commentary.','اقرأ المصادر التاريخية وشاهد العظات في مواقع ناشريها. الاستشهادات وبدايات العظات تختلف عن التفسير المباشر للآية.')));
      if(mode==='resources')list.append(make('p','fathers-help',choose(lang,'Full books and reading resources remain at their publishers; select the relevant chapter or section.','الكتب والمراجع الكاملة في مواقع ناشريها؛ اختر الأصحاح أو القسم المطلوب.')));
      for(const x of results.slice(0,limit))list.append(mode==='entries'?card(index,x,lang,null,onSave):mode==='resources'?resourceCard(index,x,lang,onSave):reading(index,x,lang,null,onSave));
      if(!results.length)list.append(make('p','fathers-help',choose(lang,'No matching sources yet.','لا توجد مصادر مطابقة حتى الآن.')));
      if(results.length>limit){const more=make('button','fathers-more',choose(lang,'Show more','عرض المزيد'));more.type='button';more.onclick=()=>{limit+=30;update(false);};list.append(more);}
    }
    q.oninput=dropdown.onchange=media.onchange=()=>update();sayings.onclick=()=>{mode='entries';update();};works.onclick=()=>{mode='readings';update();};vols.onclick=()=>{mode='resources';update();};update();
    return box;
  }
  const api={prepare,match,versePanel,renderLibrary,range,chapterPanel,bookResources};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;
  root.Patristics=api;
})(globalThis);
