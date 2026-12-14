from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import csv, json
ROOT=Path(__file__).resolve().parent
D=ROOT/'data'; D.mkdir(exist_ok=True)
A1,A2,K1,K2=.025,.030,.00045,.00034
T=np.arange(361,dtype=float); FS_H=.8; FS_Q=.00025
CASES={'normal':(1.,1.),'link':(.60,1.),'outlet':(1.,.60),'both':(.60,.60)}
def flow(t): return .00010 if t<60 else (.00013 if t<210 else .00009)
def plant(case):
    a,b=CASES[case]; q0=flow(0); h2=(q0/K2)**2; h1=h2+(q0/K1)**2
    z=np.array([h1,h2,0.,0.]); res=[]
    for start,end in [(0,60),(60,120),(120,210),(210,360)]:
        q=flow(start); aa,bb=(1.,1.) if start<120 else (a,b)
        def rhs(t,z):
            dh=z[0]-z[1]; q12=aa*K1*np.sign(dh)*np.sqrt(abs(dh)); qo=bb*K2*np.sqrt(max(z[1],0))
            return [(q-q12)/A1,(q12-qo)/A2,q,qo]
        sol=solve_ivp(rhs,(start,end),z,t_eval=np.arange(start,end+1),rtol=1e-9,atol=1e-11,max_step=.5)
        assert sol.success; res.extend(sol.y.T if start==0 else sol.y.T[1:]); z=sol.y[:,-1]
    z=np.array(res); q=np.array([flow(t) for t in T]); truth=np.where(T[:,None]>=120,[a,b],[1.,1.]); dh=z[:,0]-z[:,1]; q12=truth[:,0]*K1*np.sign(dh)*np.sqrt(abs(dh)); qo=truth[:,1]*K2*np.sqrt(z[:,1]);
    balance=A1*(z[:,0]-h1)+A2*(z[:,1]-h2)-z[:,2]+z[:,3]
    return z[:,:2],q,truth,q12,qo,np.max(abs(balance))
def sample(h,q,rng,sigma=.0015):
    y=np.column_stack([h+rng.normal(0,sigma,h.shape),q+rng.normal(0,1e-6,len(q))]); fs=np.array([FS_H,FS_H,FS_Q]); adc=np.rint(np.clip(y/fs,0,1)*1023).astype(int); return adc,adc*fs/1023
# Left rectangle for q (zero-order hold), trapezoid for level-dependent terms.
def estimate(y,W):
    h1,h2,q=y.T; dh=h1-h2; f1=K1*np.sign(dh)*np.sqrt(abs(dh)); f2=K2*np.sqrt(np.maximum(h2,0)); out=np.full((len(y),2),np.nan)
    for i in range(W,len(y)):
        j=i-W; s1=np.sum((f1[j:i]+f1[j+1:i+1])*.5); s2=np.sum((f2[j:i]+f2[j+1:i+1])*.5); u=np.sum(q[j:i]); d1=A1*(h1[i]-h1[j]); d2=A2*(h2[i]-h2[j]);
        if abs(s1)>W*1e-5 and s2>W*1e-5: out[i]=[(u-d1)/s1,(u-d1-d2)/s2]
    return out
def labels(est):
    return np.where(np.isfinite(est).all(axis=1),(est[:,0]<.8).astype(int)+2*(est[:,1]<.8).astype(int),-1)
def save(name,arr,header): np.savetxt(D/name,arr,delimiter=',',header=header,comments='',fmt='%.10g')
def main():
    plants={k:plant(k) for k in CASES}; rng=np.random.default_rng(20261212); summary=[]; confusion=np.zeros((4,4),int); examples={}
    for ci,(case,p) in enumerate(plants.items()):
        h,q,true,q12,qo,bal=p; adc,y=sample(h,q,np.random.default_rng(10+ci)); e1=estimate(y,1); e30=estimate(y,30); examples[case]=(adc,e30)
        save(case+'.csv',np.column_stack([T,h,y[:,:2],q*60000,q12*60000,qo*60000,true,e1,e30,labels(e30)]),'t,h1,h2,h1_meas,h2_meas,qin_Lmin,q12_Lmin,qout_Lmin,alpha,beta,alpha_1,beta_1,alpha_30,beta_30,class')
        mask=T>=150; errors={w:[] for w in [1,10,30,60]}; accs={w:[] for w in errors}; delays=[]; false=[]
        for run in range(50):
            _,ys=sample(h,q,rng); 
            for w in errors:
                e=estimate(ys,w); lab=labels(e); m=T>=180; errors[w].append(np.sqrt(np.nanmean((e[m]-true[m])**2,axis=0))); accs[w].append(np.mean(lab[m]==ci))
                if w==30:
                    for k in range(4): confusion[ci,k]+=np.sum(lab[m]==k)
                    false.append(np.mean(lab[(T>=30)&(T<120)]!=0))
                    if ci:
                        hits=[i for i in range(120,356) if np.all(lab[i:i+5]==ci)]; delays.append(hits[0]-120 if hits else np.nan)
        for w in errors:
            r=np.mean(errors[w],axis=0); summary.append([ci,w,*r,np.mean(accs[w])*100,np.mean(false)*100 if w==30 else np.nan,np.nanmedian(delays) if w==30 and delays else np.nan])
    save('summary.csv',summary,'case,window,rmse_alpha,rmse_beta,accuracy_pct,false_alarm_pct,median_delay_s'); save('confusion.csv',confusion,'normal,link,outlet,both')
    adc,e=examples['both']; save('replay_adc.csv',np.column_stack([T,adc,e]),'t,adc_h1,adc_h2,adc_q,alpha_py,beta_py')
    with open(ROOT/'arduino'/'replay.h','w') as f:
        f.write('#pragma once\n#include <avr/pgmspace.h>\nconst uint16_t replay[][3] PROGMEM = {\n'); f.writelines('{%d,%d,%d},\n'%tuple(row) for row in adc); f.write('};\nconst unsigned int N_REPLAY=sizeof(replay)/sizeof(replay[0]);\n')
    stats={'max_mass_balance_m3':max(p[-1] for p in plants.values()),'max_level_m':max(float(p[0].max()) for p in plants.values()),'seed':20261212,'runs_per_case':50}
    (D/'stats.json').write_text(json.dumps(stats,indent=2)); print(stats); print(np.array(summary)); print(confusion)
if __name__=='__main__': main()
