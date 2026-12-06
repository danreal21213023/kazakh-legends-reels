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

t=np.arange(N)/SR
def drone_add(a,b,m1,m2,g):
    mask=np.clip((t-a)/0.8,0,1)*np.clip((b-t)/0.4,0,1)
    d=(np.sin(2*np.pi*hz(m1)*t)+0.4*np.sin(2*np.pi*hz(m2)*t))*g*mask
    music[:,0]+=d; music[:,1]+=d
def clank(g=0.5):
    d=1.6; n=int(d*SR); tt=np.arange(n)/SR
    y=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt/dd)*a for f,dd,a in [(212,0.9,1),(538,0.6,.6),(1290,0.35,.4),(2370,0.2,.3)])
    y+=bp(noise(d),1500,7000)*np.exp(-tt/0.015)*0.8
    return y*g
def tear(d=0.7,g=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; x=noise(d)
    crackle=(rng.uniform(0,1,n)<0.02)*rng.uniform(-1,1,n)
    y=bp(x,700,6000)*np.exp(-tt/0.25)+bp(crackle,1000,8000)*3*np.exp(-tt/0.4)
    return y*g
# ---------- music ----------
# hook (0-3.0): stars ping in as the lines draw, then the eyes open
for k in range(7): add(music,chime([D5,F4+12,G4+12,A4+12,C5+12,D5+12,F4+24][k],0.06,1.4),0.15+k*0.12,1,-0.6+0.2*k)
add(music,drum(1.1,80,0.5),0.3,0.95)
for tt,m in [(1.15,D3),(1.45,D3),(1.75,F3),(2.05,D3),(2.35,A3)]: add(music,pluck(m,0.6,0.35),tt,0.32,-0.1)
add(music,bowed(D3,2.6,0.07),0.4,1.0)
# Iron Stake (3.0-8.4): open, calm
drone_add(3.4,26.4,38,45,0.045)
for tt,m in [(3.6,D4),(4.2,A4),(4.8,G4),(5.4,A4),(6.0,C5),(6.6,A4),(7.2,G4),(7.8,D4)]: add(music,pluck(m,1.6,0.6),tt,0.3,0.25)
for b in np.arange(3.6,8.4,BEAT*2): add(music,drum(0.45,90,0.3),b,0.5)
# horses (8.4-13.2): dombra strum
strum_section(8.4,13.2,0.7)
for rs in [8.4]:
    for bt,m in [(0,D5),(1,C5),(1.5,A4),(2,G4),(3,A4),(4,C5),(5,A4),(5.5,G4),(6,F4),(7,D4)]: add(music,pluck(m,1.4,0.65),rs+bt*BEAT,0.28,0.3)
for b in np.arange(8.4,13.2,BEAT*4): add(music,drum(0.55,90,0.3),b,0.55)
# robbers (13.2-18.0): sneaky staccato
for k,tt in enumerate(np.arange(13.2,18.0,BEAT/2)):
    m=[D3,F3,G3,F3,D3,A3,G3,F3][k%8]; add(music,pluck(m,0.35,0.3)*np.exp(-np.arange(int(0.35*SR))/SR/0.07),tt,0.5,-0.2 if k%2 else 0.2)
for b in np.arange(13.2,18.0,BEAT*2): add(music,drum(0.5,70,0.18),b,0.5)
# stakes (18.0-21.6): drum roll into the tear
for k,tt in enumerate(np.arange(18.0,19.0,0.075)): add(music,drum(0.15+0.35*k/13,110,0.08),tt,0.7)
add(music,drum(1.5,55,0.8),19.0,1.0)
add(music,bowed(D3-1,2.6,0.12),19.0,1.0); add(music,bowed(A3-1,2.6,0.07),19.0,1.0)
for tt,m in [(19.8,F3),(20.4,E4-12),(21.0,D3)]: add(music,pluck(m,1.0,0.4),tt,0.35)
# round and round (21.6-26.4): accelerating strum
tt=21.6;dt=BEAT/2
while tt<26.2:
    strum(tt,D3,A3,0.8); tt+=dt; dt=max(BEAT/4,dt*0.94)
for b in np.arange(21.6,26.4,BEAT): add(music,drum(0.6,85,0.22),b,0.55)
for bt,m in [(0,D4),(1,F4),(2,G4),(3,A4),(4,C5),(5,D5),(6,F4+12),(7,G4+12)]: add(music,pluck(m,1.0,0.7),21.6+bt*BEAT,0.28,0.3)
# dawn (26.4-30.6): sunrise chord + bright melody
add(music,drum(1.2,75,0.6),26.4,0.9)
for m,dl in [(D3,0),(A3,.01),(D4,.02),(Fs4,.03),(A4,.04),(D5,.05)]: add(music,pluck(m,2.5,0.75),26.4+dl,0.3)
for st,m,d in [(26.6,A4,0.6),(27.2,B4,0.6),(27.8,D5,1.2),(29.0,A4,0.6),(29.6,D5,0.9)]: add(music,bowed(m,d+0.1,0.13),st,1.0,0.1)
strum_section(27.0,30.4,0.6,root=D3,fifth=A3)
# chart (30.6-34.8): quiet, curious
drone_add(30.6,34.9,38,45,0.035)
for tt,m in [(31.2,A4),(31.8,G4),(32.4,A4),(33.0,C5),(33.6,D5),(34.2,A4)]: add(music,pluck(m,1.4,0.6),tt,0.26,0.2)
for b in np.arange(30.6,34.8,BEAT*2): add(music,drum(0.4,90,0.25),b,0.45)
# end card (34.8-37.2)
strum_section(34.8,36.0,0.8,root=D3,fifth=A3)
for m,dl in [(D3,0),(A3,.015),(D4,.03),(Fs4,.045),(A4,.06),(D5,.075)]: add(music,pluck(m,1.3,0.75),36.0+dl,0.3)
add(music,drum(1.0,80,0.5),36.0,0.8)

for tt,d,gg,pan in [(3.1,0.8,0.5,0),(8.6,0.5,0.2,0),(13.55,0.7,0.35,-0.2),(18.3,0.5,0.3,0),(21.9,1.2,0.35,0.3),(26.4,0.9,0.35,0),(28.5,0.9,0.3,0),(30.6,0.6,0.5,0.2)]:
    add(sfx,whoosh(d,300,4000,gg),tt-d/2,1,pan)
add(sfx,clank(0.35),3.55,1,0)
# hooves while the horses walk
for k,tt in enumerate(np.arange(8.4,26.4,BEAT/2)): add(sfx,hoof(0.13 if tt<21.6 else 0.08),tt,1,-0.4 if k%2 else 0.4)
# word tags, caption ticks
for tt in [4.2,9.6,14.2,27.2]: add(sfx,snap(0.55),tt+0.02,1,-0.3)
for tt in [3.2,5.7,8.6,10.8,13.4,15.7,18.2,21.8,24.1,26.6,30.9,32.8]: add(sfx,tick(0.16,2000),tt+0.18,1,0.2)
for tt in [0.04,0.3,0.55]: add(sfx,tick(0.3,1500),tt,1)
add(sfx,snap(0.6),0.3,1)
# robbers wake (seven little pops)
for i in range(7): add(sfx,snap(0.22),13.45+i*0.09,1,-0.6+0.2*i)
# the tear
add(sfx,tear(0.9,0.45),19.0,1,0); add(sfx,thunk(0.5,70),19.02,1,0)
# swirl during the spin
n=int(4.4*SR); sw=bp(noise(4.4),400,3000)*np.sin(np.pi*np.arange(n)/n)**1.5*0.12*(0.6+0.4*np.sin(2*np.pi*np.cumsum(np.linspace(0.5,3,n))/SR))
add(sfx,sw,21.8,1,0)
# sunrise chimes
for k,m in enumerate([D5+12,A4+12,Fs4+12,D5+24]): add(sfx,chime(m,0.07,2.5),26.4+k*0.09,1,0.4-0.25*k)
# chart: pings as lines draw, pointer swish + ping
for k in range(7): add(sfx,chime([D5,F4+12,A4,C5,D5,A4+12,D5+12][k],0.05,1.0),30.95+k*0.135,1,-0.3+0.1*k)
add(sfx,whoosh(0.9,800,5000,0.18),32.8,1,0.2); add(sfx,chime(A4+12,0.09,2.0),33.8,1,0)
add(sfx,whoosh(1.0,500,3000,0.12),31.2,1,-0.3)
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
