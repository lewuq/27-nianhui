"""Original 120 BPM electronic cue, 10 bars."""
from math import exp, sin, tau, tanh
from array import array
from random import Random
import wave

rng=Random(27)
samples=array('h')
for i in range(48000*20):
    t=i/48000
    u=t%.5
    a=t%.25
    root=[55,55,43.654,49,55,65.406,43.654,49,55,55][int(t//2)]
    f=root*[4,6,8,12,9,8,6,4][int(t*4)%8]
    kick=.72*exp(-11*u)*sin(tau*(48*u+2.9*(1-exp(-44*u))))
    noise=rng.uniform(-1,1)
    hats=noise*.12*exp(-70*a)
    snare=noise*.23*exp(-22*((t+.5)%1))
    bass=.31*tanh(2*sin(tau*root*u))*sin(tau*u)**2
    lead=.14*(sin(tau*f*a)+.23*sin(tau*2*f*a))*exp(-10*a)*min(1,200*a)
    samples.append(int(24500*tanh(kick+bass+hats+snare+lead)*min(1,t*4,(20-t)*1.3)))
with wave.open('pulse.wav','wb') as out:
    out.setparams((1,2,48000,0,'NONE','NONE'))
    out.writeframes(samples.tobytes())
