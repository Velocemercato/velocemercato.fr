/* Bandeau défilant « En direct + à venir dans les 12 h ».
   Données : branche scores-live (aucun redéploiement du site), repli sur /scores.json. */
(function () {
  'use strict';
  var scoreSource = import('/assets/vm-scores-source.mjs?v=1');
  var LIVE = { IN_PLAY: 1, PAUSED: 1 };
  var SOON = { TIMED: 1, SCHEDULED: 1 };
  var host = document.getElementById('vm-live-ticker');
  if (!host) return;
  // Bandeau stable : les rencontres se parcourent au doigt, au clavier ou avec les flèches.
  var style = document.createElement('style'); style.id = 'vlt-lecture-css';
  style.textContent = [
    '#vm-live-ticker:not([hidden]){padding:6px 12px;gap:8px;min-height:48px;box-sizing:border-box;overflow:visible}',
    '#vm-live-ticker .vlt-view{overflow-x:auto;overflow-y:hidden;scrollbar-width:thin;scroll-snap-type:x proximity;min-width:0;overscroll-behavior-x:contain}',
    '#vm-live-ticker .vlt-rail{animation:none!important;transform:none!important}',
    '#vm-live-ticker .vlt-track{gap:8px;padding:2px 0}',
    '#vm-live-ticker .vlt-item{min-height:36px;padding:4px 10px;box-sizing:border-box;border:1px solid #2d3b53;border-radius:8px;background:#141e31;scroll-snap-align:start}',
    '#vm-live-ticker .vlt-match{font-size:13px;font-weight:750}',
    '#vm-live-ticker .vlt-title{padding:8px;white-space:nowrap}',
    '#vm-live-ticker .vlt-controls{display:flex;gap:4px;flex:none}',
    '#vm-live-ticker .vlt-arrow,#vm-live-ticker .vlt-cfg{min-width:38px;min-height:36px;box-sizing:border-box;border:1px solid #3e4d67;background:#182337;color:#fff;border-radius:8px;font:700 14px system-ui;cursor:pointer;margin:0}',
    '#vm-live-ticker .vlt-arrow:disabled{opacity:.42;cursor:default}',
    '#vm-live-ticker .vlt-status{flex:none;color:#b8c5d9;font:600 10px/1.3 system-ui;white-space:nowrap}',
    '#vm-live-ticker a:focus-visible,#vm-live-ticker button:focus-visible,#vm-live-ticker .vlt-view:focus-visible{outline:2px solid #f4cf55;outline-offset:2px}',
    '@media(max-width:700px){#vm-live-ticker:not([hidden]){flex-wrap:wrap;gap:5px;padding:7px 10px}#vm-live-ticker .vlt-title{order:0}#vm-live-ticker .vlt-status{order:1;flex:1;white-space:normal}#vm-live-ticker .vlt-controls{order:2}#vm-live-ticker .vlt-cfg{order:3}#vm-live-ticker .vlt-view{order:4;flex:0 0 100%}#vm-live-ticker .vlt-arrow,#vm-live-ticker .vlt-cfg{min-height:44px;min-width:40px}}'
  ].join('');
  document.head.appendChild(style);
  // Choix du visiteur (mémorisé sur cet appareil) : quels sports défilent dans le bandeau.
  var SPORTS = { foot: '⚽ Foot', basket: '🏀 NBA', nfl: '🏈 NFL', hockey: '🏒 NHL' };
  var PREF = 'vm-bandeau-sports';
  function choix() {
    try { var v = JSON.parse(localStorage.getItem(PREF) || 'null'); if (v && typeof v === 'object') return v; } catch (e) {}
    return { foot: true, basket: true, nfl: true, hockey: true };
  }
  var dernier = null, controle = NaN, frais = false;
  function panneau() {
    var old = document.getElementById('vlt-panel'); if (old) { old.remove(); return; }
    var c = choix(), p = el('div'); p.id = 'vlt-panel'; p.setAttribute('role', 'dialog'); p.setAttribute('aria-label', 'Choisir les sports du bandeau');
    p.appendChild(el('b', null, 'Mon bandeau :'));
    Object.keys(SPORTS).forEach(function (k) {
      var l = el('label'), i = el('input'); i.type = 'checkbox'; i.checked = c[k] !== false;
      i.onchange = function () { var x = choix(); x[k] = i.checked; try { localStorage.setItem(PREF, JSON.stringify(x)); } catch (e) {} rendre(dernier, controle, frais); };
      l.appendChild(i); l.appendChild(document.createTextNode(SPORTS[k])); p.appendChild(l);
    });
    var ok = el('button', null, 'OK'); ok.type = 'button'; ok.onclick = function () { p.remove(); }; p.appendChild(ok);
    document.body.appendChild(p);
  }

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function heure(iso) {
    try { return new Date(iso).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Paris' }); } catch (e) { return ''; }
  }
  function rendre(data, checked, fresh) {
    dernier = data;controle = checked;frais = fresh;
    var c = choix();
    var tous = (data && Array.isArray(data.matchs)) ? data.matchs : [];
    var rows = tous.filter(function (m) { return c[m.sport || 'foot'] !== false; });
    var now = Date.now(), lim = now + 12 * 3600 * 1000;
    var stamp=Number.isFinite(checked)?new Date(checked).toISOString():null;
    function verifiedLive(m){var start=Date.parse(m.date);return fresh&&LIVE[m.statut]&&Number.isFinite(start)&&start<=now+60000&&now-start<=8*3600000;}
    var direct = rows.filter(verifiedLive);
    var avenir = rows.filter(function (m) {
      var t = Date.parse(m.date); return SOON[m.statut] && t >= now - 5 * 60000 && t <= lim;
    }).sort(function (a, b) { return Date.parse(a.date) - Date.parse(b.date); });
    var focused = host.contains(document.activeElement) ? document.activeElement : null;
    var focusKey = focused ? { cls: focused.className, label: focused.getAttribute('aria-label'), text: focused.textContent } : null;
    var previousView = host.querySelector('.vlt-view');
    var previousScroll = previousView ? previousView.scrollLeft : 0;
    host.replaceChildren();
    if (!direct.length && !avenir.length) {
      // Des matchs existent mais pas dans les sports choisis : on garde le bouton pour changer d'avis.
      var dispo = tous.some(function (m) { return verifiedLive(m) || (SOON[m.statut] && Date.parse(m.date) <= lim && Date.parse(m.date) >= now - 5 * 60000); });
      if (!dispo) { 
        if(!fresh){host.hidden=false;var a=el('a','vlt-item','Scores indisponibles'+(Number.isFinite(checked)?' · dernière vérification '+new Date(checked).toLocaleString('fr-FR',{timeZone:'Europe/Paris'}):''));a.href='/scores/';host.appendChild(a);return;}
        host.hidden = true; return; }
      host.hidden = false;
      var b = el('button', 'vlt-cfg', '⚙ Sports'); b.type = 'button'; b.onclick = panneau;
      host.appendChild(el('span', 'vlt-comp', 'Aucun match pour tes sports choisis.')); host.appendChild(b); return;
    }
    host.hidden = false;
    var piste = el('div', 'vlt-track');
    function item(m, live) {
      var s = el('a', 'vlt-item' + (live ? ' vlt-live' : ''));
      s.href = '/scores/';
      s.appendChild(el('span', 'vlt-tag', live ? (m.statut === 'PAUSED' ? '⏸ MI-TEMPS' : '🔴 DIRECT') : '⏱ ' + heure(m.date)));
      var sc = Array.isArray(m.score) && m.score[0] != null ? ' ' + m.score[0] + '-' + m.score[1] + ' ' : ' – ';
      s.appendChild(el('span', 'vlt-match', String(m.dom || '?') + (live ? sc : ' – ') + String(m.ext || '?')));
      s.appendChild(el('span', 'vlt-comp', (SPORTS[m.sport || 'foot'] || '').split(' ')[0] + ' ' + String(m.comp || '')));
      piste.appendChild(s);
    }
    direct.forEach(function (m) { item(m, true); });
    avenir.slice(0, 20).forEach(function (m) { item(m, false); });
    var rail = el('div', 'vlt-rail'); rail.appendChild(piste);
    var titre = el('a', 'vlt-title', direct.length ? 'EN DIRECT' : 'À VENIR'); titre.href = '/scores/';
    var vue = el('div', 'vlt-view'); vue.id = 'vlt-view'; vue.tabIndex = 0;
    vue.setAttribute('aria-label', 'Rencontres : faire défiler horizontalement');
    vue.appendChild(rail);
    var controls = el('div', 'vlt-controls');
    var prev = el('button', 'vlt-arrow', '‹'), next = el('button', 'vlt-arrow', '›');
    prev.type = next.type = 'button';
    prev.setAttribute('aria-label', 'Matchs précédents'); next.setAttribute('aria-label', 'Matchs suivants');
    prev.setAttribute('aria-controls', vue.id); next.setAttribute('aria-controls', vue.id);
    function sync() {
      prev.disabled = vue.scrollLeft <= 1;
      next.disabled = vue.scrollLeft + vue.clientWidth >= vue.scrollWidth - 2;
    }
    function advance(direction) { vue.scrollBy({left: direction * Math.max(150, vue.clientWidth * .8), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'}); }
    prev.onclick = function () { advance(-1); };
    next.onclick = function () { advance(1); };
    vue.addEventListener('scroll', sync, {passive:true});
    controls.appendChild(prev); controls.appendChild(next);
    var cfg = el('button', 'vlt-cfg', '⚙ Sports'); cfg.type = 'button'; cfg.setAttribute('aria-label', 'Choisir les sports du bandeau'); cfg.onclick = panneau;
    var status = el('span','vlt-status',fresh?'Vérifié à '+heure(stamp):'Horaires à vérifier · direct indisponible');
    if (!fresh && stamp) status.title = 'Dernière vérification : ' + new Date(checked).toLocaleString('fr-FR',{timeZone:'Europe/Paris'});
    host.appendChild(titre); host.appendChild(vue); host.appendChild(controls); host.appendChild(cfg); host.appendChild(status);
    vue.scrollLeft = previousScroll; sync();
    if (focusKey) {
      var restored = Array.from(host.querySelectorAll('a,button,[tabindex]')).find(function (node) { return node.className === focusKey.cls && node.getAttribute('aria-label') === focusKey.label && node.textContent === focusKey.text; });
      (restored && !restored.disabled ? restored : vue).focus({preventScroll:true});
    }
    requestAnimationFrame(sync);
  }
  function tick() {
    if (document.hidden) return;
    scoreSource.then(async function(source) {
      var data = await source.loadScoreSnapshot();
      rendre(data, Date.parse(source.snapshotTime(data)), source.freshSnapshot(data));
    }).catch(function(){rendre(null, NaN, false);});
  }
  tick();
  setInterval(tick, 120000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) tick(); });
})();
