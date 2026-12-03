#!/usr/bin/env python3
"""Genera exellssior/assets/foam-corner.png: espuma de lavado realista (burbujas sombreadas) para la esquina de la portada."""
import numpy as np, math, random
from PIL import Image, ImageFilter
random.seed(5); np.random.seed(5)
W,H=1400,1100; S=2
def edge_at(a): return 520+70*math.sin(a*3+.7)+45*math.sin(a*7+2)+22*math.sin(a*15)
def inside_t(x,y):
    a=math.atan2(y,(W-x)+1e-6); d=math.hypot(W-x,y*1.18); e=edge_at(a); return (e-d)/e, e
cache={}
def sprite(R,kind):
    k=(R,kind)
    if k in cache: return cache[k]
    yy,xx=np.mgrid[-R:R+1,-R:R+1].astype(float); d=np.hypot(xx,yy)/R; ins=d<=1
    if kind=='cell':   # micro-burbuja de la masa de espuma: casi opaca, sombreada
        shade=.78+.22*np.clip(1-((xx+.35*R)**2+(yy+.35*R)**2)/(R*R*1.4),0,1)
        rim=np.clip((d-.82)/.18,0,1)
        lum=np.clip(shade-.18*rim,0,1)
        spec=np.exp(-(((xx+.38*R)**2+(yy+.4*R)**2)/(2*(R*.18)**2)))
        lum=np.clip(lum+spec*.35,0,1)
        a=np.where(ins,.97-.35*rim,0)
        col=np.dstack([lum*248,lum*251,lum*253])
    else:              # burbuja transparente con borde iridiscente y reflejo
        rim=np.clip((d-.7)/.3,0,1)**1.5; core=.08+.1*(1-d)
        spec=np.exp(-(((xx+.38*R)**2+(yy+.42*R)**2)/(2*(R*.15)**2)))
        spec2=np.exp(-(((xx-.3*R)**2+(yy-.48*R)**2)/(2*(R*.09)**2)))*.6
        a=np.where(ins,np.clip(core+rim*.9+spec+spec2,0,1),0)
        col=np.dstack([235+20*np.sin(d*10),243+12*np.sin(d*10+2.1),250+5*np.sin(d*10+4.2)])
    img=Image.fromarray(np.dstack([np.clip(col,0,255),a*255]).astype('uint8'),'RGBA'); cache[k]=img; return img
L=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
# sombra de la masa
mask=Image.new('L',(W,H),0); m=np.zeros((H,W))
yy,xx=np.mgrid[0:H,0:W]
A=np.arctan2(yy,(W-xx)+1e-6); D=np.hypot(W-xx,yy*1.18)
E=520+70*np.sin(A*3+.7)+45*np.sin(A*7+2)+22*np.sin(A*15)
body=np.clip((E-D)/40,0,1)
# relleno base (para que no se vea fondo entre celdas)
base=np.zeros((H,W,4)); base[...,0]=232; base[...,1]=238; base[...,2]=240; base[...,3]=np.clip((E-D-25)/40,0,1)*255
cells=[]
for _ in range(90000):
    x=random.uniform(W*.2,W); y=random.uniform(0,H*.85); t,e=inside_t(x,y)
    if t<-.02: continue
    r=random.uniform(3,7)+ (random.random()<.25)*random.uniform(4,10)
    cells.append((x,y,r,'cell'))
    if len(cells)>9000: break
big=[]
for _ in range(60000):
    x=random.uniform(W*.15,W); y=random.uniform(0,H*.9); t,e=inside_t(x,y)
    if -.25<t<.15 and random.random()<.06: big.append((x,y,random.uniform(4,16)*(1+.8*random.random()),'bub'))
    elif t>=.15 and random.random()<.012: big.append((x,y,random.uniform(10,30),'bub'))
    if len(big)>700: break
for x,y,r,k in sorted(cells,key=lambda c:c[1]):
    R=max(2,int(r*S)); L.alpha_composite(sprite(R,k),(int(x*S)-R,int(y*S)-R))
for x,y,r,k in sorted(big,key=lambda c:-c[2]):
    R=max(2,int(r*S)); L.alpha_composite(sprite(R,k),(int(x*S)-R,int(y*S)-R))
L=L.resize((W,H),Image.LANCZOS)
out=Image.new('RGBA',(W,H),(0,0,0,0))
sh=Image.fromarray((body*170).astype('uint8')).filter(ImageFilter.GaussianBlur(30)); s=Image.new('RGBA',(W,H),(0,0,0,0)); s.putalpha(sh)
out.alpha_composite(s,(-22,30))
out.alpha_composite(Image.fromarray(base.astype('uint8'),'RGBA').filter(ImageFilter.GaussianBlur(3)))
out.alpha_composite(L)
# luz: más brillo hacia la esquina, sombra suave hacia el borde inferior-izquierdo
arr=np.array(out).astype(float); g=np.clip(1.08-D/(E+1)*.35,0.7,1.08)
arr[...,:3]=np.clip(arr[...,:3]*g[...,None],0,255)
Image.fromarray(arr.astype('uint8'),'RGBA').save('exellssior/assets/foam-corner.png',optimize=True)
print(len(cells),len(big))
