# GPU render: every frame at true 24 fps (no interpolation), OptiX on the Colab T4
import bpy,os,sys,time
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
PCT=int(a[0]) if a else 100; SPP=int(a[1]) if len(a)>1 else 16; F0=int(a[2]) if len(a)>2 else 0; F1=int(a[3]) if len(a)>3 else -1
bpy.ops.wm.open_mainfile(filepath="/home/claude/p1/shot.blend");sc=bpy.context.scene
pr=bpy.context.preferences.addons["cycles"].preferences
for t in ("OPTIX","CUDA"):
    try:
        pr.compute_device_type=t;pr.get_devices();ds=[d for d in pr.devices if d.type==t]
        if ds:
            for d in pr.devices: d.use=(d.type==t)
            print("GPU",t,[d.name for d in ds]);break
    except Exception as e: print("dev",t,e)
sc.cycles.device='GPU';sc.cycles.samples=SPP;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.denoising_use_gpu=True
sc.render.resolution_percentage=PCT;sc.render.use_persistent_data=True;sc.render.image_settings.quality=95
os.makedirs("/content/frames",exist_ok=True)
F1=sc.frame_end if F1<0 else F1
CUTS=set(int(x) for x in open("/home/claude/p1/cuts.txt").read().split()) if os.path.exists("/home/claude/v4/cuts.txt") else set()
for f in range(F0,F1+1):
    p=f"/content/frames/f_{f:04d}.jpg"
    if os.path.exists(p): continue
    sc.render.use_motion_blur=(f not in CUTS);t=time.time();sc.frame_set(f);sc.render.filepath=p;bpy.ops.render.render(write_still=True)
    if f%24==0 or f==F0: print("frame",f,round(time.time()-t,2),"s",flush=True)
print("RENDER_DONE")
