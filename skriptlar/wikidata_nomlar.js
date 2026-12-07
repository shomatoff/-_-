// Wikidata yorliqlarini (uz, ru, en) yig'ish. wikidata.org sahifasidagi brauzer konsolida ishga tushiriladi.
// ids: moda_ovqat_tibbiyot_wikidata/*.json ichidagi barcha "Q..." identifikatorlar (2078 ta).
// Natija: window.__wd = { Qxxx: {uz, ru, en} }  (yorliq yo'q bo'lsa null)
async function yigish(ids){
  const wd={};
  for(let i=0;i<ids.length;i+=50){
    const b=ids.slice(i,i+50).join('|');
    const r=await fetch('https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&origin=*&props=labels&languages=uz|ru|en&ids='+b);
    const j=await r.json();
    for(const [q,e] of Object.entries(j.entities||{})){
      const l=e.labels||{};
      wd[q]={uz:l.uz?.value||null,ru:l.ru?.value||null,en:l.en?.value||null};
    }
    await new Promise(r=>setTimeout(r,400));
  }
  return wd;
}
