# Stylised 1930s leather track spike (no brand marks). build_shoe(name,leather_rgb,loc,rz)
import bpy, math, we
from car import _loft
R=math.radians
def build_shoe(name,col=(0.35,0.18,0.08),loc=(0,0,0),rz=0,spikes=True,s=1.0):
    root=bpy.data.objects.new(name,None); we.link(root)
    lea=we.mat(name+'_lea',col,0.45,coat=0.3,bump=(300,0.25)); sole=we.mat(name+'_sole',(0.04,0.03,0.025),0.6)
    up=_loft(name+'_up',[(0.135,0.008,0.006,0.012,0.016,0.004),(0.12,0.028,0.004,0.016,0.03,0.018),(0.07,0.044,0.004,0.02,0.046,0.03),
        (0.0,0.042,0.004,0.025,0.066,0.028),(-0.06,0.037,0.004,0.03,0.086,0.025),(-0.11,0.034,0.004,0.03,0.092,0.024),(-0.135,0.018,0.004,0.03,0.086,0.012)],lea)
    so=_loft(name+'_so',[(0.14,0.01,0,0.004,0.008,0.008),(0.12,0.032,0,0.004,0.008,0.03),(0.06,0.047,0,0.004,0.008,0.045),(-0.02,0.04,0,0.004,0.008,0.038),
        (-0.1,0.037,0,0.004,0.008,0.035),(-0.14,0.02,0,0.004,0.008,0.018)],sole)
    parts=[up,so]
    parts.append(we.prim('cyl',(-0.095,0,0.088),(0.028,0.018,1),m=we.mat(name+'_in',(0.02,0.015,0.01),0.8),seg=24,radius=1,depth=0.012))  # collar opening
    lace=we.mat('lace',(0.92,0.9,0.85),0.7)
    for i in range(5):
        x=0.06-i*0.025; z=0.046+(0.066-0.046)*(i/4)*1.4
        parts.append(we.prim('cyl',(x,0,z),(1,1,1),(90,0,0),m=lace,seg=8,radius=0.0022,depth=0.05))
    if spikes:
        st=we.mat('spike',(0.7,0.7,0.72),0.25,1.0)
        for x,y in ((0.1,0.0),(0.075,0.025),(0.075,-0.025),(0.045,0.032),(0.045,-0.032),(0.02,0.0)):
            parts.append(we.prim('cone',(x,y,-0.008),(1,1,1),(180,0,0),m=st,seg=10,radius1=0.005,radius2=0.0008,depth=0.016))
    for p in parts: p.parent=root
    root.location=loc; root.rotation_euler=(0,0,R(rz)); root.scale=(s,)*3; return root
