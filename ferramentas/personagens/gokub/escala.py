# confere a escala: um quadro de cada folha lado a lado na escala final (altura em pé = 290)
import sys,json
from PIL import Image,ImageDraw
U=json.load(open('../U.json'));pick=json.load(open('../pick.json'))
ims=[]
for t,i in pick:
    im=Image.open(f'cut/{t}_{i}.png');k=290/U[t];ims.append((t,im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))))))
W=sum(im.width for _,im in ims)+10*len(ims);C=Image.new('RGB',(W,360),(110,130,110));d=ImageDraw.Draw(C);x=0
for t,im in ims:
    C.paste(im,(x,330-im.height),im);d.text((x,335),t,fill=(255,255,0));x+=im.width+10
d.line([(0,330-290),(W,330-290)],fill=(255,0,0));d.line([(0,330-290*.88),(W,330-290*.88)],fill=(255,180,0))
C.save(sys.argv[1])
