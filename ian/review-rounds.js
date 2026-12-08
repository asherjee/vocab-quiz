(function () {
  "use strict";
  function kstDay() {
    var parts = new Intl.DateTimeFormat("en-CA",{timeZone:"Asia/Seoul",year:"numeric",month:"2-digit",day:"2-digit"}).formatToParts(new Date());
    return ["year","month","day"].map(function(k){return parts.find(function(p){return p.type===k;}).value;}).join("-");
  }
  async function load(day) {
    var res=await fetch("./review-releases.json",{cache:"no-cache"});
    if (!res.ok) throw Error("release plan unavailable");
    var plan=await res.json();
    if(plan.version!==1 || !Array.isArray(plan.rounds) || plan.rounds.some(function(x){
      return !/^Unit [0-9]{1,4}$/.test(x.label) || !/^unit[0-9]{1,4}$/.test(x.slug) ||
        (x.day!==null&&!/^\d{4}-\d{2}-\d{2}$/.test(x.day));
    })) throw Error("invalid release plan");
    var recent=plan.rounds.filter(function(x){return x.day===null||x.day<=day;});
    var latest=recent[recent.length-1];
    var chosen=latest&&latest.day===day?recent.slice(-2,-1):recent.slice(-2);
    if(!chosen.length)throw Error("no review rounds");
    return chosen;
  }
  // Each Unit is split once by stable vocabulary order. The halves swap
  // every KST day, giving 12+13 today and the other 13+12 tomorrow.
  function select(day, grouped) {
    if (grouped.length===1) return grouped[0].slice();
    if (grouped.length!==2 || grouped.some(x=>x.length!==25)) throw Error("invalid Ian review pool");
    var parity=Math.floor(Date.parse(day+"T00:00:00Z")/86400000)%2;
    if (parity!==0 && parity!==1) throw Error("invalid date");
    return grouped.flatMap(function(words,i) {
      var sorted=words.slice().sort(function(a,b){
        return a.english<b.english?-1:a.english>b.english?1:0;
      });
      var cut=12+i;
      return parity===0?sorted.slice(0,cut):sorted.slice(cut);
    });
  }
  window.ianReviewSelection=select;
  window.joyReviewDate=kstDay;
  window.joyReviewRounds=load;
})();
