import numpy as np, soundfile as sf, subprocess, sys, random
from scipy.signal import lfilter, butter, sosfilt
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import hr as R

SR = 48000; TOT = R.TOTAL+0.2; N = int(TOT*SR); t = np.arange(N)/SR
rng = np.random.default_rng(11)
def note(m): return 440*2**((m-69)/12)
def lp(x, fc):
    a = np.exp(-2*np.pi*fc/SR); return lfilter([1-a], [1, -a], x)

# --- music: bubbly, playful, no drums. Marimba melody that varies, plucked chords, bouncy bass, soft bloops.
BPM = 112; BEAT = 60/BPM; BAR = 4*BEAT
PROGS = [[60, 67, 69, 65], [60, 64, 65, 67], [69, 65, 60, 67], [60, 67, 65, 67]]   # roots: C G Am F / C Em F G ...
def triad(root):
    minor = root % 12 in (9, 4, 2)
    return [root, root+(3 if minor else 4), root+7]
SCALE = [0, 2, 4, 5, 7, 9, 11]
def marimba(f, dur, vel):
    n = int(dur*SR); tl = np.arange(n)/SR
    e = np.clip(tl/0.003, 0, 1)
    return (np.sin(2*np.pi*f*tl)*np.exp(-tl*6.5) + 0.35*np.sin(2*np.pi*3.93*f*tl)*np.exp(-tl*22)
            + 0.12*np.sin(2*np.pi*9.2*f*tl)*np.exp(-tl*45))*e*vel
def pluck(f, dur, vel, decay=9):
    n = int(dur*SR); tl = np.arange(n)/SR
    return (np.sin(2*np.pi*f*tl)+0.5*np.sin(4*np.pi*f*tl)*np.exp(-tl*14)+0.2*np.sin(6*np.pi*f*tl)*np.exp(-tl*20))*np.exp(-tl*decay)*np.clip(tl/0.004, 0, 1)*vel
def bloop(f, vel):
    n = int(0.22*SR); tl = np.arange(n)/SR
    fr = f*(1+1.2*(1-np.exp(-tl*28))); ph = 2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*np.exp(-tl*16)*np.clip(tl/0.004, 0, 1)*vel
def put(buf, at, x):
    a0 = int(at*SR)
    if a0 >= N or a0 < 0: return
    buf[a0:a0+len(x)] += x[:N-a0]

mel = np.zeros(N); chords = np.zeros(N); bass = np.zeros(N); bub = np.zeros(N); pad = np.zeros(N)
RHY = [[0, 0.5, 1.5, 2, 3], [0, 1, 1.5, 2.5, 3.5], [0, 0.75, 1.5, 3], [0.5, 1, 2, 2.5, 3], [0, 1.5, 2, 2.5]]
nbars = int(TOT/BAR)+2; cur = 76
for bar in range(nbars):
    st = bar*BAR; phrase = bar//4; prog = PROGS[phrase % len(PROGS)]; root = prog[bar % 4]
    tri = triad(root)
    # plucked chord stabs: beat 1 and the 'and' of 2 (bouncy, not a drum beat)
    for bt, v in [(0, 0.9), (1.5, 0.6), (3, 0.5)]:
        for m in tri: put(chords, st+bt*BEAT, pluck(note(m), 0.6, 0.05*v, decay=11))
    # bouncy bass: 1, 2.5, (4 on alternate bars)
    for bt in ([0, 2.5] + ([3.5] if bar % 2 else [])):
        put(bass, st+bt*BEAT, pluck(note(root-24 if bt == 0 else root-17 if bt == 3.5 else root-24+12*0), 0.5, 0.16, decay=7))
    # soft warm bed under it all (quiet, short)
    n = int(BAR*SR); tl = np.arange(n)/SR; env = np.sin(np.pi*tl/BAR)**2
    for m in tri:
        pad[int(st*SR):int(st*SR)+n] += (np.sin(2*np.pi*note(m+12)*tl))[:max(0, N-int(st*SR))][:n]*env[:max(0, min(n, N-int(st*SR)))]*0.012 if st*SR < N else 0
    # melody: varies every bar; last bar of each 4-bar phrase is lighter
    rr = random.Random(bar*7+3); rhy = RHY[rr.randrange(len(RHY))]
    if bar % 4 == 3: rhy = rhy[:2]
    chord_pcs = [m % 12 for m in tri]
    for j, bt in enumerate(rhy):
        cands = [m for m in range(70, 89) if (m % 12) in [(60+x) % 12 for x in SCALE]]
        strong = (bt % 1 == 0)
        pool = [m for m in cands if (m % 12 in chord_pcs or not strong) and abs(m-cur) <= 5 and m != cur]
        if not pool: pool = [m for m in cands if m % 12 in chord_pcs]
        cur = rr.choice(pool)
        put(mel, st+bt*BEAT, marimba(note(cur), 1.0, 0.07*(1.0 if strong else 0.75)))
    # occasional bubble
    if bar % 2 == 1:
        put(bub, st+rr.choice([2.75, 3.25, 3.5])*BEAT, bloop(note(rr.choice(tri)+24), 0.035))
music = mel + chords + lp(bass, 1200) + bub + pad
L = int(1.0*SR); ti = np.arange(L)/SR
ir = rng.standard_normal(L)*np.exp(-ti*5.5); ir = lp(ir, 5000); ir /= np.sqrt((ir**2).sum())
nf = 1 << int(np.ceil(np.log2(N+L)))
wet = np.fft.irfft(np.fft.rfft(music, nf)*np.fft.rfft(ir, nf), nf)[:N]
music = 0.85*music+0.2*wet; music /= np.abs(music).max()

# --- voice: each sentence placed on the timeline
voice = np.zeros(N); cache = {}
for (at, key, i) in R.VO:
    if key not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"vo/{key}.wav", "-ar", str(SR), "-ac", "1", f"vo/{key}_48.wav"], check=True)
        cache[key] = sf.read(f"vo/{key}_48.wav")[0]
    v = cache[key]; st = R.META[key]["starts"]
    s0 = int(st[i]*SR); s1 = int((st[i]+R.sdur(key, i))*SR)+int(0.05*SR)
    seg = v[s0:min(len(v), s1)]
    a0 = int(at*SR); voice[a0:a0+len(seg)] += seg[:N-a0]
act = np.abs(voice) > 0.01; voice *= 0.13/np.sqrt((voice[act]**2).mean())

# --- soft transition sound at each heuristic and at the recap
wh = np.zeros(N)
for k in [f"h{n}" for n in range(1, 11)]+["recap"]:
    ts = R.TL[k]["start"]-0.12; a0 = int(ts*SR); L2 = int(0.7*SR)
    tl = np.arange(L2)/SR
    noise = rng.standard_normal(L2)
    sos = butter(2, [600, 3500], 'bp', fs=SR, output='sos'); noise = sosfilt(sos, noise)
    env = np.sin(np.pi*np.clip(tl/0.5, 0, 1))**2
    bell = (np.sin(2*np.pi*note(81)*tl)+0.4*np.sin(2*np.pi*note(88)*tl))*np.exp(-tl*6)*np.clip((tl-0.12)/0.01, 0, 1)
    snd = noise*env*0.05 + bell*0.035
    wh[a0:a0+L2] += snd[:N-a0]

e1 = lfilter([1-np.exp(-1/(0.5*SR))], [1, -np.exp(-1/(0.5*SR))], (np.abs(voice) > 0.008).astype(float))
duck = np.clip(e1*3, 0, 1)
gdb = -13.5-9*duck
title_end = R.TL["title"]["start"]+R.TL["title"]["dur"]
close_vo_end = R.TL["close"]["start"]+0.6+R.META["close"]["dur"]
gdb += np.clip((title_end-0.4-t)/1.2, 0, 1)*5 + np.clip((t-close_vo_end-0.3)/2.0, 0, 1)*5
fade = np.clip(t/1.0, 0, 1)*np.clip((TOT-0.3-t)/3.5, 0, 1)
mix = voice + music*10**(gdb/20)*fade*0.9 + wh
mix = np.clip(mix, -1, 1)
sf.write("mix_raw.wav", np.stack([mix, mix], 1).astype(np.float32), SR, subtype="FLOAT")
def db(a, b):
    s = mix[int(a*SR):int(b*SR)]; return round(20*np.log10(np.sqrt((s**2).mean())+1e-9), 1)
print("speech", db(R.TL["h2"]["start"]+3.4, R.TL["h2"]["start"]+5), "gap", db(R.TL["h2"]["start"]+7, R.TL["h2"]["start"]+10.5),
      "closing hold", db(close_vo_end+2, close_vo_end+7))
