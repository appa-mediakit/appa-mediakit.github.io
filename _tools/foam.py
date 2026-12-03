#!/usr/bin/env python3
"""Genera exellssior/assets/foam-corner.png: espuma de lavado realista (racimos de burbujas translúcidas,
huecos oscuros, chorreados) para la esquina superior derecha de la portada."""
import numpy as np, math, random
from PIL import Image, ImageFilter
random.seed(21); rng=np.random.default_rng(21)
W,H=1400,1100

def fbm(w,h,oct=5,seed=0):
    r=np.random.default_rng(seed); out=np.zeros((h,w)); amp=1; tot=0
    for o in range(oct):
        s=2**(o+2); g=r.random((h//s+2,w//s+2))
        im=Image.fromarray((g*255).astype('uint8')).resize((w+s*2,h+s*2),Image.BICUBIC).crop((s,s,w+s,h+s))
        out+=np.array(im,float)/255*amp; tot+=amp; amp*=.55
    return out/tot

yy,xx=np.mgrid[0:H,0:W].astype(float)
# densidad: alta en la esquina, borde irregular con "lenguas" y chorreados hacia abajo
d=np.hypot((W-xx)*.82,yy*1.05)
n=fbm(W,H,6,1)
dens=np.clip(1.25-d/560+(n-.5)*1.1,0,1)
# chorreados verticales
for x0 in rng.uniform(W*.5,W,9):
    w=rng.uniform(5,12); L=rng.uniform(180,420); y0=rng.uniform(220,320)
    gy=np.clip((y0+L-yy)/L,0,1)*np.clip((yy-y0+120)/120,0,1)
    gx=np.exp(-((xx-x0-np.sin(yy/60)*6)/(w*(.35+.65*gy)+1e-3))**2)
    dens=np.maximum(dens,gx*np.clip(gy*1.3,0,.9))
dens=np.clip(dens,0,1)

S=2; L=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
cache={}
def bub(R,a):
    k=(R,round(a,2))
    if k in cache: return cache[k]
    y,x=np.mgrid[-R:R+1,-R:R+1].astype(float); dd=np.hypot(x,y)/R; ins=dd<=1
    rim=np.clip((dd-.62)/.38,0,1)**1.3
    film=.10+.06*(1-dd)
    spec=np.exp(-(((x+.36*R)**2+(y+.4*R)**2)/(2*(R*.17)**2)))
    spec2=np.exp(-(((x-.32*R)**2+(y-.42*R)**2)/(2*(R*.1)**2)))*.5
    al=np.where(ins,np.clip(film+rim*.8+spec*1.0+spec2,0,1),0)*a
    lum=np.clip(.82+.18*spec+.1*rim,0,1)
    col=np.dstack([lum*246+6*np.sin(dd*9),lum*250+4*np.sin(dd*9+2),lum*255])
    im=Image.fromarray(np.dstack([np.clip(col,0,255),al*255]).astype('uint8'),'RGBA'); cache[k]=im; return im

def put(x,y,r,a):
    R=max(2,int(r*S)); L.alpha_composite(bub(R,a),(int(x*S)-R,int(y*S)-R))

# 1) velo cremoso suave (espuma fina) que sigue la densidad, con huecos
veil=np.clip((dens-.35)/.5,0,1)*(.55+.45*fbm(W,H,4,7))
# 2) miles de micro burbujas donde hay densidad
cnt=0
for _ in range(220000):
    x=rng.uniform(W*.25,W); y=rng.uniform(0,H)
    v=dens[int(y),int(x)]
    if rng.random()>v**1.4: continue
    r=rng.choice([rng.uniform(1.5,3.5)]*6+[rng.uniform(3.5,7)]*3+[rng.uniform(7,14)])
    put(x,y,r,min(1,.35+v*.75)); cnt+=1
    if cnt>16000: break
# 3) burbujas grandes sueltas en el borde
for _ in range(40000):
    x=rng.uniform(W*.2,W); y=rng.uniform(0,H); v=dens[int(y),int(x)]
    if .08<v<.45 and rng.random()<.02: put(x,y,rng.uniform(5,22),.9)
L=L.resize((W,H),Image.LANCZOS)
la=np.array(L).astype(float)
# componer velo + burbujas, con luz que cae desde arriba a la derecha
out=np.zeros((H,W,4))
light=np.clip(1.05-yy/H*.35-(W-xx)/W*.15,.6,1.05)
out[...,:3]=np.array([236,241,243])*light[...,None]
out[...,3]=veil*200
a2=la[...,3:]/255
out[...,:3]=out[...,:3]*(1-a2)+la[...,:3]*a2
out[...,3]=np.clip(out[...,3]+la[...,3]*(1-out[...,3]/255),0,255)
img=Image.fromarray(np.clip(out,0,255).astype('uint8'),'RGBA')
# sombra suave debajo
sh=Image.fromarray((np.clip(dens*1.2,0,1)*150).astype('uint8')).filter(ImageFilter.GaussianBlur(26))
base=Image.new('RGBA',(W,H),(0,0,0,0)); s=Image.new('RGBA',(W,H),(0,0,0,0)); s.putalpha(sh)
base.alpha_composite(s,(-14,22)); base.alpha_composite(img)
base.save('exellssior/assets/foam-corner.png',optimize=True); print('burbujas',cnt)
