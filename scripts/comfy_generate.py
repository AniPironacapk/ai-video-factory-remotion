import argparse,json,time,urllib.request,urllib.parse
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--prompt',required=True)
p.add_argument('--output',required=True)
p.add_argument('--seed',type=int,default=42)
p.add_argument('--steps',type=int,default=12)
a=p.parse_args()
base='http://127.0.0.1:8188'
def call(path,data=None):
    req=urllib.request.Request(base+path,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})
    return urllib.request.urlopen(req,timeout=60).read()
def node(t,**kw): return {'class_type':t,'inputs':kw}
g={'1':node('CheckpointLoaderSimple',ckpt_name='v1-5-pruned-emaonly.safetensors'),'2':node('CLIPTextEncode',clip=['1',1],text=a.prompt),'3':node('CLIPTextEncode',clip=['1',1],text='blurry, distorted face, extra fingers, watermark, text'),'4':node('EmptyLatentImage',width=384,height=672,batch_size=1),'5':node('KSampler',model=['1',0],positive=['2',0],negative=['3',0],latent_image=['4',0],seed=a.seed,steps=a.steps,cfg=7,sampler_name='euler',scheduler='normal',denoise=1),'6':node('VAEDecode',samples=['5',0],vae=['1',2]),'7':node('SaveImage',images=['6',0],filename_prefix='factory')}
pid=json.loads(call('/prompt',{'prompt':g}))['prompt_id']
for _ in range(360):
    h=json.loads(call('/history/'+pid)).get(pid)
    if h:
        if h.get('status',{}).get('status_str')=='error': raise RuntimeError(h['status'])
        images=h.get('outputs',{}).get('7',{}).get('images',[])
        if images:
            im=images[0]; out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
            out.write_bytes(call('/view?'+urllib.parse.urlencode({k:im[k] for k in ('filename','subfolder','type')})))
            assert out.read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
            break
    time.sleep(5)
else: raise TimeoutError('Image generation timed out')
