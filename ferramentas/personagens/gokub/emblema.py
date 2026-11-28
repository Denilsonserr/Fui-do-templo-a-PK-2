# v673: o dono não quer DOIS símbolos 悟 na roupa (fica com "cara de IA"). Procura os símbolos (disco branco com a letra escura
# dentro, cercado de laranja) em cada quadro recortado; se achar 2 ou mais, cobre os outros com o laranja da roupa e deixa só o
# da esquerda (o do peito). Uso (em work/): python3 ../emblema.py [tags...]  (guarda o original em cut/<x>.png.orig.png)
import numpy as np,glob,sys,json,os
from PIL import Image
from scipy import ndimage as nd
from scipy.signal import fftconvolve
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1];return (np.hypot(x,y)<=r).astype(float)
def ann(r0,r1):
    y,x=np.mgrid[-r1:r1+1,-r1:r1+1];d=np.hypot(x,y);return ((d>r0)&(d<=r1)).astype(float)
def find(a):
    rgb=a[...,:3].astype(float);al=a[...,3]>200;lum=rgb.mean(2);sat=rgb.max(2)-rgb.min(2);H=(a[...,3]>0).any(1).sum()
    orange=(rgb[...,0]>140)&(rgb[...,1]>40)&(rgb[...,1]<175)&(rgb[...,2]<100)&al
    wh=(lum>150)&(sat<70)&al;lab,k=nd.label(nd.binary_closing(wh,iterations=2));C=[]
    for i,sl in enumerate(nd.find_objects(lab)):
        h=sl[0].stop-sl[0].start;w=sl[1].stop-sl[1].start
        if not(H*.012<=max(h,w)<=H*.06) or not(.5<=w/max(1,h)<=2):continue
        f=nd.binary_fill_holes(lab[sl]==i+1)
        if f.mean()<.25 or (lum[sl][f]<100).mean()<.14:continue
        y0,y1,x0,x1=max(0,sl[0].start-8),sl[0].stop+8,max(0,sl[1].start-8),sl[1].stop+8
        ring=np.zeros_like(al);ring[y0:y1,x0:x1]=True;ring[sl]=False;ring&=al
        if ring.sum()<20 or orange[ring].mean()<.25:continue
        C.append([sl[0].start,sl[0].stop,sl[1].start,sl[1].stop,float((lum[sl][f]<100).mean()),float(orange[ring].mean()),int(f.sum())])
    G=[]
    for c in C:
        cy,cx=(c[0]+c[1])/2,(c[2]+c[3])/2
        for g in G:
            if np.hypot(cy-(g[0]+g[1])/2,cx-(g[2]+g[3])/2)<H*.045:g[0]=min(g[0],c[0]);g[1]=max(g[1],c[1]);g[2]=min(g[2],c[2]);g[3]=max(g[3],c[3]);g[4]=max(g[4],c[4]);g[5]=max(g[5],c[5]);g[6]+=c[6];break
        else:G.append(list(c))
    return [(g[6],(g[0]+g[1])//2,(g[2]+g[3])//2,max(g[1]-g[0],g[3]-g[2])//2+1,g[4],g[5]) for g in G]
def cover(a,y,x,r):
    H,W=a.shape[:2];FH=(a[...,3]>0).any(1).sum();r=max(r,int(FH*.024));yy,xx=np.mgrid[0:H,0:W];d=np.hypot(yy-y,xx-x)
    rgb=a[...,:3].astype(float);R,Gc,B=rgb[...,0],rgb[...,1],rgb[...,2];lum=rgb.mean(2);sat=rgb.max(2)-rgb.min(2)
    skin=(R>170)&(Gc>125)&(B>85)&(sat>=38);navy=(B>R+25)&(lum<140)&(lum>45)
    m=(d<=r*1.2)&(a[...,3]>0)&~skin&~navy
    ring=(d>r*1.3)&(d<=r*2.4)&(a[...,3]>200);rr=rgb[ring];ok=(rr[:,0]>140)&(rr[:,2]<110)&(rr[:,1]<180);col=np.median(rr[ok],0) if ok.sum()>5 else np.array([235,110,25.])
    out=rgb.copy();out[m]=col
    for _ in range(2):
        bl=np.stack([nd.uniform_filter(out[...,c],3) for c in range(3)],-1);out[m]=bl[m]
    a=a.copy();a[...,:3][m]=np.clip(out[m],0,255).astype(np.uint8);return a
if __name__=='__main__':
    # v673: a lista de quais símbolos cobrir foi conferida À MÃO (a busca automática achava punho/braço também): emblema_lista.json {quadro:[[y,x,r],...]}
    L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'emblema_lista.json')))
    for t,E in L.items():
        p=f'cut/{t}.png';o=p+'.orig.png';a=np.asarray(Image.open(o if os.path.exists(o) else p)).copy()
        if not os.path.exists(o):Image.fromarray(a).save(o)
        for y,x,r in E:a=cover(a,y,x,r)
        Image.fromarray(a).save(p)
    print(len(L),'quadros sem o símbolo repetido')
