import subprocess, numpy as np, glob, os, sys
os.chdir('/home/claude/clips')
def f(prefix): return glob.glob(prefix + '-*.mp4')[0]
S = {1:'ad8b6ec7',2:'b5df1576',3:'4460bcf5',4:'e60ac426',5:'8911406a',6:'820a80f5',7:'4bee2b13',
     8:'9da3c56e',9:'322e4894',10:'4d4dbf1b',11:'97d7321b',12:'68aca715',13:'2636508a',14:'43071c27',
     15:'63870171',16:'7b11acb4',17:'2c1bd8b9',18:'edad9d0d',19:'5e6b380c',20:'8fad3b75',21:'94d7821d',
     22:'d74bf012',23:'533bf251',24:'90328410',25:'022ac3c9',26:'91b862a4'}
# (shot, start) ; None = black
plan = [(1,0),(2,4),(3,10),(4,18),(5,24),(6,32),(7,40),(8,48),(9,53.5),(10,60),(11,66),(12,72),
        (13,77),(14,84),(15,91),(16,99),(17,107),(18,114),(19,120),(20,128),(21,134),(22,139),
        (23,148),(16,158),(24,166),(25,176),(None,185),(26,187),(1,197)]
END = 204.98
beats = np.load('beats.npy')
def snap(t):
    if t in (0,): return 0.0
    i = np.argmin(abs(beats - t)); return float(beats[i]) if abs(beats[i]-t) < 0.4 else t
starts = [snap(t) for _,t in plan] + [END]
os.makedirs('seg', exist_ok=True)
lst = []
for k,(shot,_) in enumerate(plan):
    L = starts[k+1] - starts[k]
    out = f'seg/{k:02d}.mp4'
    enc = ['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','24','-an']
    if shot is None:
        cmd = ['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=black:s=1920x1080:r=24:d={L:.3f}'] + enc + [out]
    else:
        src = f(S[shot]); dur = 5.0
        # second use of shot 16: take it slower and from the end; last shot 1 = fade out
        factor = max(1.0, L / dur)
        vf = f'setpts={factor:.4f}*PTS'
        if k == len(plan)-1: vf += f',fade=t=out:st={L-3:.2f}:d=3'
        if k == 0: vf += ',fade=t=in:st=0:d=1.5'
        if plan[k-1][0] is None: vf += ',fade=t=in:st=0:d=0.6'
        if k+1 < len(plan) and plan[k+1][0] is None: vf += f',fade=t=out:st={max(0,L-0.8):.2f}:d=0.8'
        cmd = ['ffmpeg','-v','error','-y','-i',src,'-vf',vf,'-t',f'{L:.3f}'] + enc + [out]
    subprocess.run(cmd, check=True)
    lst.append(f"file '{out}'")
    print(k, shot, f'{starts[k]:.2f}-{starts[k+1]:.2f}', f'{L:.2f}s', flush=True)
open('list.txt','w').write('\n'.join(lst)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-i','/home/claude/snap/song.mp3',
    '-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',
    '/home/claude/out/Snapliners - Deeper Than the Fall (Musikvideo).mp4'], check=True)
