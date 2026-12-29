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
      root.querySelectorAll('.vm-next-reading-status').forEach(el=>el.remove());
      root.querySelector('.nx-more')?.remove();
    }
    attached = list;
    let saved = read(), only = false;
    const rows = [...list.querySelectorAll('li')].filter(li => li.querySelector('a[href]'));
    const pageSize = 8;
    let feed = null, loading = false, exhausted = false;
    const missing = new Set();
    const haystacks = new Map(rows.map(li => [li,norm(li.textContent)]));
    const controls = document.createElement('div');controls.className='vm-next-reading';
    const label=document.createElement('label');label.htmlFor='vm-news-search';label.textContent='Filtrer les titres';
    const input=document.createElement('input'); input.type='search';input.id=label.htmlFor;input.placeholder='Club, joueur, compétition…';
    const button=document.createElement('button');button.type='button';button.setAttribute('aria-pressed','false');
    controls.append(label,input,button);list.before(controls);
    const status=document.createElement('p');status.className='vm-next-reading-status';status.setAttribute('role','status');root.append(status);
    const notice=document.createElement('p');notice.className='vm-next-reading-status';notice.setAttribute('role','status');root.append(notice);
    const more=document.createElement('button');more.type='button';more.className='nx-save nx-more';more.textContent='Voir plus d’actualités football';list.after(more);
    const archive=document.createElement('ul');archive.className='vm-next-archive';archive.hidden=true;root.append(archive);
    function save() {try {localStorage.setItem('vm-next-read',JSON.stringify(saved.slice(0,100)))}catch{}}
    function render() {
      button.textContent='À lire plus tard ('+saved.length+')';button.setAttribute('aria-pressed',String(only));
      list.hidden=only;archive.hidden=!only;archive.replaceChildren();
      more.hidden=only||exhausted;more.style.setProperty('display',more.hidden?'none':'inline-flex','important');more.disabled=loading;
      const q=norm(input.value).trim();let n=0;
      rows.forEach(li=>{const a=li.querySelector('a');li.hidden=!haystacks.get(li).includes(q);if(!li.hidden)n++;const b=li.querySelector('.nx-save');const active=saved.some(x=>x.href===a.getAttribute('href'));b.textContent=active?'✓ Enregistré':'☆ À lire plus tard';b.setAttribute('aria-pressed',String(active));});
      if(only){n=0;saved.forEach(x=>{if(!norm(x.title).includes(q))return;let u;try{u=new URL(x.href,location.href)}catch{return}if(u.origin!==location.origin||!u.pathname.startsWith('/a/'))return;
        const li=document.createElement('li'),a=document.createElement('a'),b=document.createElement('button');a.href=u.href;a.textContent=x.title;b.type='button';b.className='nx-save';b.textContent='Retirer';b.onclick=()=>{saved=saved.filter(y=>y.href!==x.href);save();render();button.focus()};li.append(a,b,shareButton(a));archive.append(li);n++;});}
      status.textContent=n ? (q||only?n+' article'+(n>1?'s':''):'') : only?'Aucun article enregistré pour cette recherche.':'Aucun titre correspondant.';
    }
    function shareButton(a) {
      const b=document.createElement('button');b.type='button';b.className='nx-save';b.textContent='Partager';b.setAttribute('aria-label','Partager : '+a.textContent.trim());
      b.addEventListener('click',async()=>{const url=new URL(a.getAttribute('href'),location.href);if(url.origin!==location.origin||!url.pathname.startsWith('/a/'))return;
        try{if(navigator.share){await navigator.share({title:a.textContent.trim(),url:url.href});notice.textContent='';return;}}catch(e){if(e?.name==='AbortError')return;}
        try{await navigator.clipboard.writeText(url.href);notice.textContent='Lien de l’article copié.';}catch{notice.textContent='Ouvre l’article pour copier son adresse dans le navigateur.';}});
      return b;
    }
    function attachRow(li){const a=li.querySelector('a'),b=document.createElement('button');b.type='button';b.className='nx-save';b.onclick=()=>{const href=a.getAttribute('href');saved=saved.some(x=>x.href===href)?saved.filter(x=>x.href!==href):[{href,title:a.textContent.trim()},...saved].slice(0,100);save();render()};li.append(b,shareButton(a));}
    rows.forEach(attachRow);
    function sourceOf(item){return Array.isArray(item?.sources)&&item.sources.find(x=>{try{const u=new URL(x?.url);return u.protocol==='https:'&&!u.username&&!u.password&&typeof x.nom==='string'&&x.nom.trim()}catch{return false}});}
    function editorial(item){return /^[a-z0-9][a-z0-9-]{1,99}$/i.test(item?.id||'')&&typeof item.titre==='string'&&item.titre.trim()&&typeof item.resume==='string'&&item.resume.trim().length>=60&&typeof item.texte==='string'&&item.texte.trim().length>=180&&!/résumé vm en attente|uniquement sur le titre|flux disponible ne contient/i.test(item.texte+' '+item.resume)&&Number.isFinite(Date.parse(item.publishedAt))&&Date.parse(item.publishedAt)<=Date.now()&&sourceOf(item);}
    more.addEventListener('click',async()=>{
      if(loading||exhausted)return;loading=true;more.disabled=true;more.textContent='Chargement…';notice.textContent='';
      try{if(!feed){const response=await fetch('/articles.json',{cache:'no-store',signal:AbortSignal.timeout(7000)});if(!response.ok)throw Error('articles');const data=await response.json();if(!Array.isArray(data))throw Error('format');feed=data.filter(editorial).sort((a,b)=>Date.parse(b.publishedAt)-Date.parse(a.publishedAt));}
        const existing=new Set(rows.map(li=>new URL(li.querySelector('a').href,location.href).pathname));const next=[];
        const candidates=feed.filter(item=>{const href='/a/'+item.id+'.html';if(existing.has(href)||missing.has(href))return false;existing.add(href);return true;});
        let transient=false, remaining=candidates.length;
        // The feed may outlive individual pages. Never add dead links to the expanded list.
        for(let i=0;i<Math.min(candidates.length,24)&&next.length<pageSize;){
          const batch=candidates.slice(i,i+Math.min(pageSize-next.length,24-i));i+=batch.length;remaining=candidates.length-i;
          const checks=await Promise.all(batch.map(async item=>{const href='/a/'+item.id+'.html';try{
            const r=await fetch(href,{method:'HEAD',cache:'default',signal:AbortSignal.timeout(4500)});
            if(r.status===404||r.status===410){missing.add(href);return false;}
            if(!r.ok){transient=true;return false;}
            const target=new URL(r.url||href,location.href);
            return target.origin===location.origin&&(target.pathname===href||target.pathname===href.slice(0,-5));
          }catch{transient=true;return false;}}));
          batch.forEach((item,index)=>{if(checks[index])next.push(item);});
        }
        const dt=new Intl.DateTimeFormat('fr-FR',{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit',timeZone:'Europe/Paris'});
        for(const item of next){const li=document.createElement('li'),a=document.createElement('a'),meta=document.createElement('small'),summary=document.createElement('span');a.href='/a/'+item.id+'.html';a.textContent=item.titre;Object.assign(a.style,{display:'block',fontWeight:'800',textDecoration:'underline',color:'var(--ink)'});meta.textContent=dt.format(new Date(item.publishedAt))+' · Source : '+sourceOf(item).nom;Object.assign(meta.style,{display:'block',color:'var(--muted)'});summary.textContent=item.resume;Object.assign(summary.style,{display:'block',color:'var(--muted)'});Object.assign(li.style,{borderBottom:'1px solid var(--line)',paddingBottom:'9px'});li.append(a,meta,summary);haystacks.set(li,norm(li.textContent));rows.push(li);attachRow(li);list.append(li);}
        exhausted=!remaining&&!transient;notice.textContent=next.length?next.length+' articles supplémentaires chargés.':transient?'Certaines pages sont temporairement indisponibles. Réessaie ou ouvre la rubrique football.':'Aucun autre article accessible dans ce lot.';
      }catch{notice.textContent='Le fil ne peut pas être actualisé. Le lien vers toutes les actualités reste disponible.';}finally{loading=false;more.textContent='Voir plus d’actualités football';render();}
    });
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
