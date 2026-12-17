# neue Texte in alle 10 Sprachen eintragen: {de: [en,tr,zh,ru,fr,pl,es,pt,ja]}
import json,re,sys
L=['zh','ru','fr','pl','es','pt','ja']
def add(T,root='/home/claude/earthempiregithub/'):
  s=open(root+'i18n_texte.js').read(); new=[]
  for de,v in T.items():
    if '\n'+json.dumps(de,ensure_ascii=False)+':' in s: continue
    new.append(json.dumps(de,ensure_ascii=False)+': '+json.dumps([v[0],v[1]],ensure_ascii=False)+',')
  if new: s=s.replace('window.EE_TEXTE = {\n','window.EE_TEXTE = {\n'+'\n'.join(new)+'\n',1); open(root+'i18n_texte.js','w').write(s)
  for i,l in enumerate(L):
    p=root+f'i18n_{l}.js'; s=open(p).read(); new=[]
    for de,v in T.items():
      if '\n'+json.dumps(de,ensure_ascii=False)+':' in s: continue
      new.append(json.dumps(de,ensure_ascii=False)+': '+json.dumps(v[2+i],ensure_ascii=False)+',')
    if new:
      k=s.index("={\n")+3; s=s[:k]+'\n'.join(new)+'\n'+s[k:]; open(p,'w').write(s)
  return len(T)

def addpat(P,root='/home/claude/earthempiregithub/'):
  # P: list of [regex, en, tr, zh, ru, fr, pl, es, pt, ja]
  s=open(root+'i18n_texte.js').read(); i=s.index('window.EE_MUSTER = ['); j=s.index(']];',i)
  have=s[i:j]
  newP=[p for p in P if json.dumps(p[0],ensure_ascii=False) not in have]
  if not newP: return 0
  add=''.join(', '+json.dumps([p[0],p[1],p[2]],ensure_ascii=False) for p in newP)
  s=s[:j+1]+add+s[j+1:]; open(root+'i18n_texte.js','w').write(s)
  for k,l in enumerate(L):
    p=root+f'i18n_{l}.js'; t=open(p).read(); a=t.rindex('];')
    t=t[:a]+''.join(', '+json.dumps(q[3+k],ensure_ascii=False) for q in newP)+t[a:]; open(p,'w').write(t)
  return len(newP)
