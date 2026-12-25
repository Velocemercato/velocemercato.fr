(() => {
  const relevant = {"nba": "\\bNBA\\b|\\bbasket(?:-ball)?\\b|Wemb|LeBron|Curry|Embiid|Spurs|Lakers|Celtics|Warriors|Knicks|Sixers|Thunder|Nuggets|Grizzlies|Heat|Bulls|Bucks|Raptors|Mavericks|Timberwolves|Clippers|Pacers|Rockets", "nfl": "\\bNFL\\b|football américain|Super Bowl|quarterback|touchdown|Ravens|Chiefs|Eagles|Patriots|Bills|Cowboys|Bears|Vikings|Broncos|Seahawks|49ers|Steelers|Dolphins|Lions|Bengals|Rams|Chargers", "f1": "\\bF1\\b|Formule 1|Formula 1|Grand Prix|Verstappen|Leclerc|Antonelli|Hamilton|Norris|Russell|Piastri|McLaren|Ferrari", "motogp": "MotoGP|Moto2|Moto3|Grand Prix moto|Márquez|Marquez|Bagnaia|Quartararo|Acosta|Bezzecchi|Sepang", "tennis": "tennis|\\bATP\\b|\\bWTA\\b|Roland.Garros|Wimbledon|Alcaraz|Sinner|Djokovic|Swiatek|Sabalenka", "rugby": "rugby|Top 14|XV de France|Six Nations|All Blacks|Stade Toulousain|Champions Cup", "cyclisme": "cyclisme|\\bUCI\\b|Tour de France|Tour d.Italie|Tour d.Espagne|Giro|Vuelta|Pogacar|Vingegaard|Evenepoel", "nhl": "\\bNHL\\b|hockey sur glace|Stanley Cup|Canadiens de Montréal|Maple Leafs|Bruins|Rangers|Red Wings|Oilers|Penguins", "mlb": "\\bMLB\\b|baseball|World Series|Yankees|Dodgers|Mets|Astros|Phillies|Red Sox|Blue Jays", "mma": "\\bUFC\\b|\\bMMA\\b|arts martiaux mixtes|octogone|Pereira|Makhachev|Jon Jones|Adesanya|McGregor", "ski": "\\bski\\b|ski alpin|ski de fond|biathlon|descente|slalom|super.G|sports d.hiver|Coupe du monde FIS|Odermatt|Shiffrin|Pinturault|Fourcade|Boe"};
  const negative = {"nba": "Kardashian|OnlyFans|Tissot|Mbappé|Real Madrid|programme TV|TV-Programme|sneakers", "nfl": "programme TV|sneakers|casquette", "f1": "parfum|montre de luxe|jeu vidéo", "motogp": "jeu vidéo|moto électrique.*prix"};
  const gaming = new RegExp("\\b(?:gta(?:\\s*(?:vi|[56]))?|grand theft auto|playstation|xbox|nintendo|fortnite|minecraft|roblox|esports?|e-sports?|nba\\s*2k\\w*|madden|ea\\s*(?:sports\\s*)?fc|fifa\\s*2[0-9]|jeux? vid[eé]o|gaming|steam|ubisoft|activision|call of duty)\\b", 'i');
  window.VM_Multisport = {
    editorialRows(articles){
      const valid=a=>a&&typeof a.titre==='string'&&a.titre.trim()&&/^[a-z0-9][a-z0-9-]{1,99}$/i.test(a.id||'')&&Number.isFinite(Date.parse(a.publishedAt))&&typeof a.resume==='string'&&a.resume.trim().length>=60&&typeof a.texte==='string'&&a.texte.trim().length>=180&&!/résumé vm en attente|uniquement sur le titre|flux disponible ne contient/i.test(a.texte+' '+a.resume)&&Array.isArray(a.sources)&&a.sources.some(s=>s&&typeof s.url==='string'&&/^https:\/\//.test(s.url));
      const now=Date.now();
      return (Array.isArray(articles)?articles:[]).filter(valid).filter(a=>a.championnat==='SPORT'&&now-Date.parse(a.publishedAt)>=-60000&&now-Date.parse(a.publishedAt)<=7*86400000).flatMap(a=>{
        const title=a.titre, source=a.sources.find(s=>s&&/^https:\/\//.test(s.url||''));
        const sport=Object.keys(relevant).find(k=>this.isRelevant(k,title));
        if(!sport||!source)return [];
        return [{sport,title,summary:a.resume,date:a.publishedAt,source:'VM · '+(source.nom||'Presse'),url:'/actus/#a='+encodeURIComponent(a.id),editorial:true,tags:['international',...(/\b(?:WTA|WNBA|PWHL|féminin|féminine|femmes)\b/i.test(title)?['feminin']:[])]}];
      }).sort((a,b)=>Date.parse(b.date)-Date.parse(a.date));
    },
    isRelevant(sport, title) {
      if (typeof title !== 'string' || !Object.hasOwn(relevant, sport)) return false;
      return !gaming.test(title) && new RegExp(relevant[sport], 'i').test(title)
        && !(negative[sport] && new RegExp(negative[sport], 'i').test(title));
    }
  };
})();
