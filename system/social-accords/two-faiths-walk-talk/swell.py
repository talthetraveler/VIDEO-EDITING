"""swell.wav: the soft rising air that opens the film and leads into each light flash. Made here from noise + three thin bell tones; loudness and brightness follow
the numbers measured on the reel (25 steps of 80 ms). It builds from almost nothing and STOPS on the cut (1.86 s), so it never sits on the words."""
import numpy as np,os,sys
from scipy.signal import stft,istft
from scipy.ndimage import gaussian_filter
import soundfile as sf
P=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); SR=48000
# level per 0.1 s (dB) and brightness centre (Hz)
L=[-46,-40,-37,-36,-36,-35,-34,-33,-32,-31,-30,-29,-27,-25,-23,-20,-17,-14.5,-13.5]; C=[700,750,800,900,1000,1100,1200,1300,1400,1500,1700,1900,2200,2500,2800,3100,3400,3700,3900]
def make(seed=5):
    n=int(2.35*SR); t=np.arange(n)/SR; r=np.random.default_rng(seed); out=[]
    for ch in range(2):
        f,tt,Z=stft(r.standard_normal(n),SR,nperseg=2048,noverlap=1536); lv=np.interp(tt,np.arange(19)*.1,L); c=np.interp(tt,np.arange(19)*.1,C)
        H=np.exp(-.5*(np.log2((f[:,None]+30)/c[None])/1.15)**2)/np.sqrt(1+(f[:,None]/900)); _,x=istft(Z*H,SR,nperseg=2048,noverlap=1536); x=x[:n]; e=np.sqrt(np.convolve(x**2,np.ones(2400)/2400,"same"))+1e-9; x=x/e*10**(np.interp(t,np.arange(19)*.1,L)/20)*.85
        for q,a,p in ((2620,.5,0),(5010,.32,1),(7830,.14,2)): x+=np.sin(2*np.pi*(q+(3 if ch else 0))*t+p)*(.75+.25*np.sin(2*np.pi*4.3*t+p))*np.clip((t-1.05)/.8,0,1)**2*a*10**(-17/20)
        x*=np.where(t<1.86,1,np.exp(-(t-1.86)/.07)); x*=np.clip(t/.08,0,1); out.append(x)
    return np.stack(out,1)
if __name__=="__main__": sf.write(P+"/swell.wav",make().astype(np.float32),SR,subtype="FLOAT")
