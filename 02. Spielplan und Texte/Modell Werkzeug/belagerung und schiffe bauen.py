# Belagerung: Modelle in bewegliche Teile zerlegen (Räder, Wurfarm, Stein, Rammbalken, Bolzen), verkleinern, nach vorn (+z) drehen
import sys; sys.path[:0]=['/home/claude/wk/tool','/home/claude/wk/neu/tor']
import glbconv,numpy as np,time
from PIL import Image
from look import splat
A='/home/claude/wk/v11/models/antike/'
def rad(c,x,y,r,z): return ((c[:,0]-x)**2+(c[:,1]-y)**2<r*r)&(abs(c[:,2])>z)
def teile(n,c):
    x,y,z=c.T; T=[]
    if n=='katapult':
        T=[('r1',rad(c,-.493,-.73,.18,.41),(-.493,-.73)),('r2',rad(c,.605,-.73,.18,.41),(.605,-.73)),
           ('stein',(abs(z)<.17)&((x+.8)**2+(y-.16)**2<.158**2),(.043,.15)),
           ('arm',(abs(z)<.19)&(y>-.6)&~((x>0)&(x<.09)&(y>-.14)&(y<.19)),(.043,.15))]; v=1
    if n=='balliste': T=[('r1',rad(c,-.314,-.243,.125,.42),(-.314,-.243)),('bolzen',(abs(z)<.05)&(x<-.66)&(y>.19),(-.66,.2))]; v=-1
    if n=='rammbock':
        T=[('r1',rad(c,-.48,-.5,.24,.52),(-.48,-.5)),('r2',rad(c,.62,-.5,.24,.52),(.62,-.5)),
           ('arm',((abs(z)<.2)&(y<-.1)&(y>np.where(x<-.72,-.48,-.42)))|((abs(z)<.2)&(y>=-.1)&(y<.19)&((abs(x+.49)<.05)|(abs(x-.48)<.06))),(0,.2))]; v=-1
    if n=='transportschiff': T=[('ol',(z>.283)&(y<-.33)&(abs(x)<.62),(0,-.36,.27)),('or',(z<-.283)&(y<-.33)&(abs(x)<.56),(0,-.36,-.27))]; v=-1
    if n=='triere': T=[('ol',(z>.142)&(y<-.27)&(abs(x)<.66),(0,-.28,.135)),('or',(z<-.142)&(y<-.27)&(abs(x)<.66),(0,-.28,-.135))]; v=-1
    if n=='werkstatt': T=[]; v=0
    if n=='belagerungsturm': T=[('r1',rad(c,-.232,-.81,.15,.36),(-.232,-.81)),('r2',rad(c,.36,-.81,.15,.36),(.36,-.81))]; v=-1
    return T,v
Z={'transportschiff':(10000,4200),'triere':(9000,3800),'werkstatt':(14000,5500),'katapult':(7500,3200),'balliste':(8000,3400),'rammbock':(8500,3600),'belagerungsturm':(10000,4200)}
GR={'transportschiff':(.019,.03),'triere':(.015,.024),'werkstatt':(.032,.05),'katapult':(.012,.02),'balliste':(.013,.022),'rammbock':(.024,.038),'belagerungsturm':(.021,.032)}
for n in sys.argv[1:] or Z:
    d=np.load(n+'.npz'); p,u,i=d['p'],d['u'],d['i'].astype(np.int64); im=Image.open(n+'.png').convert('RGB'); c=p[i].mean(1); T,v=teile(n,c); rest=np.ones(len(i),bool); P=[]
    for nm,m,pv in T: m=m&rest; rest&=~m; P.append((nm,m,pv))
    P=[('rumpf',rest,(0,0))]+P; ar=np.linalg.norm(np.cross(p[i[:,1]]-p[i[:,0]],p[i[:,2]]-p[i[:,0]]),axis=1)
    lo,hi=p.min(0),p.max(0); C=(lo+hi)/2; C[1]=lo[1]
    dreh=lambda q:q if v==0 else np.stack([-v*q[:,2],q[:,1],v*q[:,0]],1)
    from scipy.spatial import cKDTree
    TX=np.asarray(im); S=TX.shape[0]; rs=np.random.RandomState(1); nS=900000; t=rs.choice(len(i),nS,p=ar/ar.sum()); r1,r2=rs.rand(2,nS); m=r1+r2>1; r1[m]=1-r1[m]; r2[m]=1-r2[m]
    f=lambda A:A[i[t,0]]*(1-r1-r2)[:,None]+A[i[t,1]]*r1[:,None]+A[i[t,2]]*r2[:,None]
    SP=f(p); SU=f(u); SC=TX[np.clip((SU[:,1]%1*S).astype(int),0,S-1),np.clip((SU[:,0]%1*S).astype(int),0,S-1)].astype(np.float32); pid=np.zeros(len(i),int)
    for k,(nm,m,pv) in enumerate(P): pid[m]=k
    trees=[(cKDTree(SP[pid[t]==k]),SC[pid[t]==k]) for k in range(len(P))]
    # Normale der Abtastpunkte, damit dünne Bretter nicht die Farbe der Rückseite bekommen – entfällt (Holz beidseitig gleich)
    for ti,(tex,q,o) in enumerate(((2048,86,A),(1024,84,A+'niedrig/'))):
        t0=time.time(); W=[];F=[];K=[]; w8=[np.sqrt(ar[m].sum())*m.sum()**.25 for _,m,_ in P]
        for k,(nm,m,pv) in enumerate(P):
            gr=GR[n][ti]; q1=np.round(p/gr).astype(np.int64); i1=i[m]; _,fst,inv=np.unique(q1[i1].reshape(-1,3),axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); cnt=np.bincount(inv); src=p[i1.reshape(-1)]; pc=np.stack([np.bincount(inv,src[:,z])/cnt for z in range(3)],1).astype(np.float32); uc=u[i1.reshape(-1)[fst]]; ic=inv.reshape(-1,3); ok=(ic[:,0]!=ic[:,1])&(ic[:,1]!=ic[:,2])&(ic[:,0]!=ic[:,2]); ic=ic[ok]; _,fu=np.unique(np.sort(ic,1),axis=0,return_index=True); ic=ic[np.sort(fu)]   # sehr feine Details zuerst zusammenfassen
            wp,_,fi=glbconv.decimate_vc(pc,uc,ic,im,max(160,int(Z[n][ti]*w8[k]/sum(w8)))); q0=p[np.unique(i[m])]; dd,ii=cKDTree(q0).query(wp); far=dd>.02; wp=wp.copy(); wp[far]=q0[ii[far]]
            W.append(wp[fi].reshape(-1,3)); K.append(len(fi))
        V=np.concatenate(W).reshape(-1,3,3); N=len(V); part=np.repeat(np.arange(len(P)),K)
        cells=int(np.ceil(np.sqrt((N+1)//2))); cs=tex//cells; out=np.zeros((tex,tex,3),np.uint8); c0=np.arange(N)//2; cx=(c0%cells)*cs; cy=(c0//cells)*cs; up=(np.arange(N)%2==1)
        Q=np.where(up[:,None,None], np.stack([np.stack([cx+cs-1.,cy+cs-1.],1),np.stack([cx+1.5,cy+cs-1.],1),np.stack([cx+cs-1.,cy+1.5],1)],1), np.stack([np.stack([cx+0.,cy+0.],1),np.stack([cx+cs-2.5,cy+0.],1),np.stack([cx+0.,cy+cs-2.5],1)],1))
        yy,xx=np.mgrid[0:cs,0:cs]; xx=xx.ravel(); yy=yy.ravel()
        for g in (False,True):
            sel=np.where(up==g)[0]; mm=(xx+yy>=cs-1) if g else (xx+yy<=cs-2+1); X=xx[mm]; Y=yy[mm]
            if g: b1=(cs-1-X)/(cs-2.5); b2=(cs-1-Y)/(cs-2.5)
            else: b1=X/(cs-2.5); b2=Y/(cs-2.5)
            b1=np.clip(b1,0,1); b2=np.clip(b2,0,1); s=np.maximum(b1+b2,1); b1=b1/s; b2=b2/s
            for k in range(len(P)):
                sk=sel[part[sel]==k]
                for a0 in range(0,len(sk),2000):
                    z=sk[a0:a0+2000]; P3=V[z,0][:,None]+b1[None,:,None]*(V[z,1]-V[z,0])[:,None]+b2[None,:,None]*(V[z,2]-V[z,0])[:,None]
                    _,ii=trees[k][0].query(P3.reshape(-1,3),k=6,workers=2); C3=trees[k][1][ii].mean(1).reshape(len(z),-1,3)
                    out[(cy[z][:,None]+Y),(cx[z][:,None]+X)]=C3.astype(np.uint8)
        uu=((Q+.5)/tex).reshape(-1,2).astype(np.float32); pp=dreh(V.reshape(-1,3)-C).astype(np.float32); ii=np.arange(N*3).reshape(-1,3)
        # gleiche Ecken bleiben getrennt (eigene Zelle); Normalen glättet das Spiel nicht – Holzkanten bleiben scharf
        ex=[];st=0
        for (nm,m,pv),k in zip(P,K): w=dreh(np.array([[pv[0],pv[1],pv[2] if len(pv)>2 else 0.]])-C)[0]; ex.append([nm,st*3,k*3]+[round(float(z),4) for z in w]); st+=k
        img=Image.fromarray(out); print(o+n,glbconv.write(o+n+'.glb',pp,uu,ii,img,tex,q,{'teile':ex}),cs,ex,round(time.time()-t0,1),flush=True)
        if ti==0: splat(pp,uu,ii,img,n+'_f.png',yaws=(0,.8,1.57,3.9),pitch=.25,S=480,n=1200000)
