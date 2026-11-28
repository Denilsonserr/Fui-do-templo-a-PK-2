# v672: montagem do GOKU (sid gb, forma normal) e GOKU SUPER SAIYAJIN BLUE (sid gbf). Copiado do build_al.py do Alucard (lógica do Yuta).
# Uso (na pasta work/ com cut/): python3 ../build_gb.py [ai]   ("ai" = Real-ESRGAN 2x antes de reduzir)
# Folhas que só vieram no Blue (tomar golpe/cair = b08, pulo = b03) são usadas no normal com o cabelo pintado de PRETO (tags h08/h03).
import json,numpy as np,os,hashlib,sys,time
sys.path.insert(0,'/home/claude/fui-do-templo-a-pk-2/ferramentas/ia');import esr
from PIL import Image,ImageFilter
AI=len(sys.argv)>1 and sys.argv[1]=='ai';T0=time.time()
OUT='/home/claude/fui-do-templo-a-pk-2/www/a';TGT=290.0;RES=2.6
U=json.load(open('../U.json'))
NF={'n15':5,'b15':5,'n01':1,'n02':5,'n03':5,'n04':5,'n05':6,'n06':6,'n07':5,'n08':5,'n09':5,'n10':5,'n11':5,'n12':6,'n13':6,'n14':16,
    'b01':1,'b02':5,'b03':5,'b04':5,'b05':6,'b06':6,'b07':5,'b08':12,'b09':5,'b10':5,'b11':5,'b12':5,'b13':5,'b14':16}
ROWS={t:(2 if t in ('n14','b14','b08') else 1) for t in NF}
SRCT={'h08':'b08','h03':'b03'}
def G(t,ix):return [(t,i) for i in ix]
def anims(p):
    n=p=='n';T=lambda a,b:a if n else b
    S03,S05=('h03' if n else 'b03'),('h08' if n else 'b08')
    return {'relax':G(T('n15','b15'),[0,1,2,3,4,3]),'gin':G(T('n15','b15'),[0,1,2,3,4]),'idle':G(T('n15','b15'),range(5)),
     'walk':G(T('n02','b02'),[0,1,2,3,4,0,1,2]),'run':G(T('n10','b04'),[0,1,2,3,4,0,1,2]),
     'dashf':G(T('n13','b13'),[1,2,3,4,5,5,5,5] if n else [1,2,3,4,4,4,4,4]),'dash2':G(T('n07','b13'),[1,2,3,4,4,4,4,4]),
     'dashb':G(S03,[0,1,1,3,3,3,3,3]),'dodge':G(S03,[0,1,1,3,3,3,3,3]),
     'jab':G(T('n03','b05'),[0,1,2,3,3,3,4,4] if n else [0,1,2,3,3,3,5,5]),
     'cross':G(T('n04','b05'),[1,2,3,3,3,3,4,4] if n else [2,3,4,4,4,4,5,5]),
     'jab2':G(T('n14','b14'),[1,2,3,3,3,4,4,4] if n else [2,3,3,3,3,4,4,4]),
     'str':G(T('n04','b05'),[2,3,3,3,3,3,4,4] if n else [3,4,4,4,4,4,5,5]),
     'upper':G(T('n14','b14'),[11,12,12,12,12,13,14,14] if n else [10,11,11,11,11,11,15,15]),
     'kick':G(T('n05','b06'),[0,1,2,3,3,3,5,5]),'hkick':G(T('n05','b06'),[1,2,3,4,4,4,5,5]),
     'kick2':G(T('n06','b14'),[1,2,3,4,4,4,5,5] if n else [6,7,7,7,7,8,8,8]),
     'kick3':G(T('n06','b14'),[2,3,4,4,4,4,5,5] if n else [12,12,12,12,13,13,15,15]),
     'sweep':G(T('n14','b14'),[8,9,9,9,9,9,10,10] if n else [9,9,9,9,9,9,15,15]),
     'block':G(T('n09','b07'),[1,2,3,4,4,4,4,4]),'cblock':G(T('n12','b09'),[3,4,5,5,5,5,5,5] if n else [2,3,4,4,4,4,4,4]),
     'crouch':G(T('n12','b10'),[2,3,4,4,4,4,4,4] if n else [1,2,3,3,3,3,3,3]),
     'hit':G(S05,[0,1,2,2,2,1,0,0]),'hhit':G(S05,[1,2,3,3,3,2,1,0]),'launch':G(S05,[3,4,4,5,5,5]),'fall':G(S05,[5,5,6,6,6]),'drop':G(S05,[9,10,11]),
     'getup':G(S05,[8,7])+G(T('n12','b10'),[4,3,1] if n else [3,2,0])+G(T('n03','b05'),[0,0]),
     'win':G(T('n08','b12'),[0,1,2,3,4,4,4,4]),'lose':G(S05,[0,2,4,6,8,10,11,11]),
     'pw':G(T('n08','b12'),[0,1,2,3,4,4,4,4]),'ki1':G(T('n11','b11'),[0,1,2,3,4,4,4,4]),'ki2':G(T('n11','b11'),[4]*8),
     'seals':G(T('n08','b12'),[4]*8),'subst':G(S03,[0,1,2,3,3,3]),
     'palm':G(T('n11','b05'),[3,4,4,4,4,4,4,4] if n else [4,4,4,4,4,4,5,5]),'roxo':G(T('n06','b06'),[1,2,3,4,4,5]),
     'cmb':G(T('n14','b14'),range(16)),'cmb1':G(T('n14','b14'),range(16)),
     'jumpv':G(S03,[0,1,2,2,2,2,2,2]),'jumpd':G(S03,[0,1,2,3,3,3,3,3]),'hover':G(S03,[2]*6),'land':G(S03,[4]*8),
     'ajab':G(S03,[1])+G(T('n04','b05'),[3,3,3,3,3])+G(S03,[2,2]),'akick':G(S03,[1])+G(T('n06','b06'),[4,4,4,4])+G(S03,[2,2,2]),
     'rkY':G(T('n03','b05'),range(5)),'rka':G(T('n03','b05'),range(5)),'rkb':G(T('n03','b05'),range(5)),'rkp':G(T('n03','b05'),range(5)),
     'pose':G(T('n01','b01'),[0]),
     # Kamehameha: carrega (ki1) e solta (kame) — o raio é desenhado no jogo
     'kame':G(T('n11','b11'),[0,1,2,2,3,4,4,4,4,4])}
AIR={'jumpv','jumpd','hover','ajab','akick'}
def hair_black(im):
    a=np.asarray(im).astype(float);r,g,b=a[...,0],a[...,1],a[...,2];lum=(r+g+b)/3
    m=(b>r+35)&(g>r+15)&(a[...,3]>0)
    v=np.clip((lum-60)*.32,8,90);o=a.copy()
    for c in range(3):o[...,c]=np.where(m,v,a[...,c])
    return Image.fromarray(o.astype(np.uint8),'RGBA')
def load_cut(t,i):
    s=SRCT.get(t,t);im=Image.open(f'cut/{s}_{i}.png');y=np.load(f'cut/{s}_{i}.y.npy')
    if t in SRCT:im=hair_black(im)
    return im,y
GL={}
def gl(t,i):
    s=SRCT.get(t,t);per=NF[s]//ROWS[s];r=i//per
    if (s,r) not in GL:GL[(s,r)]=max(np.load(f'cut/{s}_{j}.y.npy')[1] for j in range(r*per,(r+1)*per))
    return GL[(s,r)]
def sv(arr):
    im=Image.fromarray(arr.clip(0,255).astype(np.uint8),'RGBA');h=hashlib.md5(im.tobytes()).hexdigest()[:14];p=f'{OUT}/{h}.webp'
    if not os.path.exists(p):im.save(p,'WEBP',quality=90,alpha_quality=92,method=6)
    return f'a/{h}.webp'
def anchor(a,air,lying):
    al=a[...,3]>140;ys=np.where(al.any(1))[0];top,bot=ys.min(),ys.max()
    if lying:return (np.where(al)[1]).mean()
    if air:hb=al[top:top+int((bot-top)*.2)];return np.where(hb)[1].mean()
    band=al[int(top+(bot-top)*.55):int(top+(bot-top)*.75)];return np.median(np.where(band)[1]) if band.any() else a.shape[1]/2
def idle_img(t,i):
    im=Image.open(f'cut/{t}_0.png');w,h=im.size;s=1+.012*np.sin(i/6*2*np.pi);hh=round(h*s);return im.resize((w,hh),Image.LANCZOS),hh-h
cache={};CF=f'cache_{"ai" if AI else "fast"}.json'
if os.path.exists(CF):
    for k_,v_ in json.load(open(CF)).items():t_,i_,a_=k_.split(',');cache[(t_,int(i_),bool(int(a_)))]=v_
def frame(t,i,air):
    key=(t,i,air)
    if key in cache:return cache[key]
    if t in ('id','idb'):
        tt,ii=('n03' if t=='id' else 'b05'),0;y0,y1,x0,x1=np.load(f'cut/{tt}_0.y.npy');im,dh=idle_img(tt,i);y0-=dh
    else:
        im,(y0,y1,x0,x1)=load_cut(t,i);tt,ii=t,i
    a=np.asarray(im).astype(int);lying=(SRCT.get(tt,tt)=='b08' and ii>=7)
    ax=anchor(a,air,lying);ay=(y1-y0) if air else (gl(tt,ii)-y0)
    k=TGT/U[tt];gw,gh=im.width*k,im.height*k;W,H=round(gw*RES),round(gh*RES)
    o=(esr.sr_rgba(im,2) if AI else im).resize((W,H),Image.LANCZOS)
    if AI:o=o.filter(ImageFilter.UnsharpMask(radius=1.0,percent=45,threshold=2))
    al=a[...,3]>40;cols=np.where(al.any(0))[0];rx=cols.max();ry=np.where(al[:,max(0,rx-4):rx+1].any(1))[0].mean()
    fr={'w':round(gw,1),'h':round(gh,1),'ax':round(ax*k,1),'ay':round(ay*k,1),'rx':round((rx-ax)*k),'ry':round((ay-ry)*k),'src':sv(np.asarray(o).astype(float))}
    cache[key]=fr
    if len(cache)%5==0:
        print(t,i,len(cache),round(time.time()-T0),flush=True);json.dump({f'{k_[0]},{k_[1]},{int(k_[2])}':v for k_,v in cache.items()},open(CF,'w'))
    return fr
J={sid:{an:[frame(t,i,an in AIR) for t,i in L] for an,L in anims(p).items()} for sid,p in (('gb','n'),('gbf','b'))}
json.dump(J,open('../build/gb_ai.json' if AI else '../build/gb_fast.json','w'),separators=(',',':'))
json.dump({f'{k_[0]},{k_[1]},{int(k_[2])}':v for k_,v in cache.items()},open(CF,'w'))
print('DONE',len(cache),round(time.time()-T0))
