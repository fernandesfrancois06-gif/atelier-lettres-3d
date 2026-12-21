import sys
path=sys.argv[1];s=open(path,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old);assert n==count,(old[:70],n);s=s.replace(old,new)
rep("const t=' '+norm(raw)+' ';const out={s:{},j:{},got:[],chose:[]};",
    "const t=(' '+norm(raw)+' ').replace(/\\bblanches?\\b/g,'blanc').replace(/\\bviolettes?\\b/g,'violet').replace(/\\bargentee?s?\\b/g,'argent').replace(/(\\d)\\s*m\\s*(\\d{2})\\b/g,'$1m$2');const out={s:{},j:{},got:[],chose:[]};")
rep("  if(text){text=text.replace(/\\s*\\/\\s*/g,'\\n').trim();",
"""  if(!text){const nm=raw.match(/(?<![\\wÀ-ÿ])([A-ZÀ-Ü][a-zà-ÿ'’-]+)\\s*(?:&|et|\\+)\\s*([A-ZÀ-Ü][a-zà-ÿ'’-]+)(?![\\wÀ-ÿ])/);if(nm)text=nm[1]+' & '+nm[2]}
  if(!text){const dg=norm(raw).match(/(?:chiffres?|nombres?|numeros?|age)\\s+(\\d{1,4})\\b|\\b(\\d{1,3})\\s*ans\\b/);if(dg)text=dg[1]||dg[2]}
  if(!text){const en=norm(raw).match(/(?:enseigne|lettrage|logo texte)\\s+(?:de\\s+(?:la\\s+|le\\s+|l')?)?([a-z][a-z'-]{2,})/);if(en&&!/^(en|de|du|pour|avec|sur|lumineuse?|lettres?|polystyrene|pvc|bois|murale?)$/.test(en[1]))text=en[1].toUpperCase()}
  if(text){text=text.replace(/\\s*\\/\\s*/g,'\\n').trim();""")
rep("  const hm=t.match(","  let hm=t.match(")
rep("  const tm=t.match(","  let tm=t.match(")
rep("  if(tm){S2.t=Math.max(.3,parseLen(tm[1]||tm[2]));",
"""  {const U='(\\\\d+(?:[.,]\\\\d+)?\\\\s*(?:mm|cm|m(?![a-z])|metres?)(?:\\\\s*\\\\d{1,2})?)';const hK=t.match(new RegExp('(?:hauteur|haut de|haute de|hauts de)\\\\s*(?:de\\\\s*|:\\\\s*)?'+U));const tK=t.match(new RegExp('(?:epaisseur|epais de)\\\\s*(?:de\\\\s*|:\\\\s*)?'+U));if(tK)tm=[tK[0],tK[1]];if(hK)hm=[hK[0],hK[1]]}
  if(tm){S2.t=Math.max(.3,parseLen(tm[1]||tm[2]));""")
rep("  if(S2.h){S2.h=Math.round(S2.h*10)/10;","  if(!S2.h&&!wm&&/geant|xxl|enorme|grand format|monumental/.test(t)){S2.h=100}\n  if(S2.h){S2.h=Math.round(S2.h*10)/10;")
rep("[/paillette|glitter/,'paillettes']","[/paillet|glitter|strass/,'paillettes']")
open(path,'w',encoding='utf-8').write(s);print('ok')
