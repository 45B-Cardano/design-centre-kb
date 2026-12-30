import soundfile as sf, numpy as np, json
from kokoro_onnx import Kokoro
import os; os.makedirs("vo", exist_ok=True)
k = Kokoro(os.path.expanduser("~/.45b-video-assets/kokoro-v1.0.onnx"), os.path.expanduser("~/.45b-video-assets/voices-v1.0.bin"))
S = {
"s1":["User-Centered Design.","Designing with your users, not just for them."],
"s2":["Picture a team building a new wallet.","They know crypto inside out, so they design the sign-up the way they would want it: a seed phrase on the very first screen, and technical words everywhere.","Then real people arrive, and one by one, they leave.","The team designed for themselves.","But we are not our users."],
"s3":["User-Centered Design is an iterative design process.","In every phase, the team focuses on the users and their needs, and involves them, from the first idea to the finished product."],
"s4a":["It starts by understanding the context of use.","Who are the users?","What are they trying to do, and where, and on what device?","Here, it's someone who has never held crypto, signing up on their phone."],
"s4b":["Next, turn what you learned into requirements: goals the design must meet.","For example: a new user can create a wallet without first understanding seed phrases."],
"s4c":["Then design solutions.","Start rough, with sketches, then wireframes, then a prototype people can actually try."],
"s4d":["And evaluate.","Put the prototype in front of real users, watch where they hesitate, and check it against the requirements you set."],
"s5":["What you learn feeds straight back into the start of the loop.","Each pass makes the design a little better, until it truly works for the people using it."],
"s6":["Why does it pay off?","You build products that fit real needs.","You find problems before launch, when they are cheap to fix, not after.","And more people adopt what you build, and trust it.","In Web3, where people are afraid of losing their funds, trust is the product."],
"s7":["So, a question for you.","Who are your users?","And when did you last watch one use your product?"],
}
GAP=0.42
meta={}
for key,sents in S.items():
    parts=[];starts=[];t=0
    for i,s in enumerate(sents):
        a,sr=k.create(s,voice="af_heart",speed=0.9,lang="en-us")
        # trim silence
        thr=0.01; idx=np.where(np.abs(a)>thr)[0]
        a=a[max(0,idx[0]-240):min(len(a),idx[-1]+2400)]
        if i: parts.append(np.zeros(int(GAP*sr),dtype=np.float32)); t+=GAP
        starts.append(round(t,3)); parts.append(a); t+=len(a)/sr
    x=np.concatenate(parts); sf.write(f"vo/{key}.wav",x,sr)
    meta[key]={"dur":round(len(x)/sr,3),"starts":starts}
    print(key,meta[key],flush=True)
json.dump(meta,open("vo/meta.json","w"),indent=1)
