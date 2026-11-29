import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, pyloudnorm as pyln
SR=48000; DUR=37.2; N=int(SR*DUR); BEAT=0.6
rng=np.random.default_rng(7)
music=np.zeros((N,2)); sfx=np.zeros((N,2))
def add(bus,sig,t,gain=1.0,pan=0.0):
    i=int(t*SR);
    if i>=N: return
    s=sig[:N-i]*gain; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    bus[i:i+len(s),0]+=s*l*1.41; bus[i:i+len(s),1]+=s*r*1.41
def hz(m): return 440*2**((m-69)/12)
def ks(f,dur=1.6,bright=0.6,damp=0.996):  # Karplus-Strong pluck (dombra-like)
    n=int(dur*SR); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p)
    buf=ss.lfilter([bright,1-bright],[1],buf) if bright<1 else buf
    out=np.zeros(n); b=buf.copy(); idx=0
    for k in range(n):
        v=b[idx]; nxt=b[(idx+1)%p]; b[idx]=damp*0.5*(v+nxt); out[k]=v; idx=(idx+1)%p
    # body resonance + attack click
    out=ss.lfilter(*ss.butter(2,[180/(SR/2),3800/(SR/2)],'band'),out)*1.6+out*0.4
    env=np.minimum(1,np.arange(n)/(0.002*SR)); return out*env
cache={}
def pluck(m,dur=1.4,bright=0.55):
    k=(m,dur,bright)
    if k not in cache: cache[k]=ks(hz(m),dur,bright)
    return cache[k]
def noise(d): return rng.uniform(-1,1,int(d*SR))
def bp(x,lo,hi,o=2): return ss.lfilter(*ss.butter(o,[lo/(SR/2),hi/(SR/2)],'band'),x)
def lp(x,f,o=2): return ss.lfilter(*ss.butter(o,f/(SR/2)),x)
def hp(x,f,o=2): return ss.lfilter(*ss.butter(o,f/(SR/2),'high'),x)
def envAD(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def drum(gain=1,f0=95,d=0.35):
    n=int(0.9*SR); t=np.arange(n)/SR; f=f0*(1+1.2*np.exp(-t*30)); ph=2*np.pi*np.cumsum(f)/SR
    body=np.sin(ph)*np.exp(-t/d); skin=bp(noise(0.9),300,2500)*np.exp(-t/0.04)*0.35
    return (body+skin)*gain
D3,F3,G3,A3,C4,D4,E4,F4,Fs4,G4,A4,B4,C5,D5=50,53,55,57,60,62,64,65,66,67,69,71,72,74
# ---------- strum pattern (dombra "катпа" feel) ----------
def strum(t,root=D3,fifth=G3,vel=1.0,up=False):
    for j,m in enumerate([root,fifth] if not up else [fifth,root]):
        add(music,pluck(m,1.2,0.5),t+j*0.012,0.22*vel,pan=-0.25+0.5*j)
def strum_section(a,b,vel,root=D3,fifth=A3):
    t=a
    while t<b-0.01:
        strum(t,root,fifth,vel); strum(t+BEAT*0.5,root,fifth,vel*0.55,up=True); strum(t+BEAT*0.75,root,fifth,vel*0.7)
        t+=BEAT
# ---------- bowed kobyz voice ----------
def bowed(m,dur,g=0.2,vib=5.5):
    n=int(dur*SR); tt=np.arange(n)/SR; f=hz(m)*(1+0.004*np.sin(2*np.pi*vib*tt)*np.clip(tt/0.3,0,1))
    ph=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*ph)/k*(0.9 if k%2 else 0.6) for k in range(1,14))
    y=bp(y,180,3200)+0.25*bp(noise(dur),900,4000)*0.15
    env=np.minimum(1,tt/0.12)*np.minimum(1,(dur-tt)/0.25).clip(0,1)
    return y*env*g
def hoof(g=0.25):
    d=0.12; n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*140*tt)*np.exp(-tt/0.03)+lp(noise(d),900)*np.exp(-tt/0.02)*0.6)*g
def scrape(g=0.2,d=0.25):
    n=int(d*SR); return bp(noise(d),1200,5000)*np.sin(np.pi*np.arange(n)/n)**0.6*g
def thunk(g=0.5,f0=160):
    n=int(0.4*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f0*(1+0.5*np.exp(-tt*40))*tt)*np.exp(-tt/0.09)+bp(noise(0.4),300,2000)*np.exp(-tt/0.02)*0.5)*g
def hiss(d,g=0.12):
    n=int(d*SR); tt=np.arange(n)/SR; return bp(noise(d),3500,9000)*(0.5+0.5*np.sin(2*np.pi*1.7*tt))**2*np.minimum(1,tt/0.3)*np.minimum(1,(d-tt)/0.3).clip(0,1)*g
# hook (0-3.2)
for tt,m,g in [(0.06,D4,.5),(0.34,A4,.8),(0.62,G4,.55),(0.9,F4,.45),(1.15,D4,.5),(1.5,C4,.4),(1.85,D4,.55)]:
    add(music,pluck(m+12 if m<60 else m,1.6,0.7),tt,g*0.55,0.15)
add(music,drum(1.1,80,0.5),0.34,0.95); add(music,drum(.6,110,.25),1.15,0.5)
add(music,bowed(D3,3.0,0.09),0.3,1.0)
strum_section(1.8,3.0,0.55)
# journey (3-13.2)
strum_section(3.0,13.2,0.75)
mel=[(0,D5),(1,C5),(1.5,A4),(2,G4),(3,A4),(4,C5),(5,A4),(5.5,G4),(6,F4),(7,D4)]
for rs in [3.0,3.0+BEAT*8]:
    for bt,m in mel: add(music,pluck(m,1.4,0.65),rs+bt*BEAT,0.3,0.3)
t=np.arange(N)/SR
drone=(np.sin(2*np.pi*hz(38)*t)+0.4*np.sin(2*np.pi*hz(45)*t))*0.05
dmask=np.clip((t-3.0)/1.0,0,1)*np.clip((24.6-t)/0.15,0,1)
music[:,0]+=drone*dmask; music[:,1]+=drone*dmask
for b in np.arange(3.0,13.2,BEAT*4): add(music,drum(0.55,90,0.3),b,0.6)
# graves (8.4-13.2): darker, low pluck answers
for tt,m in [(8.4,A3),(9.6,F3),(10.8,D3),(12.0,F3)]: add(music,pluck(m,1.8,0.45),tt,0.3,-0.2)
add(music,drum(0.9,65,0.5),10.8,0.8)
# Syr Darya (13.2-18): open fifths, building
strum_section(13.8,18.0,0.6)
for tt,m in [(13.8,D4),(14.4,A4),(15.0,G4),(15.6,A4),(16.2,C5),(16.8,D5)]: add(music,pluck(m,1.4,0.7),tt,0.3,0.25)
# kobyz music (18.6-24.6)
add(music,bowed(D3,6.2,0.10),18.5,1.0)
for st,m,d in [(18.6,D4,1.2),(19.8,F4,0.6),(20.4,G4,0.6),(21.0,A4,1.2),(22.2,C5,0.6),(22.8,A4,0.6),(23.4,G4,0.6),(24.0,D4,0.75)]:
    add(music,bowed(m,d+0.1,0.16),st,1.0,0.1)
for b in np.arange(18.6,24.1,BEAT):
    add(music,drum(0.5,85,0.25),b,0.45); add(music,pluck(D3,0.8,0.4),b,0.18,-0.3)
# silence after 24.6: low wind + slow heartbeat
add(music,lp(noise(4.6),600)*np.sin(np.pi*np.arange(int(4.6*SR))/(4.6*SR))**0.5*0.22,24.5,1.0)
add(music,bowed(D3,4.2,0.05),24.6,1.0)
for tt in [26.4,27.6,28.8,30.0]:
    add(music,drum(0.45,55,0.18),tt,0.6); add(music,drum(0.3,55,0.14),tt+0.22,0.45)
# snake tension (28.8-31.2)
for k,tt in enumerate(np.arange(28.8,31.2,BEAT/4)):
    prog=(tt-28.8)/2.4; add(music,pluck([A4,A4,C5,D5][int(prog*4)],0.5,0.8),tt,0.05+0.12*prog,0.35)
n=int(1.0*SR); add(music,bp(noise(1.0),800,6000)*np.linspace(0,1,n)**2*0.1,30.2,1.0)
add(music,drum(1.4,60,0.7),31.2,1.0)
# sunrise epilogue (32.4-34.8)
add(music,drum(1.2,75,0.6),32.4,0.9)
for m,dl in [(D3,0),(A3,.01),(D4,.02),(Fs4,.03),(A4,.04),(D5,.05)]: add(music,pluck(m,2.5,0.75),32.4+dl,0.3)
for st,m,d in [(32.6,A4,0.6),(33.2,B4,0.6),(33.8,D5,1.2)]: add(music,bowed(m,d+0.1,0.15),st,1.0,0.1)
strum_section(33.0,34.8,0.7,root=D3,fifth=A3)
# end card (34.8-37.2)
strum_section(34.8,36.0,0.8,root=D3,fifth=A3)
for m,dl in [(D3,0),(A3,.015),(D4,.03),(Fs4,.045),(A4,.06),(D5,.075)]: add(music,pluck(m,1.3,0.75),36.0+dl,0.3)
add(music,drum(1.0,80,0.5),36.0,0.8)
# ---------- SFX ----------
def whoosh(d=0.45,lo=400,hi=3500,g=0.35):
    n=int(d*SR); x=noise(d); sweep=np.linspace(0,1,n)
    y=np.zeros(n);
    for seg in range(8):
        a=seg*n//8; b=(seg+1)*n//8; f=lo+(hi-lo)*np.sin(np.pi*(a/n))
        y[a:b]=bp(x,max(80,f*0.6),min(18000,f*1.6))[a:b]
    env=np.sin(np.pi*sweep)**1.5; return y*env*g
def snap(g=0.5):
    x=hp(noise(0.05),2500)*envAD(int(0.05*SR),0.0005,0.012); n=int(0.12*SR); tt=np.arange(n)/SR
    blip=np.sin(2*np.pi*(900+700*np.exp(-tt*30))*tt)*np.exp(-tt/0.04)*0.4
    y=np.zeros(n); y[:len(x)]+=x; y+=blip; return y*g
def tick(g=0.2,f=3000):
    n=int(0.03*SR); return hp(noise(0.03),f)*envAD(n,0.0003,0.006)*g
def chime(m,g=0.2,d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; f=hz(m)
    return sum(np.sin(2*np.pi*f*k*tt)*np.exp(-tt/(d/(k*0.8)))*a for k,a in [(1,1),(2.76,.4),(5.4,.2)])*envAD(n,0.002,d)*g
# page turns + scene whooshes
for tt,d,gg,pan in [(3.2,0.5,0.45,0.3),(4.9,0.5,0.45,0.0),(6.6,0.5,0.45,-0.3),(8.4,0.5,0.25,0),(13.2,0.8,0.45,0.2),(18.0,0.6,0.3,0),(24.4,0.6,0.2,0),(28.8,0.6,0.25,0),(32.4,0.9,0.45,0)]:
    add(sfx,whoosh(d,300,4000,gg),tt-d/2,1,pan)
# hoof thumps while the camel walks
for tt in np.arange(0.0,8.6,BEAT/2): add(sfx,hoof(0.22),tt,1,-0.1)
for tt in np.arange(13.2,15.2,BEAT/2): add(sfx,hoof(0.18),tt,1,-0.2)
# word tags, caption ticks
for tt in [4.2,9.6,19.0,29.5]: add(sfx,snap(0.55),tt+0.02,1,-0.3)
for tt in [3.2,5.7,8.6,10.8,13.4,15.7,18.2,21.0,24.2,26.5,29.0,32.6]: add(sfx,tick(0.16,2000),tt+0.18,1,0.2)
for tt in [0.06,0.34,1.15]: add(sfx,tick(0.3,1500),tt,1)
add(sfx,snap(0.6),0.34,1)
# digging
for tt in np.arange(8.6,13.0,0.8): add(sfx,scrape(0.16),tt,1,0.25); add(sfx,thunk(0.12,220),tt+0.3,1,0.3)
# kobyz assembly
add(sfx,thunk(0.55,150),15.75,1); add(sfx,thunk(0.45,260),16.35,1,0.1)
add(sfx,pluck(A4,1.2,0.9),16.95,0.35,0.0); add(sfx,pluck(D5,1.2,0.9),17.05,0.3,0.0)
add(sfx,whoosh(0.35,1200,5000,0.2),17.25,1,0.3)
# rings shimmer on each beat
for k,b in enumerate(np.arange(18.6,24.1,BEAT)): add(sfx,chime([D5,F4+12,A4,C5][k%4],0.05,1.2),b,1,0.3-0.15*(k%4))
# bow stops: a scratchy fade
add(sfx,bp(noise(0.4),600,3000)*np.linspace(1,0,int(0.4*SR))*0.08,24.4,1,0)
# snake
add(sfx,hiss(2.9,0.10),28.2,1,0.35)
add(sfx,hiss(0.5,0.22),30.95,1,0.2)
# lunge: hit + a broken-string snap
add(sfx,snap(0.7),31.2,1,0); add(sfx,pluck(D5+12,0.6,1.0)*np.exp(-np.arange(int(0.6*SR))/SR/0.08),31.22,0.4,0)
# sunrise chimes + wind
for k,m in enumerate([D5+12,A4+12,Fs4+12,D5+24]): add(sfx,chime(m,0.07,2.5),32.4+k*0.09,1,0.4-0.25*k)
add(sfx,lp(noise(2.4),1200)*np.sin(np.pi*np.arange(int(2.4*SR))/(2.4*SR))*0.06,32.4,1,0)
for tt in [35.1,35.4,35.7,36.0]: add(sfx,tick(0.22,1800),tt,1)
add(sfx,snap(0.45),36.3,1)
# ---------- mix ----------
fade=np.ones(N); fl=int(0.5*SR); fade[-fl:]=np.linspace(1,0,fl)**2
def finalize(m,s,mg,sg,target=None,gain=None):
    x=(m*mg+s*sg)*fade[:,None]
    x=ss.lfilter(*ss.butter(1,30/(SR/2),'high'),x,axis=0)
    meter=pyln.Meter(SR)
    if gain is None: gain=10**((target-meter.integrated_loudness(x))/20)
    x=x*gain; pk=np.max(np.abs(x))
    if pk>0.75: x=np.tanh(x/0.75)*0.75  # soft limit
    return x,gain,meter.integrated_loudness(x)
full,g,L=finalize(music,sfx,1.0,0.9,target=-13.3)
bed,_,L2=finalize(music,sfx,0.28,0.5,gain=g)
print('full LUFS %.1f peak %.2f | bed LUFS %.1f peak %.2f'%(L,np.max(np.abs(full)),L2,np.max(np.abs(bed))))
wf.write('mix_full.wav',SR,(full*32767).astype(np.int16)); wf.write('mix_voicebed.wav',SR,(bed*32767).astype(np.int16))
