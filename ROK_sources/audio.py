import numpy as np, wave
SR=44100; D=14.0; N=int(SR*D); out=np.zeros(N)
t_all=np.arange(N)/SR
def add(sig,at,g=1.0):
    i=int(at*SR); j=min(N,i+len(sig))
    if j>i: out[i:j]+=sig[:j-i]*g
def env(n,a=0.005,r=0.1):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/r); return e
rs=np.random.default_rng(1)
# ring: flip-phone melody
mel=[1320,1760,1320,1760,1568,1976,1568,1976]
for k in range(3):
    for i,f in enumerate(mel):
        n=int(.075*SR); tt=np.arange(n)/SR
        s=np.sign(np.sin(2*np.pi*f*tt))*0.5+np.sin(2*np.pi*f*tt)*0.5
        add(s*env(n,.002,.05),0.5+k*0.6+i*0.07,0.18)
# vibration buzz
n=int(1.7*SR);tt=np.arange(n)/SR
add(np.sin(2*np.pi*150*tt)*np.sign(np.sin(2*np.pi*6*tt)).clip(0)*0.5,0.5,0.25)
# beat
bpm=96; beat=60/bpm
def kick():
    n=int(.35*SR);tt=np.arange(n)/SR; f=50+90*np.exp(-tt*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*8)
def snare():
    n=int(.2*SR); return rs.normal(0,1,n)*np.exp(-np.arange(n)/SR*22)*0.6
def hat():
    n=int(.05*SR); x=rs.normal(0,1,n); x=np.diff(x,prepend=0); return x*np.exp(-np.arange(n)/SR*80)*0.25
def bassn(f,l):
    n=int(l*SR);tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*np.minimum(1,tt/0.01)*np.exp(-tt*2.5)
roots=[73.4,73.4,87.3,65.4]  # D D F C
def section(a,b,g,bass=True):
    k=0; t=a
    while t<b-0.01:
        bi=k%4
        if bi in(0,2) or (bi==3 and k%8==7): add(kick(),t,0.9*g)
        if bi in(1,3): add(snare(),t,0.5*g)
        add(hat(),t,g); add(hat(),t+beat/2,0.7*g)
        if bass and bi==0: add(bassn(roots[(k//4)%4],beat*3.5),t,0.45*g)
        k+=1; t+=beat
section(2.2,4.6,0.35,bass=False)
section(4.6,5.5,0.25,bass=False)
section(7.8,10.6,0.45)
section(10.6,13.9,0.9)
# chord pad at end
for f in [293.7,349.2,440,523.3]:
    n=int(3.3*SR);tt=np.arange(n)/SR
    add(np.sin(2*np.pi*f*tt)*np.minimum(1,tt/.3)*np.exp(-tt*.4),10.6,0.06)
# impact "QUOI"
n=int(.6*SR);tt=np.arange(n)/SR
add(np.sin(2*np.pi*np.cumsum(400*np.exp(-tt*6)+40)/SR)*np.exp(-tt*5)+rs.normal(0,1,n)*np.exp(-tt*15)*.4,5.55,0.6)
# whoosh
n=int(.5*SR);x=rs.normal(0,1,n);x=np.convolve(x,np.ones(12)/12,'same');add(x*np.sin(np.linspace(0,np.pi,n))*1.2,6.38,0.5)
# phone fall whistle + thud
n=int(.6*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*np.cumsum(1400-1000*tt/0.6)/SR)*0.15,6.45,1)
add(kick()*1.0,7.05,0.8); add(kick(),7.25,0.25)
# typing clicks
for i in range(10): add(hat()*3,8.35+i*0.1+rs.random()*0.03,0.35)
add(hat()*4,9.5,0.6)
# cha-ching
for f,at in[(2093,9.62),(2637,9.7),(3136,9.78)]:
    n=int(.6*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*f*tt)*np.exp(-tt*6),at,0.2)
# logo shimmer
for i in range(8):
    n=int(.4*SR);tt=np.arange(n)/SR;add(np.sin(2*np.pi*(2500+i*300)*tt)*np.exp(-tt*8),10.65+i*0.05,0.05)
fade=np.clip((14-t_all)/0.5,0,1); out*=fade
out=out/np.max(np.abs(out))*0.89
w=wave.open('audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
