"""python -I scripts/post93/m250_rectify.py: rectify the M250A1 show photo (TWZ, references/m250/raw/a1_000.jpg) into the M250's (L, H) frame by a homography
through the receiver's rivets (same receiver; their L, H from the level M250 photo)."""
import numpy as np
from PIL import Image
img=[(418.4,322.6),(467.5,320.1),(517.1,317.6),(567.8,314.8),(619.3,312.7),(671.7,310.1),
     (727.3,466.5),(797.2,464.6),(867.8,463.7),(940.9,462.2),(1013.5,459.9),(1089.5,457.7),(1168.4,456.4),(1333.6,452.9)]
pl=[(543.5,141.5),(513.4,141.5),(483.3,141.5),(453.1,141.5),(422.9,141.5),(392.7,141.5),
    (376.6,52.05),(336.5,52.05),(296.3,52.05),(256.1,52.05),(215.8,52.05),(175.6,52.05),(135.4,52.05),(55.3,52.05)]
A=[]
for (x,y),(L,H) in zip(img,pl):       # plane (L,H) -> image (x,y)
    A.append([L,H,1,0,0,0,-x*L,-x*H,-x]); A.append([0,0,0,L,H,1,-y*L,-y*H,-y])
_,_,vt=np.linalg.svd(np.array(A)); Hm=vt[-1].reshape(3,3)
err=[]
for (x,y),(L,H) in zip(img,pl):
    p=Hm@np.array([L,H,1]); err.append(np.hypot(p[0]/p[2]-x,p[1]/p[2]-y))
print('reprojection px',np.round(err,1))
S=2.5; L0,L1,H0,H1=-200,720,-140,190
W,Hh=int((L1-L0)*S),int((H1-H0)*S)
src=np.asarray(Image.open('references/m250/raw/a1_000.jpg').convert('RGB')).astype(float)
xs,ys=np.meshgrid(np.arange(W),np.arange(Hh))
L=L1-xs/S        # muzzle right as the M250 photo
H=H1-ys/S
p=np.stack([L,H,np.ones_like(L)],-1)@Hm.T
u=p[...,0]/p[...,2]; v=p[...,1]/p[...,2]
ok=(u>=0)&(u<src.shape[1]-1)&(v>=0)&(v<src.shape[0]-1)
u0=np.clip(np.floor(u).astype(int),0,src.shape[1]-2); v0=np.clip(np.floor(v).astype(int),0,src.shape[0]-2)
fu=(u-u0)[...,None]; fv=(v-v0)[...,None]
out=(src[v0,u0]*(1-fu)*(1-fv)+src[v0,u0+1]*fu*(1-fv)+src[v0+1,u0]*(1-fu)*fv+src[v0+1,u0+1]*fu*fv)
out[~ok]=255
Image.fromarray(out.astype(np.uint8)).save('references/m250/t1_rectified.png')
print(W,Hh)
