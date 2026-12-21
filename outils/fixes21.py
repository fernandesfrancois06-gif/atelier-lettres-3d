import sys
f=sys.argv[1];s=open(f,encoding='utf8').read()
if '/*fx21*/' in s: print('deja');sys.exit()
a="""async function save(silent){if(!J)return;J.s=JSON.parse(JSON.stringify(S));J.updated=Date.now();
  try{J.thumb=shot(360,270,'image/jpeg',.72)}catch(e){}
  J.price=quote().ht;await DB.put(J);const i=jobs.findIndex(x=>x.id===J.id);if(i<0)jobs.push(Object.assign({},J));else jobs[i]=Object.assign({},J);
  dirty=false;"""
b="""async function save(silent){/*fx21*/const JJ=J;if(!JJ)return;JJ.s=JSON.parse(JSON.stringify(S));JJ.updated=Date.now();
  try{JJ.thumb=shot(360,270,'image/jpeg',.72)}catch(e){}
  JJ.price=quote().ht;await DB.put(JJ);const i=jobs.findIndex(x=>x&&x.id===JJ.id);if(i<0)jobs.push(Object.assign({},JJ));else jobs[i]=Object.assign({},JJ);
  if(J!==JJ){if($('sHome').classList.contains('on'))home();return}
  dirty=false;"""
assert s.count(a)==1;s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);print('ok')
