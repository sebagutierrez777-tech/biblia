import fs from 'fs'; import nspell from 'nspell'; import es from 'dictionary-es';
const d=es.aff?es:await new Promise(r=>es((e,x)=>r(x))); const sp=nspell(d); const B=new Set(); for(const f of ['rvr1960','rvg','ntv','lbla','dhh','pdt','tla','bls']){try{fs.readFileSync('/home/claude/site/data/'+f+'.json','utf8').match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+/g).forEach(w=>B.add(w.toLowerCase()))}catch(e){}}
const ok=w=>B.has(w)||sp.correct(w); const na=s=>s.normalize('NFD').replace(/[\u0300\u0301]/g,'').normalize('NFC');
const base=new Map(); for(const w of B){const k=na(w); if(!base.has(k))base.set(k,w)}
const O=JSON.parse(fs.readFileSync('dudas.json')); const R=[],T=[];
for(const [w,e] of O){ if(w[0]!==w[0].toLowerCase()) continue; const l=w;
  let m=l.match(/^(.+?)(me|te|se|lo|la|le|los|las|les|nos|os|melo|telo|selo|sela|selos|selas|mela|mele|noslo|nosla)$/), v=false;
  if(m){const k=na(m[1]); if([k,k+'d',k+'s',m[1]].some(x=>ok(x)||base.has(x))) v=true}
  if(/(mente|ísimo|ísima|ito|ita|itos|itas|illo|illa)$/.test(l)) v=true;
  const s=l.replace(/(es|s|n|mos)$/,''); if(s!==l&&(ok(s)||base.has(na(s)))) v=true;
  if(v) continue; if(base.has(na(l))) T.push(w+'→'+base.get(na(l))+' ['+e.slice(0,90)+']'); else R.push(w+' ('+e.split(':')[0].replace('estudio/','').replace('.json','')+')') }
console.log('TILDES',T.length); T.slice(0,150).forEach(x=>console.log(x)); fs.writeFileSync('resto.txt',R.join('\n')); console.log('RESTO',R.length);
