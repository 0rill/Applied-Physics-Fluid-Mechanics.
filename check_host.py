from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent/'data'
a=np.genfromtxt(p/'replay_adc.csv',delimiter=',',skip_header=1)
b=np.genfromtxt(p/'host_results.csv',delimiter=',',skip_header=1)
assert np.array_equal(a[:,0],b[:,0]); mask=np.isfinite(a[:,4:6]).all(axis=1)
assert np.array_equal(mask,np.isfinite(b[:,1:3]).all(axis=1))
diff=np.max(abs(a[mask,4:6]-b[mask,1:3]),axis=0)
labels=(a[mask,4]<.8).astype(int)+2*(a[mask,5]<.8).astype(int)
print('Valid:',mask.sum(),'Max abs difference:',diff,'Labels match:',np.array_equal(labels,b[mask,3]))
assert np.max(diff)<1e-5 and np.array_equal(labels,b[mask,3])
