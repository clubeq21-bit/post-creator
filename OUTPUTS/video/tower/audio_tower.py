import numpy as np, wave
sr=48000; dur=35.5; n=int(sr*dur); t=np.arange(n)/sr
mix=np.zeros(n)
# soft pad: Am9-ish -> F -> C -> G progression, slow
chords=[(0,[220,261.63,329.63,493.88]),(8.7,[174.61,220,261.63,392]),(19.5,[130.81,196,261.63,329.63]),(29.6,[196,246.94,293.66,392])]
for i,(st,fr) in enumerate(chords):
    en=chords[i+1][0] if i+1<len(chords) else dur
    m=(t>=st-0.6)&(t<en+0.6)
    env=np.clip(np.minimum((t-st+0.6)/1.2,(en+0.6-t)/1.2),0,1)
    for f in fr:
        mix+=m*env*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*f*2.001*t))*0.018
mix*= (1+0.15*np.sin(2*np.pi*0.25*t))
# soft kick pulse every ~0.6s from 5.4 to 27.5 (subtle)
def add(at,sig):
    i=int(at*sr); j=min(n,i+len(sig)); mix[i:j]+=sig[:j-i]
k=np.arange(int(sr*0.25))/sr
kick=np.sin(2*np.pi*(55+60*np.exp(-k*30))*k)*np.exp(-k*14)*0.16
for x in np.arange(5.9,29.4,0.6): add(x,kick)
for x in np.arange(29.6,35.0,1.2): add(x,kick*0.7)
pk=np.arange(int(sr*0.12))/sr
def pop(f=880,a=0.12): return np.sin(2*np.pi*f*pk)*np.exp(-pk*45)*a
for x in [0.2,0.85,1.5,2.0,3.15,3.35,3.55,3.9,6.0,6.2,7.0,8.75,10.3,10.6,14.05,14.5,16.4,19.55,19.8,25.3,25.5,26.8,27.0,29.9,30.2,31.4]: add(x,pop(1046))
for i in range(4): add(8.9+i*0.35,pop(659+i*110,0.12))
for x in [15.9,21.5]: add(x,pop(1568,0.09))
for f,d in [(1318.5,0),(1975.5,0.09)]: add(22.0+d,np.sin(2*np.pi*f*np.arange(int(sr*.6))/sr)*np.exp(-np.arange(int(sr*.6))/sr*6)*0.10)
# whooshes at transitions
wn=int(sr*0.5); w=np.random.default_rng(1).standard_normal(wn); 
w=np.convolve(w,np.ones(40)/40,'same')*np.hanning(wn)*0.12
for x in [2.9,5.7,8.1,15.0,20.6,25.0,29.4]: add(x,w)
mix=np.tanh(mix*1.4)/1.4
st=np.stack([mix,mix],1); st=(st/np.max(np.abs(st))*0.85*32767).astype(np.int16)
with wave.open('tower/audio-tower.wav','wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes(st.tobytes())
