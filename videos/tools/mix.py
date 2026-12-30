"""Build the soundtrack: voice sentences placed on the timeline + generated music + soft transitions.

Usage:
  python3 mix.py timeline.json VODIR OUT.wav [--style bubbly|calm] [--swell-until T] [--swell-from T]
                 [--transitions t1,t2,...] [--seed 11]

timeline.json comes from Timeline.save() in vlib.py: {"total": s, "vo": [[abs_time, key, sentence_index], ...]}
VODIR is the tts.py output (wavs + meta.json).
--swell-until: music rises ~5 dB until this time (title card).  --swell-from: rises after this time (closing card).
Then mux:  ffmpeg -i video.mp4 -i OUT.wav -map 0:v -map 1:a -c:v copy \
             -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4
"""
import argparse, json, os, random, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt

SR = 48000
def note(m): return 440*2**((m-69)/12)
def lp(x, fc):
    a = np.exp(-2*np.pi*fc/SR); return lfilter([1-a], [1, -a], x)
def put(buf, at, x):
    a0 = int(at*SR)
    if 0 <= a0 < len(buf): buf[a0:a0+len(x)] += x[:len(buf)-a0]
def reverb(x, secs, decay, wet, rng):
    L = int(secs*SR); ti = np.arange(L)/SR
    ir = lp(rng.standard_normal(L)*np.exp(-ti*decay), 4500); ir /= np.sqrt((ir**2).sum())
    nf = 1 << int(np.ceil(np.log2(len(x)+L)))
    w = np.fft.irfft(np.fft.rfft(x, nf)*np.fft.rfft(ir, nf), nf)[:len(x)]
    return (1-wet)*x+wet*w

def music_bubbly(N, seed=11):
    """Playful, no drums: varying marimba melody, plucked chord stabs, bouncy plucked bass, soft 'bloops', short room.
    Chosen after 'calm' felt like 'yoga vibes / hypnotizing' for an upbeat video."""
    rng = random.Random(seed); BPM = 112; BEAT = 60/BPM; BAR = 4*BEAT
    PROGS = [[60, 67, 69, 65], [60, 64, 65, 67], [69, 65, 60, 67], [60, 67, 65, 67]]
    RHY = [[0, 0.5, 1.5, 2, 3], [0, 1, 1.5, 2.5, 3.5], [0, 0.75, 1.5, 3], [0.5, 1, 2, 2.5, 3], [0, 1.5, 2, 2.5]]
    SCALE = {0, 2, 4, 5, 7, 9, 11}
    def triad(r): mn = r % 12 in (9, 4, 2); return [r, r+(3 if mn else 4), r+7]
    def marimba(f, vel):
        tl = np.arange(int(1.0*SR))/SR
        return (np.sin(2*np.pi*f*tl)*np.exp(-tl*6.5)+0.35*np.sin(2*np.pi*3.93*f*tl)*np.exp(-tl*22)
                + 0.12*np.sin(2*np.pi*9.2*f*tl)*np.exp(-tl*45))*np.clip(tl/0.003, 0, 1)*vel
    def pluck(f, vel, decay=9, dur=0.6):
        tl = np.arange(int(dur*SR))/SR
        return (np.sin(2*np.pi*f*tl)+0.5*np.sin(4*np.pi*f*tl)*np.exp(-tl*14))*np.exp(-tl*decay)*np.clip(tl/0.004, 0, 1)*vel
    def bloop(f, vel):
        tl = np.arange(int(0.22*SR))/SR; fr = f*(1+1.2*(1-np.exp(-tl*28)))
        return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tl*16)*np.clip(tl/0.004, 0, 1)*vel
    mel, ch, bass, bub, pad = (np.zeros(N) for _ in range(5)); cur = 76
    for bar in range(int(N/SR/BAR)+2):
        st = bar*BAR; root = PROGS[(bar//4) % 4][bar % 4]; tri = triad(root)
        for bt, v in [(0, 0.9), (1.5, 0.6), (3, 0.5)]:
            for m in tri: put(ch, st+bt*BEAT, pluck(note(m), 0.05*v, 11))
        for bt in [0, 2.5]+([3.5] if bar % 2 else []):
            put(bass, st+bt*BEAT, pluck(note(root-24 if bt != 3.5 else root-17), 0.16, 7, 0.5))
        n = int(BAR*SR); tl = np.arange(n)/SR; env = np.sin(np.pi*tl/BAR)**2
        for m in tri: put(pad, st, np.sin(2*np.pi*note(m+12)*tl)*env*0.012)
        rhy = RHY[rng.randrange(len(RHY))]
        if bar % 4 == 3: rhy = rhy[:2]
        pcs = [m % 12 for m in tri]
        for bt in rhy:
            strong = bt % 1 == 0; cands = [m for m in range(70, 89) if m % 12 in SCALE]
            pool = [m for m in cands if (m % 12 in pcs or not strong) and abs(m-cur) <= 5 and m != cur] or [m for m in cands if m % 12 in pcs]
            cur = rng.choice(pool); put(mel, st+bt*BEAT, marimba(note(cur), 0.07*(1 if strong else 0.75)))
        if bar % 2: put(bub, st+rng.choice([2.75, 3.25, 3.5])*BEAT, bloop(note(rng.choice(tri)+24), 0.035))
    m = mel+ch+lp(bass, 1200)+bub+pad
    m = reverb(m, 1.0, 5.5, 0.2, np.random.default_rng(seed)); return m/np.abs(m).max()

def music_calm(N, seed=7):
    """Warm, unhurried: slow pad chords + gentle arpeggio + long reverb (used for the calm teacher-voice UCD video)."""
    rng = np.random.default_rng(seed); t = np.arange(N)/SR
    CH = [[48, 55, 59, 62, 64], [45, 52, 55, 59, 64], [41, 48, 52, 57, 60], [43, 50, 55, 57, 62]]; CL = 4.8
    pad, bass, arp = np.zeros(N), np.zeros(N), np.zeros(N)
    for c in range(int(N/SR/CL)+2):
        chd = CH[c % 4]; st = c*CL; i0 = int(max(0, st-1.2)*SR); i1 = min(N, int((st+CL+2)*SR))
        if i0 >= N: break
        tt = t[i0:i1]-st; env = np.clip((tt+1.2)/2.2, 0, 1)**1.5*np.clip((CL+2-tt)/2.2, 0, 1)**1.5
        for m in chd[1:]:
            for det in (-0.004, 0, 0.0045):
                f = note(m+12)*(1+det); pad[i0:i1] += (np.sin(2*np.pi*f*tt+rng.uniform(0, 6))+0.25*np.sin(4*np.pi*f*tt))*env*0.05
        bass[i0:i1] += np.sin(2*np.pi*note(chd[0])*tt)*env*0.16
        pat = [chd[1], chd[2], chd[3], chd[4], chd[3], chd[2], chd[4], chd[3]]
        for k in range(12):
            tl = np.arange(int(1.6*SR))/SR; f = note(pat[k % 8]+24)
            put(arp, st+k*CL/12, np.sin(2*np.pi*f*tl)*np.exp(-tl*3.2)*np.clip(tl/0.006, 0, 1)*0.045*(1 if k % 4 == 0 else 0.6))
    m = lp(pad, 1800)+bass+arp; m = reverb(m, 2.8, 2.3, 0.37, rng); return m/np.abs(m).max()

def transition_sound(rng):
    """Soft whoosh + small chime, about -30 dBFS: consistent and never loud."""
    L = int(0.7*SR); tl = np.arange(L)/SR
    noise = sosfilt(butter(2, [600, 3500], 'bp', fs=SR, output='sos'), rng.standard_normal(L))
    env = np.sin(np.pi*np.clip(tl/0.5, 0, 1))**2
    bell = (np.sin(2*np.pi*note(81)*tl)+0.4*np.sin(2*np.pi*note(88)*tl))*np.exp(-tl*6)*np.clip((tl-0.12)/0.01, 0, 1)
    return noise*env*0.05+bell*0.035

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("timeline"); ap.add_argument("vodir"); ap.add_argument("out")
    ap.add_argument("--style", default="bubbly", choices=["bubbly", "calm"])
    ap.add_argument("--swell-until", type=float, default=None); ap.add_argument("--swell-from", type=float, default=None)
    ap.add_argument("--transitions", default=""); ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--music-db", type=float, default=None, help="music level between lines (default: style-specific)")
    a = ap.parse_args()
    TLJ = json.load(open(a.timeline)); META = json.load(open(os.path.join(a.vodir, "meta.json")))
    GAP = META.get("_gap", 0.42); TOT = TLJ["total"]+0.2; N = int(TOT*SR); t = np.arange(N)/SR
    def sdur(k, i):
        st = META[k]["starts"]; return (st[i+1]-GAP if i+1 < len(st) else META[k]["dur"])-st[i]
    voice = np.zeros(N); cache = {}
    for at, key, i in TLJ["vo"]:
        if key not in cache:
            p48 = os.path.join(a.vodir, f"{key}_48.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(a.vodir, f"{key}.wav"), "-ar", str(SR), "-ac", "1", p48], check=True)
            cache[key] = sf.read(p48)[0]
        v = cache[key]; s0 = int(META[key]["starts"][i]*SR); s1 = int((META[key]["starts"][i]+sdur(key, i)+0.05)*SR)
        put(voice, at, v[s0:s1])
    act = np.abs(voice) > 0.01; voice *= 0.13/np.sqrt((voice[act]**2).mean())      # voice ~ -18 dBFS RMS
    music = music_bubbly(N, a.seed) if a.style == "bubbly" else music_calm(N, a.seed)
    base = a.music_db if a.music_db is not None else (-13.5 if a.style == "bubbly" else -17.0)   # plucky music has higher crest factor
    k = np.exp(-1/(0.5*SR)); duck = np.clip(lfilter([1-k], [1, -k], (np.abs(voice) > 0.008).astype(float))*3, 0, 1)
    gdb = base-9*duck
    if a.swell_until is not None: gdb += np.clip((a.swell_until-0.4-t)/1.2, 0, 1)*5
    if a.swell_from is not None: gdb += np.clip((t-a.swell_from-0.3)/2.0, 0, 1)*5
    fade = np.clip(t/1.0, 0, 1)*np.clip((TOT-0.3-t)/3.5, 0, 1)
    out = voice+music*10**(gdb/20)*fade*0.9
    rng = np.random.default_rng(a.seed)
    for ts in [float(x) for x in a.transitions.split(",") if x.strip()]: put(out, ts-0.12, transition_sound(rng))
    out = np.clip(out, -1, 1); sf.write(a.out, np.stack([out, out], 1).astype(np.float32), SR, subtype="FLOAT")
    print("wrote", a.out, round(TOT, 2), "s")
