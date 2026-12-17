# TRELLIS-GLB -> Spiel-GLB: Textur als JPEG, optional Dreiecke über einer Höhe entfernen (Flammen)
import json,struct,io,sys,numpy as np
from PIL import Image
def read(p):
  b=open(p,'rb').read(); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+L]); bin0=20+L+8
  def acc(i):
    a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]; o=bin0+bv.get('byteOffset',0)+a.get('byteOffset',0)
    dt={5126:np.float32,5125:np.uint32,5123:np.uint16}[a['componentType']]; n={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]
    return np.frombuffer(b,dt,a['count']*n,o).reshape(-1,n) if n>1 else np.frombuffer(b,dt,a['count'],o)
  p=j['meshes'][0]['primitives'][0]
  pos=acc(p['attributes']['POSITION']).copy(); uv=acc(p['attributes']['TEXCOORD_0']).copy(); idx=acc(p['indices']).astype(np.int64).reshape(-1,3)
  bv=j['bufferViews'][j['images'][0]['bufferView']]; o=bin0+bv.get('byteOffset',0)
  img=Image.open(io.BytesIO(b[o:o+bv['byteLength']])).convert('RGB')
  return pos,uv,idx,img
def write(p,pos,uv,idx,img,tex=1024,q=85):
  used=np.unique(idx); remap=-np.ones(len(pos),np.int64); remap[used]=np.arange(len(used)); idx=remap[idx]; pos=pos[used].astype(np.float32); uv=uv[used].astype(np.float32)
  if img.size[0]!=tex: img=img.resize((tex,tex),Image.LANCZOS)
  jb=io.BytesIO(); img.save(jb,'JPEG',quality=q); jpg=jb.getvalue()
  it=np.uint16 if len(pos)<65536 else np.uint32
  parts=[pos.tobytes(),uv.tobytes(),idx.astype(it).tobytes(),jpg]; views=[]; off=0; binb=b''
  for d in parts:
    pad=(-len(binb))%4; binb+=b'\0'*pad; views.append({'buffer':0,'byteOffset':len(binb),'byteLength':len(d)}); binb+=d
  binb+=b'\0'*((-len(binb))%4)
  j={'asset':{'version':'2.0','generator':'Siles Empire glbconv'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
   'meshes':[{'primitives':[{'attributes':{'POSITION':0,'TEXCOORD_0':1},'indices':2,'material':0}]}],
   'materials':[{'pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicFactor':0,'roughnessFactor':1}}],
   'textures':[{'source':0,'sampler':0}],'samplers':[{'magFilter':9729,'minFilter':9987}],'images':[{'bufferView':3,'mimeType':'image/jpeg'}],
   'accessors':[{'bufferView':0,'componentType':5126,'count':len(pos),'type':'VEC3','min':pos.min(0).tolist(),'max':pos.max(0).tolist()},
     {'bufferView':1,'componentType':5126,'count':len(uv),'type':'VEC2'},
     {'bufferView':2,'componentType':5123 if it==np.uint16 else 5125,'count':idx.size,'type':'SCALAR'}],
   'bufferViews':[dict(v,**({'target':34962} if i<2 else {'target':34963} if i==2 else {})) for i,v in enumerate(views)],'buffers':[{'byteLength':len(binb)}]}
  js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*((-len(js))%4)
  out=struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(binb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(binb),0x004E4942)+binb
  open(p,'wb').write(out); return len(out),len(idx)
if __name__=='__main__':
  src,dst=sys.argv[1],sys.argv[2]; cut=float(sys.argv[3]) if len(sys.argv)>3 else None
  pos,uv,idx,img=read(src)
  if cut is not None:
    y=pos[:,1]; lo,hi=y.min(),y.max(); thr=lo+(hi-lo)*cut
    c=pos[idx][:,:,1].max(1); idx=idx[c<=thr]
  for tex,d in [(1024,dst),(512,dst.replace('/antike/','/antike/niedrig/'))]:
    print(d,write(d,pos,uv,idx,img,tex))

def decimate(pos,uv,idx,target):
  import subprocess,tempfile,os
  q=np.round(pos.astype(np.float64)*1e5).astype(np.int64); _,first,inv=np.unique(q,axis=0,return_index=True,return_inverse=True)
  inv=inv.reshape(-1); wp=pos[first].astype(np.float32); wf=inv[idx].astype(np.int32); cuv=uv[idx].astype(np.float32)
  keep=(wf[:,0]!=wf[:,1])&(wf[:,1]!=wf[:,2])&(wf[:,0]!=wf[:,2]); wf=wf[keep]; cuv=cuv[keep]
  d=tempfile.mkdtemp(); a=os.path.join(d,'i'); b=os.path.join(d,'o')
  with open(a,'wb') as f: f.write(struct.pack('<ii',len(wp),len(wf))); f.write(wp.tobytes()); f.write(wf.tobytes()); f.write(cuv.tobytes())
  subprocess.run(['/tmp/tool/qem',a,b,str(int(target))],check=True)
  r=open(b,'rb').read(); n=struct.unpack('<i',r[:4])[0]; rec=np.frombuffer(r,np.uint8,offset=4).reshape(n,36)
  ff=rec[:,:12].copy().view(np.int32).reshape(n,3); fu=rec[:,12:].copy().view(np.float32).reshape(n,3,2)
  key=np.concatenate([ff.reshape(-1,1).astype(np.float64), np.round(fu.reshape(-1,2)*1e6)],1)
  _,fi,ci=np.unique(key,axis=0,return_index=True,return_inverse=True)
  npos=wp[ff.reshape(-1)[fi]]; nuv=fu.reshape(-1,2)[fi]; nidx=ci.reshape(-1).reshape(n,3)
  return npos,nuv,nidx.astype(np.int64)

def decimate_vc(pos,uv,idx,img,target):
  # Verkleinern ohne Rücksicht auf Textur-Nähte, Farbe je Ecke aus der Textur
  import subprocess,tempfile,os
  q=np.round(pos.astype(np.float64)*1e5).astype(np.int64); _,first,inv=np.unique(q,axis=0,return_index=True,return_inverse=True)
  inv=inv.reshape(-1); wp=pos[first].astype(np.float32); wf=inv[idx].astype(np.int32); cuv=uv[idx].astype(np.float32)
  keep=(wf[:,0]!=wf[:,1])&(wf[:,1]!=wf[:,2])&(wf[:,0]!=wf[:,2]); wf=wf[keep]; cuv=cuv[keep]
  A=np.asarray(img.convert('RGB').resize((256,256),Image.BILINEAR)).astype(np.float32)/255
  cols=np.zeros((len(wp),3)); cnt=np.zeros(len(wp))
  px=np.clip((cuv[...,0]*255).astype(int),0,255); py=np.clip((cuv[...,1]*255).astype(int),0,255)
  np.add.at(cols,wf.reshape(-1),A[py.reshape(-1),px.reshape(-1)]); np.add.at(cnt,wf.reshape(-1),1)
  cols/=np.maximum(cnt,1)[:,None]; cols=cols**2.2   # sRGB -> linear
  d=tempfile.mkdtemp(); a=os.path.join(d,'i'); b=os.path.join(d,'o')
  with open(a,'wb') as f: f.write(struct.pack('<ii',len(wp),len(wf))); f.write(wp.tobytes()); f.write(wf.tobytes()); f.write(cuv.tobytes())
  subprocess.run(['/tmp/tool/qem',a,b,str(int(target)),'nouv'],check=True)
  r=open(b,'rb').read(); n=struct.unpack('<i',r[:4])[0]; rec=np.frombuffer(r,np.uint8,offset=4).reshape(n,36)
  ff=rec[:,:12].copy().view(np.int32).reshape(n,3)
  used=np.unique(ff); rm=-np.ones(len(wp),np.int64); rm[used]=np.arange(len(used))
  return wp[used],cols[used].astype(np.float32),rm[ff]
def write_vc(p,pos,col,idx):
  it=np.uint16 if len(pos)<65536 else np.uint32
  parts=[pos.astype(np.float32).tobytes(),col.astype(np.float32).tobytes(),idx.astype(it).tobytes()]; views=[]; binb=b''
  for d in parts:
    binb+=b'\0'*((-len(binb))%4); views.append({'buffer':0,'byteOffset':len(binb),'byteLength':len(d)}); binb+=d
  binb+=b'\0'*((-len(binb))%4)
  j={'asset':{'version':'2.0','generator':'Siles Empire glbconv'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
   'meshes':[{'primitives':[{'attributes':{'POSITION':0,'COLOR_0':1},'indices':2,'material':0}]}],'materials':[{'pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':1}}],
   'accessors':[{'bufferView':0,'componentType':5126,'count':len(pos),'type':'VEC3','min':pos.min(0).tolist(),'max':pos.max(0).tolist()},
     {'bufferView':1,'componentType':5126,'count':len(col),'type':'VEC3'},{'bufferView':2,'componentType':5123 if it==np.uint16 else 5125,'count':idx.size,'type':'SCALAR'}],
   'bufferViews':views,'buffers':[{'byteLength':len(binb)}]}
  js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*((-len(js))%4)
  open(p,'wb').write(struct.pack('<III',0x46546C67,2,12+8+len(js)+8+len(binb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(binb),0x004E4942)+binb)
  return len(idx)
