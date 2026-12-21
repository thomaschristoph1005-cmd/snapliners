"""Schnitt Fassung 2: Szenen A-O plus die Bahnsteig-Einstellungen 16-18 aus Fassung 1.

Aufruf:  python build_v2.py <clip-ordner> <song.mp3 oder -> <ausgabe.mp4>
Im Clip-Ordner liegen A.mp4 ... O.mp4 sowie 16.mp4, 17.mp4, 18.mp4 (je 5 s aus Kling).
Mit Song werden die Schnitte auf den naechsten Beat gezogen (librosa), ohne Song
entsteht eine stumme Vorschau mit den Zeiten aus storyboard-v2.md.
"""
import os, subprocess, sys, tempfile

CLIPS, SONG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
END = 204.98  # Songlaenge

# (Einstellung, Start in s) laut storyboard-v2.md; None = Schwarz (Break nur Ticken)
PLAN = [('A', 0), ('B', 10), ('C', 21), ('D', 27), ('E', 32), ('F', 53), ('G', 65),
        ('H', 77), ('I', 88), ('16', 99), ('17', 107), ('18', 114), ('J', 120),
        ('K', 130), ('L', 139), ('M', 150), ('N', 166), (None, 185), ('O', 187)]

MAX_SLOW = 2.0   # hoechstens halbe Geschwindigkeit
CLIP = 5.0
# Bildausschnitte fuer Wiederholungen langer Szenen: (Zoom, x-Anteil, y-Anteil)
CROPS = [(1.0, .5, .5), (1.3, .5, .45), (1.3, .25, .5), (1.3, .75, .5)]


def snap_fn():
    if SONG == '-':
        return lambda t: float(t)
    import librosa, numpy as np
    y, sr = librosa.load(SONG, sr=22050, mono=True)
    _, b = librosa.beat.beat_track(y=y, sr=sr, units='time')
    beats = np.asarray(b)
    def snap(t):
        if t == 0:
            return 0.0
        i = int(abs(beats - t).argmin())
        return float(beats[i]) if abs(beats[i] - t) < 0.4 else float(t)
    return snap


def main():
    global END
    if SONG != '-':
        END = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                             '-of', 'csv=p=0', SONG]).decode())
    snap = snap_fn()
    starts = [snap(t) for _, t in PLAN] + [END]
    tmp = tempfile.mkdtemp(prefix='seg_')
    enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '24', '-an']
    segs = []
    for k, (shot, _) in enumerate(PLAN):
        L = starts[k + 1] - starts[k]
        if shot is None:
            out = f'{tmp}/{len(segs):03d}.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                            f'color=black:s=1920x1080:r=24:d={L:.3f}'] + enc + [out], check=True)
            segs.append(out)
            print(k, 'schwarz', f'{L:.2f}s', flush=True)
            continue
        # lange Szenen in Teile schneiden, jeder Teil hoechstens CLIP*MAX_SLOW lang
        n = 1
        while L / n > CLIP * MAX_SLOW:
            n += 1
        part = L / n
        for j in range(n):
            factor = max(1.0, part / CLIP)
            z, cx, cy = CROPS[j % len(CROPS)]
            vf = 'scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1'
            if z > 1:
                w, h = 1920 / z, 1080 / z
                vf += f',crop={w:.0f}:{h:.0f}:{(1920 - w) * cx:.0f}:{(1080 - h) * cy:.0f},scale=1920:1080'
            vf += f',setpts={factor:.4f}*PTS'
            first, last = (k == 0 and j == 0), (k == len(PLAN) - 1 and j == n - 1)
            if first:
                vf += ',fade=t=in:st=0:d=1.5'
            if j == 0 and k > 0 and PLAN[k - 1][0] is None:
                vf += ',fade=t=in:st=0:d=0.6'
            if j == n - 1 and k + 1 < len(PLAN) and PLAN[k + 1][0] is None:
                vf += f',fade=t=out:st={max(0, part - 0.8):.2f}:d=0.8'
            if last:
                vf += f',fade=t=out:st={part - 3:.2f}:d=3'
            out = f'{tmp}/{len(segs):03d}.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{CLIPS}/{shot}.mp4', '-vf', vf,
                            '-t', f'{part:.3f}'] + enc + [out], check=True)
            segs.append(out)
            print(k, shot, j + 1, '/', n, f'{starts[k] + j * part:.2f}', f'{part:.2f}s x{factor:.2f}', flush=True)
    lst = f'{tmp}/list.txt'
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst]
    if SONG != '-':
        cmd += ['-i', SONG, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k', '-shortest']
    cmd += ['-c:v', 'copy', '-movflags', '+faststart', OUT]
    subprocess.run(cmd, check=True)
    print('fertig:', OUT)


if __name__ == '__main__':
    main()
