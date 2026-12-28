import fs from 'fs'; import nspell from 'nspell'; import es from 'dictionary-es';
const d=es.aff?es:await new Promise(r=>es((e,x)=>r(x))); const sp=nspell(d);
const B=new Set(); for(const f of ['rvr1960','rvg','ntv','lbla','dhh']){try{fs.readFileSync('/home/claude/site/data/'+f+'.json','utf8').match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+/g).forEach(w=>B.add(w.toLowerCase()))}catch(e){}}
const W=JSON.parse(fs.readFileSync('pal.json')); let n=0,o=[];
for(const w in W){ if(w.length<3) continue; const l=w.toLowerCase(); if(B.has(l)||sp.correct(w)||sp.correct(l)) continue; if(w.split('-').every(x=>x.length<3||B.has(x.toLowerCase())||sp.correct(x)||sp.correct(x.toLowerCase()))) continue; o.push([w,W[w][0]]) }
fs.writeFileSync('dudas.json',JSON.stringify(o)); const m=o.filter(x=>x[0][0]===x[0][0].toLowerCase()); console.log(o.length,'dudas;',m.length,'en minúscula'); 
