import subprocess,os,sys
SH=['A','B1','B2','C1','C2','D1','D2','E','F1','F2','G','H','I','L']
os.makedirs('seg',exist_ok=True)
GR={'G':'eq=contrast=1.05:gamma=1.1:saturation=0.9,colorbalance=bs=0.05:bm=0.02','F1':'eq=contrast=1.05:gamma=1.08',
    'L':'eq=contrast=1.03'}
base='eq=contrast=1.05:saturation=1.05,colorbalance=rs=-0.01:bs=0.02:rm=0.01:gm=0.01'
for s in SH:
    out=f'seg/{s}.mp4'
    if os.path.exists(out): continue
    pre='L' if s=='L' else s
    g=GR.get(s,base); n2=2*len(os.listdir(f'fr/{s}'))
    vf=(f"minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=4,trim=end_frame={n2},setpts=N/24/TB,scale=1080:1920:flags=lanczos,{g},"
        "vignette=angle=PI/5:mode=forward,noise=alls=5:allf=t,unsharp=5:5:0.4")
    subprocess.run(f"ffmpeg -v error -y -framerate 12 -i fr/{s}/{pre}_%04d.jpg -vf \"{vf}\" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p {out}",shell=True,check=True)
with open('seg/list.txt','w') as f:
    for s in SH: f.write(f"file '{s}.mp4'\n")
subprocess.run("ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c copy seg/all.mp4",shell=True,check=True)
subprocess.run("ffmpeg -v error -y -i seg/all.mp4 -f concat -safe 0 -i caps.txt -i mix.m4a -filter_complex \"[1:v]format=rgba,fps=24[c];[0:v][c]overlay=0:0:shortest=0:eof_action=pass[v]\" -map [v] -map 2:a -c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a copy -shortest -movflags +faststart out.mp4",shell=True,check=True)
print(subprocess.run("ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4",shell=True,capture_output=True,text=True).stdout)
