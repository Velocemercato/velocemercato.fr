import {loadScoreSnapshot,snapshotTime,freshSnapshot} from './vm-scores-source.mjs?v=1';
const $=id=>document.getElementById(id);
const sports={foot:'Football',basket:'NBA',hockey:'NHL',nfl:'NFL'};
const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const read=()=>{try{const a=JSON.parse(localStorage.getItem('vm-center-favorites')||'[]');return new Set(Array.isArray(a)?a:[])}catch{return new Set()}};
let fav=read(),only=false,data=null,busy=false;
const stamp=m=>Date.parse(m.date);
const key=m=>[m.sport||'foot',m.comp,m.dom,m.ext,m.date].map(String).join('|');
const time=t=>Number.isFinite(t)?new Date(t).toLocaleString('fr-FR',{timeZone:'Europe/Paris',dateStyle:'short',timeStyle:'short'}):'Horaire non communiqué';
const live=(m,now)=>freshSnapshot(data,now)&&['IN_PLAY','PAUSED'].includes(m.statut)&&stamp(m)<=now+60000&&stamp(m)>=now-8*3600000;
const upcoming=(m,now)=>['TIMED','SCHEDULED'].includes(m.statut)&&stamp(m)>=now-5*60000&&stamp(m)<=now+48*3600000;
const done=m=>['FINISHED','FT','COMPLETED','AFTER_EXTRA_TIME','AFTER_PENALTIES'].includes(m.statut);
function node(tag,text,cls){const e=document.createElement(tag);if(text!=null)e.textContent=text;if(cls)e.className=cls;return e}
function render(){
  const now=Date.now(),fresh=freshSnapshot(data,now),all=(data?.matchs||[]).filter(m=>m&&m.dom&&m.ext);
  $('nx-live').textContent=fresh?all.filter(m=>live(m,now)).length:'—';
  $('nx-upcoming').textContent=fresh?all.filter(m=>upcoming(m,now)).length:'—';
  $('nx-fav-count').textContent=fav.size;$('nx-fav-only').setAttribute('aria-pressed',String(only));
  $('nx-status').textContent=busy?'Vérification des données en cours…':fresh?'Source vérifiée le '+time(Date.parse(snapshotTime(data))):data?'Données anciennes · dernière vérification '+time(Date.parse(snapshotTime(data)))+' ; aucun direct confirmé.':'Source indisponible. Réessayez ou consultez VM Scores.';
  const q=norm($('nx-q').value),sport=$('nx-sport').value,period=$('nx-period').value;
  const list=all.filter(m=>(!sport||(m.sport||'foot')===sport)&&(!only||fav.has(key(m)))&&(!q||norm([m.dom,m.ext,m.comp].join(' ')).includes(q))&&(period==='all'||period==='live'&&live(m,now)||period==='upcoming'&&upcoming(m,now)||period==='done'&&done(m)));
  list.sort((a,b)=>Number(live(b,now))-Number(live(a,now))||Number(upcoming(b,now))-Number(upcoming(a,now))||(done(a)&&done(b)?stamp(b)-stamp(a):stamp(a)-stamp(b)));
  const out=$('nx-results');out.replaceChildren();
  if(!list.length){out.append(node('p',busy?'Chargement…':only?'Aucun favori dans les rencontres disponibles.':fresh?'Aucune rencontre correspondant à ces filtres.':'Aucune rencontre vérifiable pour le moment.','nx-empty'));return;}
  for(const m of list.slice(0,150)){
    const row=node('article',null,'nx-match'+(live(m,now)?' live':'')),state=live(m,now)?(m.statut==='PAUSED'?'Mi-temps':'En direct vérifié'):done(m)?'Terminé':upcoming(m,now)?'À venir':!fresh&&['IN_PLAY','PAUSED'].includes(m.statut)?'Statut non confirmé':m.statut||'Statut inconnu';
    const meta=node('small',[sports[m.sport||'foot']||m.sport,m.comp,state,time(stamp(m))].filter(Boolean).join(' · '));
    let score=Array.isArray(m.score)&&m.score.length>=2&&m.score.every(x=>x!=null)?m.score.slice(0,2).join(' – '):'–';
    if(['TIMED','SCHEDULED'].includes(m.statut))score='–';
    const b=node('button',fav.has(key(m))?'★':'☆');b.type='button';b.setAttribute('aria-label',(fav.has(key(m))?'Retirer':'Enregistrer')+' '+m.dom+' – '+m.ext);b.setAttribute('aria-pressed',String(fav.has(key(m))));b.onclick=()=>{fav.has(key(m))?fav.delete(key(m)):fav.add(key(m));try{localStorage.setItem('vm-center-favorites',JSON.stringify([...fav]))}catch{};render();const i=[...out.querySelectorAll('button')].find(x=>x.dataset.key===key(m));(i||$('nx-fav-only')).focus()};b.dataset.key=key(m);
    row.append(meta,node('span',m.dom),node('strong',score,'nx-score'),node('span',m.ext,'nx-away'),b);out.append(row);
  }
  if(list.length>150)out.append(node('p','150 premières rencontres affichées. Affinez les filtres pour voir les autres.'));
}
async function refresh(){if(busy)return;busy=true;$('nx-refresh').disabled=true;render();try{data=await loadScoreSnapshot()}catch{data=null}finally{busy=false;$('nx-refresh').disabled=false;render()}}
['nx-sport','nx-period','nx-q'].forEach(id=>$(id).addEventListener(id==='nx-q'?'input':'change',render));
$('nx-fav-only').onclick=()=>{only=!only;render()};$('nx-refresh').onclick=refresh;
refresh();setInterval(()=>{if(!document.hidden)refresh()},120000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)refresh()});
fetch('/studio/diffusions.json',{cache:'no-store',signal:AbortSignal.timeout(6000)}).then(r=>r.ok?r.json():[]).then(a=>{const v=a.filter(x=>x?.plateformes?.youtube?.status==='published').sort((x,y)=>Date.parse(y.date_publication)-Date.parse(x.date_publication))[0];if(!v)return;const u=new URL(v.plateformes.youtube.url);if(u.protocol==='https:'&&['youtube.com','www.youtube.com','youtu.be'].includes(u.hostname)){$('nx-tv').href=u.href;$('nx-tv-title').textContent=v.titre||'Dernier JT VM'}}).catch(()=>{});
