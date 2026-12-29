import numpy as np, wave
SR=44100; D=14.0; N=int(SR*D); out=np.zeros(N); t_all=np.arange(N)/SR
rs=np.random.default_rng(2)
def add(sig,at,g=1.0):
    i=int(at*SR); j=min(N,i+len(sig))
    if j>i: out[i:j]+=sig[:j-i]*g
def env(n,a=.005,r=.1):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
# ring
mel=[1320,1760,1320,1760,1568,1976,1568,1976]
for k in range(2):
    for i,f in enumerate(mel):
        n=int(.075*SR);tt=np.arange(n)/SR
        add((np.sign(np.sin(2*np.pi*f*tt))*.5+np.sin(2*np.pi*f*tt)*.5)*env(n,.002,.05),0.3+k*0.6+i*0.07,0.17)
n=int(1.3*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*150*tt)*np.sign(np.sin(2*np.pi*6*tt)).clip(0),0.3,0.12)
# popup chime
for f,a in[(1568,1.2),(2093,1.27)]:
    n=int(.4*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*f*tt)*np.exp(-tt*9),a,0.18)
# phone-voice gibberish
def voice(a,b,base,g):
    t=a
    while t<b:
        l=0.07+rs.random()*0.06;n=int(l*SR);tt=np.arange(n)/SR
        f0=base*(0.85+rs.random()*0.4)
        ph=2*np.pi*np.cumsum(f0*(1+0.08*np.sin(2*np.pi*5*tt)))/SR
        saw=sum(np.sin(k*ph)/k for k in range(1,9))
        form=np.sin(2*np.pi*(700+rs.random()*900)*tt)*0.4+1
        add(saw*form*np.sin(np.pi*tt/l),t,g); t+=l+ (0.02 if rs.random()>.2 else 0.1)
voice(1.65,2.75,260,0.10); voice(2.95,4.8,270,0.10); voice(7.05,7.7,300,0.06)
# mmh
n=int(.55*SR);tt=np.arange(n)/SR;add(sum(np.sin(2*np.pi*k*170*tt*(1-0.05*tt))/k for k in range(1,5))*np.sin(np.pi*tt/.55),5.45,0.08)
# beat
bpm=96;beat=60/bpm
def kick():
    n=int(.35*SR);tt=np.arange(n)/SR;f=50+90*np.exp(-tt*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*8)
def snare():
    n=int(.2*SR);return rs.normal(0,1,n)*np.exp(-np.arange(n)/SR*22)*.6
def hat():
    n=int(.05*SR);x=np.diff(rs.normal(0,1,n),prepend=0);return x*np.exp(-np.arange(n)/SR*80)*.25
def bassn(f,l):
    n=int(l*SR);tt=np.arange(n)/SR;return (np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/.01)*np.exp(-tt*2.5)
roots=[73.4,73.4,87.3,65.4]
def section(a,b,g,bass=True,hats=True):
    k=0;t=a
    while t<b-0.01:
        bi=k%4
        if bi in(0,2) or (bi==3 and k%8==7): add(kick(),t,.9*g)
        if bi in(1,3): add(snare(),t,.5*g)
        if hats: add(hat(),t,g);add(hat(),t+beat/2,.7*g)
        if bass and bi==0: add(bassn(roots[(k//4)%4],beat*3.5),t,.45*g)
        k+=1;t+=beat
section(1.2,5.0,0.18,bass=False,hats=False)
section(5.0,6.45,0.15,bass=False,hats=False)
section(8.0,11.0,0.45)
section(11.0,14.0,0.9)
for f in[293.7,349.2,440,523.3]:
    n=int(3*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.3)*np.exp(-tt*.4),11.0,0.06)
# drop sfx
n=int(.45*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*np.cumsum(1500-1000*tt/.45)/SR),6.5,0.12)
add(kick(),6.95,0.8);add(kick(),7.15,0.25)
# typing / click / cha-ching
for i in range(9): add(hat()*3,8.4+i*0.11+rs.random()*.03,0.35)
add(hat()*4,9.5,0.6)
for f,a in[(2093,9.62),(2637,9.7),(3136,9.78)]:
    n=int(.6*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*f*tt)*np.exp(-tt*6),a,0.2)
for i in range(8):
    n=int(.4*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*(2500+i*300)*tt)*np.exp(-tt*8),11.05+i*.05,0.05)
out*=np.clip((14-t_all)/0.35,0,1); out=out/np.max(np.abs(out))*0.89
w=wave.open('audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
