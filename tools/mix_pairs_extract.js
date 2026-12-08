// Helper for tools/build_mix_pairs.py: reads interaction-matrix.js IX and runs stack-checker.js rules on each pair (both files are read, never changed).

const fs=require('fs');const root=process.argv[2];
const mx=fs.readFileSync(root+'/static/js/interaction-matrix.js','utf8');
const ITEMS=eval('('+mx.match(/var ITEMS=(\[[\s\S]*?\]);/)[1]+')');
const IX=eval('('+mx.match(/var IX=(\{[\s\S]*?\});\nvar TC/)[1]+')');
const sc=fs.readFileSync(root+'/static/js/stack-checker.js','utf8');
const body=sc.slice(sc.indexOf('var known'),sc.indexOf('var tags=[]'));
const env=new Function(body+';return {known:known,rules:rules};')();
const names=JSON.parse(process.argv[3]);// slug -> stack-checker name
function fire(list){const out=[];env.rules.forEach((r,i)=>{try{if(r.test(list))out.push(i)}catch(e){}});return out}
const single={};for(const s in names){if(names[s])single[s]=fire([names[s]])}
const pairs={};const slugs=Object.keys(names).filter(s=>names[s]);
for(let i=0;i<slugs.length;i++)for(let j=i+1;j<slugs.length;j++){const a=slugs[i],b=slugs[j];
  const f=fire([names[a],names[b]]).filter(k=>single[a].indexOf(k)<0&&single[b].indexOf(k)<0);
  if(f.length)pairs[a+'|'+b]=f.map(k=>({rule:k,type:env.rules[k].type,msg:env.rules[k].msg}));}
const known={};for(const s in names){if(names[s])known[s]=!!env.known[names[s]]}
console.log(JSON.stringify({ITEMS,IX,stack:pairs,known},null,1));
