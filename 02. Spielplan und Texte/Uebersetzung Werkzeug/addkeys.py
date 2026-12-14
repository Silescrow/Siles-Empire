import json,subprocess,sys
tsv=sys.argv[1]; chunk=sys.argv[2]
L=['zh','ru','fr','pl','es','pt','ja']
keys=json.loads(subprocess.check_output(['node','-e',"global.window={};require('/home/claude/se_v10/i18n_texte.js');console.log(JSON.stringify(Object.keys(window.EE_TEXTE)))"]))
have=set(keys); n=len(keys)
rows=[l.rstrip('\n').split('\t') for l in open(tsv,encoding='utf8') if l.strip()]
p='/home/claude/se_v10/i18n_texte.js'; s=open(p,encoding='utf8').read()
i=s.index('window.EE_MUSTER'); j=s.rindex('};',0,i); k=s.rindex(']',0,j)+1
add=''; out={l:[] for l in L}; seen=set()
for r in rows:
    de=r[0]
    if de in have or de in seen: continue
    seen.add(de)
    add+=',\n'+json.dumps(de,ensure_ascii=False)+': [\n'+json.dumps(r[1],ensure_ascii=False)+',\n'+json.dumps(r[2],ensure_ascii=False)+'\n]'
    for x,l in enumerate(L): out[l].append(f"{n}\t{r[3+x]}")
    n+=1
s=s[:k]+add+'\n'+s[k:]
open(p,'w',encoding='utf8').write(s)
for l in L: open(f'/home/claude/werk/tx/{l}_{chunk}.txt','w',encoding='utf8').write('\n'.join(out[l])+'\n')
print('added',len(seen),'total',n)
