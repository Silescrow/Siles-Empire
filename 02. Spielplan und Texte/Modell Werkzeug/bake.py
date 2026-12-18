# Hochaufgelöstes Meshy-Modell -> wenige Dreiecke + neu gebackene Textur (jedes Dreieck bekommt eine eigene Zelle im Atlas)
import sys, numpy as np
sys.path.insert(0,'/home/claude/wk/tool'); import glbconv
from scipy.spatial import cKDTree
from PIL import Image

def bake(pos,uv,idx,img,target,tex):
    A=np.asarray(img.convert('RGB')).astype(np.uint8); S=A.shape[0]
    # Farbe je Ecke der hohen Auflösung (über Dreiecks-Ecken, damit Nähte stimmen)
    cpos=pos[idx].reshape(-1,3); cuv=uv[idx].reshape(-1,2)
    # zusätzlich Dreiecks-Mittelpunkte für dichtere Abtastung
    cen=pos[idx].mean(1); cenuv=uv[idx].mean(1)
    P=np.concatenate([cpos,cen]); U=np.concatenate([cuv,cenuv])
    px=np.clip((U[:,0]*(S-1)).round().astype(int),0,S-1); py=np.clip((U[:,1]*(S-1)).round().astype(int),0,S-1)
    C=A[py,px]
    tree=cKDTree(P)
    wp,col,fi=glbconv.decimate_vc(pos,uv,idx,img,target)
    n=len(fi); cells=int(np.ceil(np.sqrt((n+1)//2))); cs=tex//cells
    out=np.zeros((tex,tex,3),np.uint8)
    npos=[]; nuv=[]
    for t in range(n):
        c=t//2; cx=(c%cells)*cs; cy=(c//cells)*cs; up=t%2
        # Pixel-Ecken des Dreiecks (mit 1 px Rand)
        if up==0: q=np.array([[cx+1,cy+1],[cx+cs-1.5,cy+1],[cx+1,cy+cs-1.5]])
        else:     q=np.array([[cx+cs-1,cy+cs-1],[cx+1.5,cy+cs-1],[cx+cs-1,cy+1.5]])
        npos.append(wp[fi[t]]); nuv.append((q+.5)/tex)
    npos=np.array(npos).reshape(-1,3); nuv=np.array(nuv).reshape(-1,2)
    # alle Texel jeder Zelle füllen: Baryzentrische Koordinaten (auch außerhalb, geklemmt)
    yy,xx=np.mgrid[0:cs,0:cs]; xx=xx.reshape(-1)+.0; yy=yy.reshape(-1)+.0
    for t in range(n):
        c=t//2; cx=(c%cells)*cs; cy=(c//cells)*cs; up=t%2
        if up==0: m=(xx+yy)<=cs-1
        else: m=(xx+yy)>=cs-1
        X=cx+xx[m]; Y=cy+yy[m]
        q=nuv[t*3:t*3+3]*tex-.5; v=npos[t*3:t*3+3]
        T=np.array([[q[1,0]-q[0,0],q[2,0]-q[0,0]],[q[1,1]-q[0,1],q[2,1]-q[0,1]]])
        b=np.linalg.solve(T,np.stack([X-q[0,0],Y-q[0,1]]))
        b1=np.clip(b[0],0,1); b2=np.clip(b[1],0,1); s=b1+b2; k=s>1; b1[k]/=s[k]; b2[k]/=s[k]
        p3=v[0]+np.outer(b1,v[1]-v[0])+np.outer(b2,v[2]-v[0])
        _,ii=tree.query(p3,k=3); out[Y.astype(int),X.astype(int)]=C[ii].mean(1).astype(np.uint8)
    nidx=np.arange(n*3).reshape(-1,3)
    return npos.astype(np.float32),nuv.astype(np.float32),nidx,Image.fromarray(out)

if __name__=='__main__':
    src,dst,target,tex=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    pos,uv,idx,img=glbconv.read(src)
    if len(sys.argv)>5: R=np.array(eval(sys.argv[5]),np.float32); pos=pos@R.T
    pos=pos-np.array([0,pos[:,1].min(),0],np.float32)
    p,u,i,im=bake(pos,uv,idx,img,target,tex)
    print(dst,glbconv.write(dst,p,u,i,im,tex,88),len(p))
