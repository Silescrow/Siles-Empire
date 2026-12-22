import sys; sys.path[:0]=['/home/claude/wk/neu/tor','/home/claude/wk/tool']; import look,glbconv,numpy as np,glob
from PIL import Image
d=np.load('tor.npz'); pos,uv,idx=d['pos'].astype(float),d['uv'].astype(float),d['idx']; img=Image.open(glob.glob('*texture.png')[0]).convert('RGB'); A=np.asarray(img)
T=np.concatenate([pos[idx],uv[idx]],2)                      # n,3,5
def clip(T,ax,val,keep):                                     # keep=+1: >= val
    out=[]
    for t in T:
        s=(t[:,ax]-val)*keep; 
        if (s>=0).all(): out.append(t); continue
        if (s<0).all(): continue
        P=[]
        for i in range(3):
            a,b=t[i],t[(i+1)%3]; sa,sb=s[i],s[(i+1)%3]
            if sa>=0: P.append(a)
            if (sa>=0)!=(sb>=0): P.append(a+(b-a)*sa/(sa-sb))
        for k in range(1,len(P)-1): out.append(np.array([P[0],P[k],P[k+1]]))
    return np.array(out)
def mirror(T): M=T.copy(); M[:,:,0]*=-1; return np.concatenate([T,M[:,::-1]])
def save(T,fn,tex,q=88):
    P=T.reshape(-1,5); K,inv=np.unique(np.round(P,6),axis=0,return_inverse=True); i=inv.reshape(-1,3); i=i[(i[:,0]!=i[:,1])&(i[:,1]!=i[:,2])&(i[:,0]!=i[:,2])]
    print(fn,glbconv.write(fn,K[:,:3],K[:,3:],i,img,tex,q),K[:,:3].min(0).round(3),K[:,:3].max(0).round(3)); return K[:,:3],K[:,3:],i
# --- Mauerstück aus dem Mauerstumpf des Tores (gleiche Steine), gespiegelt = beide Enden sauber
W=.12; st=clip(T[T[:,:,0].min(1)<-.95+W+.01],0,-.95+W,-1); st[:,:,0]+=.95-W; wall=mirror(st)
H=st[:,:,1].max(); print('Stumpf H',H,len(st))
mw=.055; me=clip(clip(T[T[:,:,0].min(1)<-.95+mw+.01],0,-.95+mw,-1),1,H-.10,1); me[:,:,0]+=.95-mw; me[:,:,1]+=.095; me[:,:,2]*=.98; mer=mirror(me); print('Zinne',len(mer))
mauer=np.concatenate([wall,mer])
# --- Tor ohne Fallgitter
c=T[:,:,:3].mean(1); cu=T[:,:,3:].mean(1); mc=A[np.clip((cu[:,1]*2048).astype(int),0,2047),np.clip((cu[:,0]*2048).astype(int),0,2047)].mean(1)
g=(np.abs(T[:,:,0]).max(1)<.222)&(T[:,:,1].min(1)>.25)&(T[:,:,1].max(1)<.645)&(np.abs(T[:,:,2]).max(1)<.05); print('Gitter',g.sum())
tor=T[~g]; parts=[tor]
for cx in(-.905,-.76,.76,.905): m=mer.copy(); m[:,:,0]+=cx; parts.append(m)
tor=np.concatenate(parts)
B='/home/claude/wk/v11/models/antike/'
for f,x in(('steinmauer',mauer),('steintor',tor)):
    r=save(x,B+f+'.glb',1024); save(x,B+'niedrig/'+f+'.glb',512,82); look.splat(*r,img,'/tmp/'+f+'.png',yaws=(0,.7,3.5),pitch=.4)
A1=Image.open('/tmp/steinmauer.png'); B1=Image.open('/tmp/steintor.png'); C=Image.new('RGB',(1260,840)); C.paste(A1,(0,0)); C.paste(B1,(0,420)); C.save('/tmp/t2.png')
