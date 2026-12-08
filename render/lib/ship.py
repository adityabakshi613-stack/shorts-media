# usage: python3 ship.py dNN "A:49,B:59,..." "key words space separated" bgm_from_dir "t1:id,t2:id,..."(sfx at seconds)
import sys,re,os,subprocess as sp
d,shs,keys,bgm,evs=sys.argv[1:6]; D=f'/home/claude/{d}'; os.chdir(D); P='/home/claude/d23'
sh=[(a,int(b)) for a,b in (x.split(':') for x in shs.split(','))]+[('L',38)]
cuts=[];t=0
for n,f in sh[:-1]: t+=f/12; cuts.append(round(t,2))
TOT=round(t+38/12,2)
os.makedirs('aud',exist_ok=True); sp.run(f'cp {P}/aud/s*.wav aud/ && cp /home/claude/{bgm}/aud/bgm.mp3 aud/ && cp {P}/blank.png .',shell=True,check=True)
kset='{'+','.join(repr(k) for k in keys.lower().split())+'}'
open('caps.py','w').write(re.sub(r"^KEY=.*$",'KEY='+kset,open(f'{P}/caps.py').read(),flags=re.M))
EV=[(int(i),float(tm),0.3,1.0) for tm,i in (x.split(':') for x in evs.split(','))]
m=open(f'{P}/mix.py').read(); a=m.index('TOT='); b=m.index('for c in CUTS')
open('mix.py','w').write(m[:a]+f"TOT={TOT}; CUTS={cuts}\nEV={EV}\nfor c in CUTS: EV.append((1492 if c!=CUTS[-1] else 1485,c-0.12,0.16,1.0))\n"+m[m.index('\n',b)+1:])
open('post.py','w').write(re.sub(r"SH=\[[^\]]*\]","SH="+str([n for n,_ in sh]),open(f'{P}/post.py').read()).replace('d23',d))
open('logo.py','w').write(open(f'{P}/logo.py').read().replace('d23',d))
open('shots.txt','w').write(''.join(f'{n} {f}\n' for n,f in sh))
os.makedirs("t",exist_ok=True)
R=f'/home/claude/shorts-media/render/v/{d}'
sp.run(f"""python3 caps.py >/dev/null && python3 mix.py >/dev/null && ffmpeg -v error -y -i mix.wav -c:a aac -b:a 256k mix.m4a && mkdir -p {R} && cp -r set.py shots.py logo.py post.py t cap caps.txt blank.png mix.m4a shots.txt {R}/ && cp /home/claude/lib/*.py /home/claude/shorts-media/render/lib/ && cd /home/claude/shorts-media && git add render && git commit -qm "{d}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016YfPx4TPyYoxgVVuHB4tg2" && git -c push.negotiate=true push -q origin main && gh api -X POST repos/adityabakshi613-stack/shorts-media/actions/workflows/render.yml/dispatches -f ref=main -f 'inputs[video]={d}' -f 'inputs[chunk]=10'""",shell=True,check=True)
print('DISPATCHED',d,'TOT',TOT,'audio',sp.run('ffprobe -v error -show_entries format=duration -of csv=p=0 mix.m4a',shell=True,capture_output=True,text=True).stdout.strip())
