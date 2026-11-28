# v672: recorte das folhas do GOKU (normal n01..n14) e GOKU SUPER SAIYAJIN BLUE (b01..b14). Fundo branco. (copiado do seg_al.py do Alucard)
# Uso (na pasta work/): python3 ../seg_gb.py [tags...]  -> cut/<tag>_<i>.png + .y.npy
import numpy as np,os,sys
from PIL import Image
from scipy import ndimage as nd
from skimage.segmentation import watershed
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'poses')
GRID={'n01':(1,1),'n02':(1,5),'n03':(1,5),'n04':(1,5),'n05':(1,6),'n06':(1,6),'n07':(1,5),'n08':(1,5),'n09':(1,5),'n10':(1,5),'n11':(1,5),'n12':(1,6),'n13':(1,6),'n14':(2,8),'n15':(1,5),
      'b01':(1,1),'b02':(1,5),'b03':(1,5),'b04':(1,5),'b05':(1,6),'b06':(1,6),'b07':(1,5),'b08':(2,6),'b09':(1,5),'b10':(1,5),'b11':(1,5),'b12':(1,5),'b13':(1,5),'b14':(2,8),'b15':(1,5)}
FX={'b05','b06','b07','b09'}   # folhas com brilho azul (vira semi-transparente; o cabelo azul fica opaco)
os.makedirs('cut',exist_ok=True)
def border_lab(bgish):
    lab,k=nd.label(bgish);border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0};return np.isin(lab,list(border))
def unlabel(tag,rgb):
    # super combo: tira os números (n14: caixa preta com número branco no canto de cima; b14: número preto em itálico embaixo)
    lum=rgb.mean(2);H,W=lum.shape
    if tag=='n14':
        lab,k=nd.label(lum<70)
        for i,sl in enumerate(nd.find_objects(lab)):
            h=sl[0].stop-sl[0].start;w=sl[1].stop-sl[1].start;fill=(lab[sl]==i+1).mean()
            if 14<=h<=52 and 30<=w<=120 and fill>.3 and (sl[0].start<60 or abs(sl[0].start-H/2)<60):
                rgb[sl[0].start-3:sl[0].stop+3,sl[1].start-3:sl[1].stop+3]=255
    if tag=='b14':
        for y0,y1 in ((318,362),(672,H)):
            band=(lum[y0:y1]<120);lab,k=nd.label(nd.binary_dilation(band,iterations=3))
            for i,sl in enumerate(nd.find_objects(lab)):
                w=sl[1].stop-sl[1].start
                if w<80:
                    sub=rgb[y0:y1][sl];sub[...]=255
    return rgb
def alpha(tag):
    im=Image.open(os.path.join(SRC,tag+'.png'));a=np.asarray(im.convert('RGBA')).astype(float)
    if (a[...,3]<10).mean()>.2:  # v673: folha já com fundo transparente
        a[...,:3]=np.where(a[...,3:]<10,255,a[...,:3]);return a
    a[...,:3]=unlabel(tag,a[...,:3].copy())
    rgb=a[...,:3];mn=rgb.min(2);mx=rgb.max(2);sat=mx-mn;lum=rgb.mean(2)
    bgish=(mn>=226)&(sat<=16)
    bg=border_lab(bgish)
    lab,k=nd.label(bgish&~bg)
    if k:
        szs=nd.sum(np.ones_like(mn),lab,range(1,k+1));mm=nd.mean(mn,lab,range(1,k+1))
        hole=[i+1 for i in range(k) if szs[i]>350 and mm[i]>=246]
        bg|=np.isin(lab,hole)
    al=np.where(bg,0.,1.)
    band=nd.binary_dilation(bg,iterations=3)&~bg
    A=np.clip(np.max((255-rgb)/255.,axis=-1),0,1)
    if tag in FX:
        core=nd.binary_fill_holes(nd.binary_dilation(lum<90,iterations=2))
        eff=(sat>45)&(lum>110)&(rgb[...,2]-rgb[...,1]>15)&~core
    else:eff=np.zeros_like(bg)
    sel=(band|eff)&~bg
    al[sel]=np.minimum(1,A[sel]*1.25)
    safe=np.maximum(al,1e-3)[...,None]
    col=np.where(sel[...,None],np.clip((rgb-(1-al[...,None])*255)/safe,0,255),rgb)
    return np.dstack([col,al*255])
def rows_of(al,nr):
    if nr==1:return [(0,al.shape[0])]
    rs=nd.uniform_filter1d((al>20).sum(1).astype(float),9);H=al.shape[0];lo,hi=int(H*.35),int(H*.65);ym=lo+int(np.argmin(rs[lo:hi]));return [(0,ym),(ym,H)]
def run(tag):
    nr,N=GRID[tag];a=alpha(tag);H,W=a.shape[:2]
    for ri,(y0,y1) in enumerate(rows_of(a[...,3],nr)):
        A=a[y0:y1];rgb=A[...,:3];al=A[...,3]/255.;m=al>.06;cw=W/N
        sat=rgb.max(2)-rgb.min(2);eff=(sat>60)&(al<.95)&(rgb[...,2]-rgb[...,1]>25)
        body=(al>.6)&~eff
        er=nd.binary_erosion(body,iterations=4);lab,k=nd.label(er);sz=nd.sum(er,lab,range(1,k+1));com=nd.center_of_mass(er,lab,range(1,k+1))
        mk=np.zeros(m.shape,np.int32)
        for c in range(N):
            cand=[i for i in range(k) if c*cw<=com[i][1]<(c+1)*cw]
            if not cand:
                S=np.zeros_like(m);S[:, int((c+.4)*cw):int((c+.6)*cw)]=True;S&=m
                if not S.any():print('VAZIO',tag,ri,c);continue
                mk[S]=c+1;continue
            i=max(cand,key=lambda q:sz[q]);mk[lab==i+1]=c+1
        lum=rgb.mean(2);cost=nd.gaussian_filter(255-lum,1.0)*(al>.5)+(al<=.5)*300
        ws=watershed(cost,mk,mask=m)
        col=np.clip((np.arange(W)//cw).astype(int),0,N-1)+1
        own=np.where(ws>0,ws,np.broadcast_to(col,(y1-y0,W)))*m
        for n in range(N):
            M=own==n+1
            lb,kk=nd.label(M)
            if kk==0:print('SEM',tag,ri,n);continue
            szs=nd.sum(M,lb,range(1,kk+1));cm=nd.center_of_mass(M,lb,range(1,kk+1));big=int(np.argmax(szs))
            keep=[i+1 for i in range(kk) if szs[i]>=max(60,szs.max()*.01) and (i==big or (n-.15)*cw<=cm[i][1]<=(n+1.15)*cw)]
            M=np.isin(lb,keep)
            ys,xs=np.where(M);Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            o=np.dstack([rgb[Y0:Y1,X0:X1],(al*M)[Y0:Y1,X0:X1]*255]).clip(0,255).astype(np.uint8)
            idx=ri*N+n;Image.fromarray(o,'RGBA').save(f'cut/{tag}_{idx}.png');np.save(f'cut/{tag}_{idx}.y.npy',np.array([Y0+y0,Y1+y0,X0,X1]))
    print(tag,end=' ',flush=True)
for t in GRID:
    if len(sys.argv)>1 and t not in sys.argv[1:]:continue
    run(t)
print()
