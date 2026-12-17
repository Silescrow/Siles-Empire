#!/bin/bash
# rel4.sh "kurz" "spielplan" – Spiel +0.1 (Commit "Siles Empire V1.x – kurz"), Archiv per Plumbing (ohne Checkout): Zip + Spielplan + README
set -e; K=$1; L=$2
C="-c user.name=Silescrow -c user.email=silescrow@users.noreply.github.com"
TR="

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MCvPeCgdp1pBg26FbLvHh9"
cd /home/claude/earthempiregithub; git fetch -q
if [ "$(git rev-parse HEAD)" != "$(git rev-parse origin/main)" ]; then echo "STOP: GitHub hat neuen Stand"; exit 1; fi
P=$(cat v.txt); N=$((P+1))
OV=$(grep -o "VER:'[0-9.]*'" index.html | grep -o '[0-9.]\+'); NV=$(python3 -c "print(f'{float(\"$OV\")+0.1:.1f}')")
sed -i "s/?v=b$P/?v=b$N/g;s/const CUR_VER='$P';/const CUR_VER='$N';/;s/Version $OV</Version $NV</;s/Siles Empire · V$OV</Siles Empire · V$NV</;s/VER:'$OV'/VER:'$NV'/" index.html
[ -f version.txt ] && sed -i "s/$OV/$NV/g" version.txt || true
echo $N > v.txt
git add -A -- . ':(exclude)_t'; git $C commit -qm "Siles Empire V$NV – $K$TR"; git push -q 2>&1 | grep -v "agent-proxy\|accounts.google\|android\|fonts\|If a host\|Allowed\|Use the Read" || true
rm -f /tmp/code.zip; zip -q /tmp/code.zip $(ls index.html game.js i18n*.js online.js silescrow.js namen.js audio.js sw.js version.txt v.txt CLAUDE.md README.md 2>/dev/null)
cd /home/claude/earth-empire; export GIT_NO_LAZY_FETCH=1; git fetch -q origin main 2>/dev/null || true
mkdir -p /tmp/rel4 && cd /tmp/rel4 && rm -rf ./*
SP="02. Spielplan und Texte/Spielplan.md"; mkdir -p "02. Spielplan und Texte" "10. Alle Versionen"
git -C /home/claude/earth-empire show "origin/main:$SP" > "$SP"; git -C /home/claude/earth-empire show origin/main:README.md > README.md
python3 - "$K" "$L" "$NV" "$SP" <<'PY'
import re,sys
K,L,NV,SP=sys.argv[1:5]
s=open('README.md').read(); s=re.sub(r'Aktuell: \*\*V[\d.]+\*\* – [^\n]*', 'Aktuell: **V%s** – %s'%(NV,K), s, count=1); open('README.md','w').write(s)
t=open(SP).read().split('\n'); idx=max(i for i,l in enumerate(t) if l.startswith('- [x] V'))
t.insert(idx+1, '- [x] V%s: %s'%(NV,L)); open(SP,'w').write('\n'.join(t))
PY
cp /tmp/code.zip "10. Alle Versionen/SilesEmpire V${NV} Code.zip"
cd /home/claude/earth-empire; export GIT_INDEX_FILE=/tmp/rel4_index; rm -f $GIT_INDEX_FILE; git read-tree origin/main
for f in "$SP" README.md "10. Alle Versionen/SilesEmpire V${NV} Code.zip"; do h=$(git hash-object -w -- "/tmp/rel4/$f"); git update-index --add --cacheinfo 100644 "$h" "$f"; done
T=$(git write-tree --missing-ok); CM=$(git $C commit-tree $T -p origin/main -m "Siles Empire V$NV – $K$TR"); unset GIT_INDEX_FILE
git push -q origin $CM:refs/heads/main 2>&1 | grep -v "moved\|new location\|Silescrow/Siles\|agent-proxy" || true
rm -f /tmp/code.zip; echo done V$NV build $N
