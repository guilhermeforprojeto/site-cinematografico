# Gera a sequência de quadros da demo (chocolate líquido) sem IA de vídeo: metaballs com luz.
# Uso: cd exemplo && python gerar_quadros.py   (precisa de numpy e pillow)
import os; os.makedirs("quadros", exist_ok=True)
import numpy as np, math
from PIL import Image
W,H,N=960,540,120
ys,xs=np.mgrid[0:H,0:W].astype(np.float32)
def field(balls):
    f=np.zeros((H,W),np.float32)
    for (x,y,r) in balls:
        R=r*2.0
        d2=((xs-x)**2+(ys-y)**2)/(R*R)
        f+=np.clip(1-d2,0,None)**3
    return f
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
cx,cy=W*0.62,H*0.52
def cena(i):
    t=i/(N-1); choc=[]; gold=[]
    if t<0.42:   # jato contínuo descendo e formando a poça
        p=ease(t/0.42)
        fundo=lerp(H*0.2,H*0.82,min(1,t/0.18))
        espess=lerp(30,14,p)
        n=70
        for k in range(n):
            y=lerp(-60,fundo,k/(n-1))
            choc.append((cx+math.sin(k*0.6+t*30)*3,y,espess*(0.85+0.15*math.sin(k+t*40))))
        pool=lerp(0,120,ease((t-0.12)/0.3))
        if pool>1:
            for k in range(7):
                choc.append((cx+(k-3)*pool*0.40,H*0.80,pool*0.46))
    elif t<0.74:  # a poça sobe e vira esfera
        p=ease((t-0.42)/0.32)
        esp=lerp(14,0,min(1,p*1.6))
        if esp>0.5:
            for k in range(40): choc.append((cx,lerp(-60,H*0.6,k/39)*(1-p),esp))
        for k in range(7):
            x=lerp(cx+(k-3)*48,cx+(k-3)*9,p); y=lerp(H*0.80,cy,p)
            choc.append((x,y,lerp(55,78,p)))
    else:         # a esfera se abre e mostra o recheio dourado
        p=ease((t-0.74)/0.26)
        gap=lerp(0,330,p)
        for s in (-1,1):
            for k in range(4):
                choc.append((cx+s*(gap*0.5+34)+s*(k%2)*16,cy+(k-1.5)*34,lerp(80,70,p)))
        gold.append((cx,cy,lerp(20,70,p)))
    return choc,gold
L=np.array([-0.45,-0.7,0.55]);L/=np.linalg.norm(L)
V=np.array([0,0,1.0]);Hv=L+V;Hv/=np.linalg.norm(Hv)
def render(f,base,hi):
    h=np.sqrt(np.clip(f-0.30,0,None))
    gy,gx=np.gradient(h)
    k=90.0
    nx,ny,nz=-gx*k,-gy*k,np.ones_like(f)
    n=np.sqrt(nx*nx+ny*ny+nz*nz);nx/=n;ny/=n;nz/=n
    dif=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)
    spe=np.clip(nx*Hv[0]+ny*Hv[1]+nz*Hv[2],0,1)**18
    fres=(1-nz)**3
    rgb=(np.array(base)[None,None]*(0.28+0.85*dif[...,None])
         +np.array(hi)[None,None]*(spe[...,None]*0.9+fres[...,None]*0.18))
    a=np.clip((f-0.30)/0.04,0,1)
    return np.clip(rgb,0,255),a
for i in range(N):
    choc,gold=cena(i)
    rgb,a=render(field(choc),(88,44,22),(255,224,186))
    if gold:
        g,ga=render(field(gold),(212,158,52),(255,246,214))
        # recheio fica atrás das metades
        rgb=rgb*a[...,None]+g*ga[...,None]*(1-a[...,None]); a=a+ga*(1-a)
        rgb=np.where(a[...,None]>0,rgb/np.maximum(a[...,None],1e-6),0)
    img=np.dstack([rgb,a*255]).astype(np.uint8)
    Image.fromarray(img,'RGBA').save(f'quadros/{i+1:03d}.webp','WEBP',quality=82,method=4)
print('ok')
