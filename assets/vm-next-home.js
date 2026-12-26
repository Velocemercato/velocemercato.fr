(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const norm = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  const read = () => {try {return JSON.parse(localStorage.getItem('vm-next-read') || '[]').filter(x => x && typeof x.href === 'string' && typeof x.title === 'string')}catch{return []}};
  let attached = null;
  function setupReader() {
    const root = document.querySelector('[data-vm-reader]') || $('actualites-du-jour') || $('feed-title');
    const list = root?.querySelector('ul:not(.vm-next-archive)');
    if (!list || list === attached || !list.querySelector('li > a[href]')) return;
    if (attached && root.querySelector('.vm-next-reading')) {
      root.querySelector('.vm-next-reading')?.remove();
      root.querySelector('.vm-next-reading-status')?.remove();
      root.querySelector('.vm-next-archive')?.remove();
    }
    attached = list;
    let saved = read(), only = false;
    const rows = [...list.querySelectorAll('li')].filter(li => li.querySelector('a[href]'));
    const haystacks = new Map(rows.map(li => [li,norm(li.textContent)]));
    const controls = document.createElement('div');controls.className='vm-next-reading';
    const label=document.createElement('label');label.htmlFor='vm-news-search';label.textContent='Filtrer les titres';
    const input=document.createElement('input'); input.type='search';input.id=label.htmlFor;input.placeholder='Club, joueur, compétition…';
    const button=document.createElement('button');button.type='button';button.setAttribute('aria-pressed','false');
    controls.append(label,input,button);list.before(controls);
    const status=document.createElement('p');status.className='vm-next-reading-status';status.setAttribute('role','status');root.append(status);
    const archive=document.createElement('ul');archive.className='vm-next-archive';archive.hidden=true;root.append(archive);
    function save() {try {localStorage.setItem('vm-next-read',JSON.stringify(saved.slice(0,100)))}catch{}}
    function render() {
      button.textContent='À lire plus tard ('+saved.length+')';button.setAttribute('aria-pressed',String(only));
      list.hidden=only;archive.hidden=!only;archive.replaceChildren();
      const q=norm(input.value).trim();let n=0;
      rows.forEach(li=>{const a=li.querySelector('a');li.hidden=!haystacks.get(li).includes(q);if(!li.hidden)n++;const b=li.querySelector('.nx-save');const active=saved.some(x=>x.href===a.getAttribute('href'));b.textContent=active?'✓ Enregistré':'☆ À lire plus tard';b.setAttribute('aria-pressed',String(active));});
      if(only){n=0;saved.forEach(x=>{if(!norm(x.title).includes(q))return;let u;try{u=new URL(x.href,location.href)}catch{return}if(u.origin!==location.origin||!u.pathname.startsWith('/a/'))return;
        const li=document.createElement('li'),a=document.createElement('a'),b=document.createElement('button');a.href=u.href;a.textContent=x.title;b.type='button';b.className='nx-save';b.textContent='Retirer';b.onclick=()=>{saved=saved.filter(y=>y.href!==x.href);save();render();button.focus()};li.append(a,b);archive.append(li);n++;});}
      status.textContent=n ? (q||only?n+' article'+(n>1?'s':''):'') : only?'Aucun article enregistré pour cette recherche.':'Aucun titre correspondant.';
    }
    rows.forEach(li=>{const a=li.querySelector('a'),b=document.createElement('button');b.type='button';b.className='nx-save';b.onclick=()=>{const href=a.getAttribute('href');saved=saved.some(x=>x.href===href)?saved.filter(x=>x.href!==href):[{href,title:a.textContent.trim()},...saved];save();render()};li.append(b);});
    input.addEventListener('input',render);button.addEventListener('click',()=>{only=!only;render()});render();
  }
  setupReader();
  // Le fil peut être hydraté ou remplacé après le chargement du script.
  const host = document.querySelector('.vm-news');
  if (host) new MutationObserver(setupReader).observe(host,{childList:true,subtree:true});
  async function latest(){
    try{const res=await fetch('/studio/diffusions.json',{cache:'no-store',signal:AbortSignal.timeout(6000)});if(!res.ok)return;const data=await res.json();
      const item=data.filter(x=>x?.plateformes?.youtube?.status==='published'&&x.plateformes.youtube.url).sort((a,b)=>Date.parse(b.date_publication)-Date.parse(a.date_publication))[0];if(!item)return;
      const u=new URL(item.plateformes.youtube.url);if(u.protocol!=='https:'||!['www.youtube.com','youtube.com','youtu.be'].includes(u.hostname))return;
      $('nx-edition-title').textContent=item.titre||'Dernier JT VM';const d=new Date(item.date_publication);$('nx-edition-time').textContent=Number.isFinite(d.getTime())?'Publié le '+d.toLocaleString('fr-FR',{timeZone:'Europe/Paris',dateStyle:'medium',timeStyle:'short'}):'Édition disponible';
      $('nx-edition-link').href=u.href;$('nx-edition-link').textContent='Regarder sur YouTube →';
    }catch{}
  }
  latest();
})();
