import numpy as np, soundfile as sf, subprocess, json, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)) + "/../../ucd/scripts")
import render as R

SR = 48000
TOT = R.TOTAL + 0.2
N = int(TOT*SR)
t = np.arange(N)/SR
rng = np.random.default_rng(7)

def note(m): return 440*2**((m-69)/12)

# --- chord progression (C major, calm): Cmaj9, Am9, Fmaj7, G6sus2 ; 4.8 s each
CH = [[48, 55, 59, 62, 64], [45, 52, 55, 59, 64], [41, 48, 52, 57, 60], [43, 50, 55, 57, 62]]
CL = 4.8

def onepole_lp(x, fc):
    a = np.exp(-2*np.pi*fc/SR); y = np.empty_like(x); s = 0.0
    # vectorised via lfilter-like recursion using cumulative trick is hard; chunked python loop is ok at block level
    from scipy.signal import lfilter
    return lfilter([1-a], [1, -a], x)

pad = np.zeros(N); bass = np.zeros(N); arp = np.zeros(N)
nch = int(np.ceil(TOT/CL))+1
for c in range(nch):
    ch = CH[c % 4]; st = c*CL
    i0 = int(max(0, (st-1.2))*SR); i1 = min(N, int((st+CL+2.0)*SR))
    if i0 >= N: break
    tt = t[i0:i1]-st
    env = np.clip((tt+1.2)/2.2, 0, 1)**1.5 * np.clip((CL+2.0-tt)/2.2, 0, 1)**1.5
    for m in ch[1:]:
        for det in (-0.004, 0.0, 0.0045):
            f = note(m+12)*(1+det)
            ph = rng.uniform(0, 2*np.pi)
            w = np.sin(2*np.pi*f*tt+ph) + 0.25*np.sin(4*np.pi*f*tt+ph) + 0.08*np.sin(6*np.pi*f*tt)
            pad[i0:i1] += w*env*0.05
    bass[i0:i1] += np.sin(2*np.pi*note(ch[0]-12+12)*tt)*env*0.16
    # arpeggio: gentle plucks on 8th notes at 75bpm-ish (0.4 s), pattern over chord tones
    pat = [ch[1]+12, ch[2]+12, ch[3]+12, ch[4]+12, ch[3]+12, ch[2]+12, ch[4]+12, ch[3]+24-12]
    step = CL/12
    for k in range(12):
        ts = st+k*step
        a0 = int(ts*SR); a1 = min(N, a0+int(1.6*SR))
        if a0 >= N or a0 < 0: continue
        tl = t[a0:a1]-ts
        f = note(pat[k % len(pat)]+12)
        e = np.exp(-tl*3.2)*np.clip(tl/0.006, 0, 1)
        vel = 0.6+0.4*((k % 4) == 0)
        arp[a0:a1] += (np.sin(2*np.pi*f*tl)+0.3*np.sin(4*np.pi*f*tl)*np.exp(-tl*6))*e*0.045*vel

pad = onepole_lp(pad, 1800)
music = pad + bass + arp
# reverb
L = int(2.8*SR); ti = np.arange(L)/SR
ir = rng.standard_normal(L)*np.exp(-ti*2.3); ir = onepole_lp(ir, 3500); ir /= np.sqrt((ir**2).sum())
nf = 1 << int(np.ceil(np.log2(N+L)))
wet = np.fft.irfft(np.fft.rfft(music, nf)*np.fft.rfft(ir, nf), nf)[:N]
music = 0.75*music + 0.45*wet
music /= np.abs(music).max()

# --- voice track
voice = np.zeros(N)
for k, lead, tail in R.SCENES:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"vo/{k}.wav", "-ar", str(SR), "-ac", "1", f"vo/{k}_48.wav"], check=True)
    v, _ = sf.read(f"vo/{k}_48.wav")
    i0 = int((R.TL[k]["start"]+lead)*SR); voice[i0:i0+len(v)] += v[:N-i0]
# voice: normalise RMS of active parts
act = np.abs(voice) > 0.01
voice *= 0.13/np.sqrt((voice[act]**2).mean())

# --- music automation: ducking + swells
env = np.abs(voice)
from scipy.signal import lfilter
a_att = np.exp(-1/(0.03*SR)); a_rel = np.exp(-1/(0.6*SR))
# envelope follower (fast attack / slow release) approximated by max of two smoothings
e1 = lfilter([1-a_rel], [1, -a_rel], (env > 0.008).astype(float))
duck = np.clip(e1*3, 0, 1)
g_music_db = -17 - 9*duck   # -17 dB between lines, -26 dB under voice
# swells: title card and closing card
s1_end = R.TL["s1"]["start"]+R.TL["s1"]["dur"]
s7_vo_end = R.TL["s7"]["start"]+R.TL["s7"]["lead"]+R.META["s7"]["dur"]
sw = np.clip((s1_end-0.5-t)/1.5, 0, 1)*6 + np.clip((t-s7_vo_end-0.3)/2.0, 0, 1)*5
g_music_db = g_music_db + sw
gm = 10**(g_music_db/20)
fade = np.clip(t/1.5, 0, 1)*np.clip((TOT-0.3-t)/3.5, 0, 1)
mix = voice + music*gm*fade*0.9
mix = np.clip(mix, -1, 1)
sf.write("mix_raw.wav", np.stack([mix, mix], 1).astype(np.float32), SR, subtype="FLOAT")
print("ok", TOT)
