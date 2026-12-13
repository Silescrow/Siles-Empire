# V2 (14.12.2026): Baut i18n_<lang>.js ÜBER DEN DEUTSCHEN TEXT (nicht über Nummern) – Nummern verrutschen, wenn jemand Texte einfügt.
import json, glob, subprocess, os, sys
D='/home/claude/werk/tx'; G='/home/claude/se_v10'; LANGS=['zh','ru','fr','pl','es','pt','ja']; COL={l:i for i,l in enumerate(['de','en','tr','zh','ru','fr','pl','es','pt','ja'])}
keys=json.loads(subprocess.check_output(['node','-e',"global.window={};require('%s/i18n_texte.js');console.log(JSON.stringify(Object.keys(window.EE_TEXTE)))"%G]))
KS=set(keys)
src={}
for line in open(f'{D}/src.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    if len(p)>=2 and p[0].isdigit(): src[int(p[0])]=p[1].replace('\\n','\n')
def block(first,n):
    i=keys.index(first); return keys[i:i+n]
idx_de={}   # Datei-Nummer -> deutscher Text (je Teil-Datei)
for i,de in src.items(): idx_de[i]=de
# Teil 7 (3 Texte), Teil 16 (42), Teil 17 (21): zusammenhängende Blöcke
for j,de in enumerate(['Texturen','⏱ Leistungstest','Texturen gelten ab dem nächsten Spielstart']): idx_de[1368+j]=de
for j,de in enumerate(block('Gold gibt es nur aus einer Goldmine – bau sie direkt auf das Golderz',42)): idx_de[1702+j]=de
for j,de in enumerate(block('Mein Herr, wir haben Golderz entdeckt!',21)): idx_de[1744+j]=de
tsvs=sorted(glob.glob(f'{D}/neu[0-9]*.tsv'),key=lambda x:int(x[len(D)+4:-4]))+[f'{D}/laender.tsv']+sys.argv[1:]
for L in LANGS:
    m={}
    for f in sorted(glob.glob(f'{D}/{L}_[0-9]*.txt'), key=lambda x:int(x.rsplit('_',1)[1][:-4])):
        n=int(f.rsplit('_',1)[1][:-4])
        if n not in (1,2,3,4,5,6,7,16,17): continue      # die anderen kommen aus den TSV-Listen (mit deutschem Text)
        for line in open(f,encoding='utf-8'):
            line=line.rstrip('\n')
            if '\t' not in line: continue
            i,t=line.split('\t',1)
            if i.isdigit() and int(i) in idx_de and t: m[idx_de[int(i)]]=t.replace('\\n','\n')
    for f in tsvs:
        for line in open(f,encoding='utf-8'):
            p=line.rstrip('\n').split('\t')
            if len(p)>=10 and p[COL[L]]: m[p[0]]=p[COL[L]].replace('\\n','\n')
    m={k:v for k,v in m.items() if k in KS}
    mu=[]; mf=f'{D}/{L}_muster.txt'
    if os.path.exists(mf):
        mm={}
        for line in open(mf,encoding='utf-8'):
            line=line.rstrip('\n')
            if '\t' in line: i,t=line.split('\t',1); mm[int(i)]=t
        mu=[mm.get(i) for i in range(max(mm)+1)] if mm else []
    js=f"/* Siles Empire · Übersetzung {L} (gebaut mit werk/tx/bau2.py über den deutschen Text – {len(m)} von {len(keys)} Texten) */\n(window.EE_TX=window.EE_TX||{{}})['{L}']={json.dumps(m,ensure_ascii=False,indent=0)};\n(window.EE_TXM=window.EE_TXM||{{}})['{L}']={json.dumps(mu,ensure_ascii=False)};\n"
    open(f'{G}/i18n_{L}.js','w',encoding='utf-8').write(js)
    print(L,len(m),'/',len(keys),'Muster',len(mu))
