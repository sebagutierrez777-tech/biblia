const a=require('acorn'),w=require('acorn-walk'),h=require('fs').readFileSync('/home/claude/site/index.html','utf8');
let m,re=/<script(?![^>]*src)([^>]*)>([\s\S]*?)<\/script>/g;
while(m=re.exec(h)){ if(/json|module/.test(m[1]))continue; let t; try{t=a.parse(m[2],{ecmaVersion:2022,locations:true})}catch(e){console.log('parse',e.message);continue}
 const off=h.slice(0,m.index).split('\n').length-1, S=new Map();
 w.fullAncestor(t,(n,st,anc)=>{ let nm=null,ini=0; if(n.type==='VariableDeclarator'&&n.id.type==='Identifier'){nm=n.id.name;ini=!!n.init} if(n.type==='FunctionDeclaration'){nm=n.id.name;ini=1} if(!nm)return;
  let sc=null; for(let i=anc.length-2;i>=0;i--) if(/Function|Program/.test(anc[i].type)){sc=anc[i];break}
  const k=(sc?sc.start:0)+':'+nm; if(!S.has(k))S.set(k,[]); S.get(k).push([n.loc.start.line+off,ini,n.type[0],sc]) });
 for(const [k,v] of S) if(v.length>1){ const sc=v[0][3], big=sc&&(sc.end-sc.start)>60000; if(big&&v.length>1) console.log(k.split(':')[1],v.map(x=>x[0]+x[2]).join(' ')) } }
