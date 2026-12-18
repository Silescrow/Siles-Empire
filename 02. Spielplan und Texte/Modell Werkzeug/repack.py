# Meshy-Reiter (Skelett + Animation) verkleinern: nur Grundfarbe als JPEG, Normal/Metall raus; Mesh, Skelett, Animationen bleiben
import json,struct,io,sys
from PIL import Image
src,dst,size=sys.argv[1],sys.argv[2],int(sys.argv[3])
b=open(src,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L]); bin0=20+L+8; BIN=b[bin0:bin0+struct.unpack('<I',b[20+L:24+L])[0]]
m=j['materials'][0]; base=j['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']
m.pop('normalTexture',None); m['pbrMetallicRoughness'].pop('metallicRoughnessTexture',None); m['pbrMetallicRoughness']['metallicFactor']=0; m['pbrMetallicRoughness']['roughnessFactor']=1
def jpg(im,q=85): o=io.BytesIO(); im.save(o,'JPEG',quality=q); return o.getvalue()
tiny=jpg(Image.new('RGB',(4,4),(128,128,255)))
out=bytearray(); newviews=[]
for vi,bv in enumerate(j['bufferViews']):
    data=BIN[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']]
    imgs=[k for k,im in enumerate(j['images']) if im.get('bufferView')==vi]
    if imgs:
        k=imgs[0]
        if k==base: im=Image.open(io.BytesIO(data)).convert('RGB').resize((size,size),Image.LANCZOS); data=jpg(im)
        else: data=tiny
        j['images'][k]['mimeType']='image/jpeg'
    while len(out)%4: out.append(0)
    nb=dict(bv); nb['byteOffset']=len(out); nb['byteLength']=len(data); out+=data; newviews.append(nb)
while len(out)%4: out.append(0)
j['bufferViews']=newviews; j['buffers']=[{'byteLength':len(out)}]
js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*((4-len(js)%4)%4)
g=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(out))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(out),0x004E4942)+bytes(out)
open(dst,'wb').write(g); print(dst,len(g)//1024,'KB')
