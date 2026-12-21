import json,os,subprocess,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
raw='/root/ph/raw2';out='/root/ph/out5'
for line in open('/root/ph/scripts/new_lieux2.txt',encoding='utf-8'):
    n=line.split('|')[0].strip()
    if not n or os.path.exists(f'{out}/th_{n}.jpg'):continue
    info=json.loads(subprocess.check_output(['curl','-s',f'https://api.polyhaven.com/files/{n}']))
    url=info['tonemapped']['url'];p=f'{raw}/{n}.jpg'
    subprocess.run(['curl','-s','-o',p,url],check=True)
    im=Image.open(p);im.draft('RGB',(4096,2048));im=im.convert('RGB').resize((3072,1536),Image.LANCZOS)
    im.save(f'{out}/lieu_{n}.jpg',quality=78,progressive=True)
    im.crop((768,450,2304,1218)).resize((240,120),Image.LANCZOS).save(f'{out}/th_{n}.jpg',quality=72)
    os.remove(p);print('ok',n,os.path.getsize(f'{out}/lieu_{n}.jpg')//1024,'Ko',flush=True)
