import sys,os
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS=None
src,dst=sys.argv[1],sys.argv[2]
names=sorted(f[:-4] for f in os.listdir(src) if f.endswith('.jpg'))
thumbs=[]
for n in names:
    im=Image.open(os.path.join(src,n+'.jpg')); im.draft('RGB',(3072,1536)); im=im.convert('RGB').resize((3072,1536),Image.LANCZOS)
    im.save(os.path.join(dst,'lieu_'+n+'.jpg'),quality=60,progressive=True)
    # vignette : bande d'horizon centrale
    t=im.crop((768,450,2304,1218)).resize((240,120),Image.LANCZOS); t.save(os.path.join(dst,'th_'+n+'.jpg'),quality=72)
    thumbs.append((n,t))
cols=4;W,H=240,140
sheet=Image.new('RGB',(cols*W,((len(thumbs)+cols-1)//cols)*H),'white');d=ImageDraw.Draw(sheet)
for i,(n,t) in enumerate(thumbs):
    x,y=(i%cols)*W,(i//cols)*H;sheet.paste(t,(x,y));d.text((x+3,y+122),n,fill='black')
sheet.save(os.path.join(dst,'..','sheet.jpg'),quality=85)
