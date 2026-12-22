# python3 schneiden.py bild.jpg START REIHEN SPALTEN  -> antike/kNNN.webp (320x320, wie Steinzeit)
import sys,os,numpy as np
from PIL import Image
f,st,R,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); os.makedirs('antike',exist_ok=True)
im=np.asarray(Image.open(f).convert('RGB')).astype(np.float32); H,W=im.shape[:2]
bg=np.median(im[:6].reshape(-1,3),0); print('Hintergrund',bg,im.shape)
from PIL import ImageFilter
m=(np.minimum(im[...,0],im[...,2])-im[...,1])/(min(bg[0],bg[2])-bg[1])   # Magenta-Anteil 0..1
st0=Image.fromarray(((m>(float(sys.argv[5]) if len(sys.argv)>5 else .45))*255).astype(np.uint8)); band=np.asarray(st0.filter(ImageFilter.MaxFilter(9)))>0   # nur 4 Punkte rund um den Hintergrund bearbeiten – lila Stoffe innen bleiben
a=np.where(band,np.where(m>.9,0,1-np.clip(m,0,1)),1.); sp=np.where(band,np.clip(m,0,1)*255,0)
rgb=im.copy(); rgb[...,0]-=sp; rgb[...,2]-=sp   # danach ist der Rand schon mit der Deckkraft vormultipliziert
rgb=np.minimum(rgb,a[...,None]*255)
rgb=np.clip(rgb,0,255); n=0
for r in range(R):
    for c in range(C):
        y0,y1,x0,x1=[round(v) for v in (r*H/R,(r+1)*H/R,c*W/C,(c+1)*W/C)]; y0+=3*(r>0); A=a[y0:y1,x0:x1]
        ys=np.where((A>.5).sum(1)>2)[0]; xs=np.where((A>.5).sum(0)>2)[0]; t,b,l,q=ys[0],ys[-1]+1,xs[0],xs[-1]+1
        rand=[int((A[0]>.5).sum()),int((A[-1]>.5).sum()),int((A[:,0]>.5).sum()),int((A[:,-1]>.5).sum())]
        P=np.dstack([rgb[y0:y1,x0:x1],A*255])[t:b,l:q]; S=max(b-t,q-l)
        # vormultipliziert vergrößern, unten bündig, seitlich mittig
        k=320/S*.98; w,h=round((q-l)*k),round((b-t)*k)
        ch=[np.asarray(Image.fromarray(P[...,i].astype(np.float32)).resize((w,h),Image.LANCZOS)) for i in range(4)]; al=np.clip(ch[3],0,255); d=np.maximum(al/255,1e-3)
        o=np.zeros((320,320,4),np.uint8); X=(320-w)//2; o[320-h:,X:X+w]=np.dstack([np.clip(ch[i]/d,0,255) for i in range(3)]+[al]).astype(np.uint8)
        Image.fromarray(o).save(f'antike/k{st+n:03d}.webp',quality=90); print(st+n,(q-l,b-t),rand,end=' | '); n+=1
B=Image.new('RGB',(C*200,R*200),(70,78,70))
for i in range(n):
    k=Image.open(f'antike/k{st+i:03d}.webp').resize((196,196)); B.paste(k,(i%C*200,i//C*200),k)
B.save('pruefen.png')
