import sys,glob,os
from PIL import Image,ImageDraw
tags=sys.argv[1].split(',');out=sys.argv[2];cell=150;rows=[]
for t in tags:
    fs=sorted(glob.glob(f'cut/{t}_*.png'),key=lambda p:int(p.split('_')[-1].split('.')[0]));rows.append((t,fs))
W=max(len(f) for _,f in rows)*cell+40;H=len(rows)*cell
C=Image.new('RGB',(W,H),(120,140,120));d=ImageDraw.Draw(C)
for r,(t,fs) in enumerate(rows):
    d.text((2,r*cell+2),t,fill=(255,255,0))
    for i,p in enumerate(fs):
        im=Image.open(p);im.thumbnail((cell-6,cell-6));C.paste(im,(40+i*cell,r*cell+3),im);d.text((40+i*cell,r*cell+cell-12),str(i),fill=(255,255,255))
C.save(out)
