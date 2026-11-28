// Filter der Waffen- und Roboterseite; Abschnitte ohne Treffer verschwinden.
// Waffen: Suchtext, Kategorie, Familie und Linie, Zähler je Waffenart und Kategorie; Stand in der Adresse (#kat=…&familie=…&linie=…&q=…).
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
 const family=document.querySelector('[data-filter=family]'),line=document.querySelector('[data-filter=line]');
 const chips=[...document.querySelectorAll('[data-cat-chip]')],cards=[...lib.querySelectorAll('.card')];
 const text=new Map(cards.map(c=>[c,(c.textContent+' '+c.closest('details').querySelector('summary').textContent).toLowerCase()]));
 let cat='';
 const visible=el=>[...el.querySelectorAll('.card')].filter(c=>!c.hidden).length;
 function filter(){
   const t=q.value.trim().toLowerCase();
   for(const o of line.querySelectorAll('option[value]:not([value=""])'))o.hidden=!!family.value&&!o.value.startsWith(family.value+'-');
   if(line.selectedOptions[0]&&line.selectedOptions[0].hidden)line.value='';
   for(const c of cards)c.hidden=!((!t||text.get(c).includes(t))&&(!cat||c.dataset.cat===cat)&&(!family.value||c.dataset.family===family.value)&&(!line.value||c.dataset.line===line.value));
   for(const d of lib.querySelectorAll('details.type')){
     const n=visible(d);d.hidden=!n;d.querySelector('summary [data-n]').textContent=n;
     const link=lib.querySelector(`.toc a[href="#${d.id}"]`);if(link){link.parentElement.hidden=!n;link.querySelector('[data-n]').textContent=n;}
   }
   for(const s of lib.querySelectorAll('section.cat')){
     const n=visible(s);s.hidden=!n;s.querySelector('h2 [data-n]').textContent=n;
     s.querySelector('h2 [data-t]').textContent=[...s.querySelectorAll('details.type')].filter(d=>!d.hidden).length;
     const entry=lib.querySelector(`.toc li[data-cat="${s.dataset.cat}"]`);if(entry)entry.hidden=!n;
   }
   const shown=cards.filter(c=>!c.hidden).length;
   document.querySelector('[data-count]').textContent=`${shown} von ${cards.length} Blättern`;
   lib.querySelector('[data-empty]').hidden=!!shown;
   for(const b of chips)b.setAttribute('aria-pressed',String(b.dataset.catChip===cat));
   const state=new URLSearchParams();
   if(cat)state.set('kat',cat);if(family.value)state.set('familie',family.value);if(line.value)state.set('linie',line.value);if(t)state.set('q',t);
   history.replaceState(null,'',state.toString()?'#'+state:location.pathname+location.search);
 }
 const start=new URLSearchParams(location.hash.slice(1));
 if(start.has('kat')||start.has('familie')||start.has('linie')||start.has('q')){
   cat=start.get('kat')||'';family.value=start.get('familie')||'';line.value=start.get('linie')||'';q.value=start.get('q')||'';
 }
 for(const b of chips)b.addEventListener('click',()=>{cat=b.dataset.catChip;filter();});
 q.addEventListener('input',filter);family.addEventListener('change',filter);line.addEventListener('change',filter);
 filter();
})();
