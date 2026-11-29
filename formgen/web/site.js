// Filter der Waffen- und Roboterseite; Abschnitte ohne Treffer verschwinden.
// Waffen: Ansicht, Suchtext, Kategorie, Serie und Linie, Zähler je Block und Abschnitt; Stand in der Adresse (#ansicht=…&kat=…&serie=…&linie=…&q=…).
(function(){
 const q=document.querySelector('input[type=search]');
 if(!q)return;
 const lib=document.querySelector('[data-weapons]');
 if(!lib){
   const s=document.querySelector('.tools select');
   function filter(){
     const text=q.value.toLowerCase();
     for(const c of document.querySelectorAll('.card,.robot'))c.hidden=!(c.textContent.toLowerCase().includes(text)&&(!s.value||c.dataset.variant===s.value));
     for(const g of document.querySelectorAll('main>section'))g.hidden=![...g.querySelectorAll('.card,.robot')].some(c=>!c.hidden);
   }
   q.addEventListener('input',filter);s.addEventListener('change',filter);
   return;
 }
 // Waffen: zwei Ansichten (nach Waffenart, nach Serie) teilen dieselben Karten; beim Umschalten wandern sie in die Raster der Ansicht (data-ids).
 const line=document.querySelector('[data-filter=line]'),views=[...lib.querySelectorAll('[data-view]')];
 const catChips=[...document.querySelectorAll('[data-cat-chip]')],familyChips=[...document.querySelectorAll('[data-family-chip]')],viewChips=[...document.querySelectorAll('[data-view-chip]')];
 const text=new Map([...lib.querySelectorAll('.card')].map(c=>[c,(c.textContent+' '+c.dataset.find).toLowerCase()]));
 const byId=new Map([...text.keys()].map(c=>[c.dataset.id,c]));
 let cat='',family='',view='art';
 const visible=el=>[...el.querySelectorAll('.card')].filter(c=>!c.hidden).length;
 function arrange(){
   const target=views.find(v=>v.dataset.view===view);
   for(const g of target.querySelectorAll('.grid[data-ids]'))for(const id of g.dataset.ids.split(' '))if(byId.has(id))g.append(byId.get(id));
 }
 function filter(){
   arrange();
   const t=q.value.trim().toLowerCase();
   for(const o of line.querySelectorAll('option[value]:not([value=""])'))o.hidden=!!family&&!o.value.startsWith(family+'-');
   if(line.selectedOptions[0]&&line.selectedOptions[0].hidden)line.value='';
   for(const [c,s] of text)c.hidden=!((!t||s.includes(t))&&(!cat||c.dataset.cat===cat)&&(!family||c.dataset.family===family)&&(!line.value||c.dataset.line===line.value));
   let shown=0;
   for(const v of views){
     v.hidden=v.dataset.view!==view;
     for(const d of v.querySelectorAll('details.type')){
       const n=visible(d);d.hidden=!n;d.querySelector('summary [data-n]').textContent=n;
       const link=v.querySelector(`.toc a[href="#${d.id}"]`);if(link){link.parentElement.hidden=!n;link.querySelector('[data-n]').textContent=n;}
     }
     for(const s of v.querySelectorAll('section.cat')){
       const n=visible(s);s.hidden=!n;s.querySelector('h2 [data-n]').textContent=n;
       s.querySelector('h2 [data-t]').textContent=[...s.querySelectorAll('details.type')].filter(d=>!d.hidden).length;
       const entry=v.querySelector(`.toc li[data-group="${s.id}"]`);if(entry)entry.hidden=!n;
     }
     const n=visible(v);v.querySelector('[data-empty]').hidden=!!n;
     if(!v.hidden)shown=n;
   }
   document.querySelector('[data-count]').textContent=`${shown} von ${text.size} Blättern`;
   for(const b of catChips)b.setAttribute('aria-pressed',String(b.dataset.catChip===cat));
   for(const b of familyChips)b.setAttribute('aria-pressed',String(b.dataset.familyChip===family));
   for(const b of viewChips)b.setAttribute('aria-pressed',String(b.dataset.viewChip===view));
   const state=new URLSearchParams();
   if(view!=='art')state.set('ansicht',view);if(cat)state.set('kat',cat);if(family)state.set('serie',family);if(line.value)state.set('linie',line.value);if(t)state.set('q',t);
   history.replaceState(null,'',state.toString()?'#'+state:location.pathname+location.search);
 }
 const start=new URLSearchParams(location.hash.slice(1));
 if(['ansicht','kat','serie','linie','q'].some(k=>start.has(k))){
   view=start.get('ansicht')==='serie'?'serie':'art';cat=start.get('kat')||'';family=start.get('serie')||'';line.value=start.get('linie')||'';q.value=start.get('q')||'';
 }
 for(const b of catChips)b.addEventListener('click',()=>{cat=b.dataset.catChip;filter();});
 for(const b of familyChips)b.addEventListener('click',()=>{family=b.dataset.familyChip;filter();});
 for(const b of viewChips)b.addEventListener('click',()=>{view=b.dataset.viewChip;filter();});
 q.addEventListener('input',filter);line.addEventListener('change',filter);
 filter();
})();
