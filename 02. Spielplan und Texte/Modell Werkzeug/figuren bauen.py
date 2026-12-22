import sys; sys.path[:0]=['/home/claude/wk/tool','/home/claude/wk/neu/tor']
import glbconv,numpy as np
from look import splat
from PIL import Image
for n,ziel in (('priester','tempelpriester'),('heiler','heiler')):
    p,u,i,im=glbconv.read(n+'_original.glb'); print(n,len(p),len(i),im.size,p.min(0),p.max(0))
    q=np.round(p*2e4).astype(int); _,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.reshape(-1); par=np.arange(inv.max()+1)
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for t in inv[i]:
        a,b,c=f(t[0]),f(t[1]),f(t[2]); par[b]=a; par[c]=a
    r=np.array([f(x) for x in inv[i][:,0]]); weg=np.zeros(len(i),bool); y0,H=p[:,1].min(),np.ptp(p[:,1])
    for k in np.unique(r):
        T=i[r==k]; P=p[T.reshape(-1)]; lo=(P.min(0)); hi=P.max(0); hoch=(lo[1]-y0)/H
        if hoch>.82: print('  Teil',len(T),lo.round(3),hi.round(3))
        if n=='priester' and hoch>.8 and P[:,2].mean()<-.0 and (hi[0]-lo[0]>.1 or np.abs(P[:,0]).max()>.045 or hi[1]>.45 or len(T)==218) and len(T)<2500: weg|=r==k
    print('  weg',weg.sum()); i=i[~weg]; p[:,1]-=p[np.unique(i)][:,1].min()
    np.savez(n+'.npz',p=p,u=u,i=i); im.save(n+'.png'); used=np.unique(i); m=-np.ones(len(p),int); m[used]=range(len(used))
    splat(p[used],u[used],m[i],im,n+'_bild.png',yaws=(0,.8,3.14),pitch=.1,S=520)
Image.fromarray(np.vstack([np.asarray(Image.open(n+'_bild.png')) for n in ('priester','heiler')])).save('farbig.png')
A='/home/claude/wk/v11/models/antike/'
q=glbconv.read(A+'legionaer.glb'); print('Vergleich Legionär',len(q[2]),q[3].size)
for n,ziel in (('priester','tempelpriester'),('heiler','heiler_antike')):
    d=np.load(n+'.npz'); im=Image.open(n+'.png')
    for t,tex,o in ((9000,1024,A),(4000,512,A+'niedrig/')):
        p,u,i=glbconv.decimate(d['p'],d['u'],d['i'],t); print(o+ziel,glbconv.write(o+ziel+'.glb',p,u,i,im,tex,88))
