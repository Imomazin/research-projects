"""Post-audit diagnostic: isolate partition boundary convention holding other controlled code fixed.
Exploratory, not part of originally frozen primary protocol."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,pandas as pd
from scipy.special import expit
from sklearn.model_selection import train_test_split
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import legacy_controlled as LC
X,Y,LI=LC.load('inputs/taiwan.xls')
def run(seed):
    seed=int(seed)
    tr,te=train_test_split(np.arange(len(Y)),test_size=.2,stratify=Y,random_state=seed)
    mu=X[tr].mean(0);sd=X[tr].std(0);sd[sd==0]=1
    xx=(X-mu)/sd;edges=np.unique(np.quantile(X[tr, LI],np.linspace(0,1,6)))
    _,ev=train_test_split(np.arange(len(te)),test_size=.5,stratify=Y[te],random_state=seed)
    rows=[]
    for side in ('left','right'):
        seg=np.searchsorted(edges[1:-1],X[tr, LI],side=side)
        c=[dict(X=xx[tr[seg==j]],y=Y[tr[seg==j]],limit=X[tr[seg==j],LI],seg=seg[seg==j]) for j in range(5)]
        c=LC.severe(c,np.random.RandomState(seed))
        w=LC.train(c,23,'D2',np.random.RandomState(seed+1))
        mx=np.vstack([v['X'] for v in c]);my=np.concatenate([v['y'] for v in c])
        sm=LC.loss_score(expit(mx@w[:-1]+w[-1]),my);sn=LC.loss_score(expit(xx[te]@w[:-1]+w[-1]),Y[te])
        for pool,k,non in [('full_4000',4000,np.arange(len(te))),('refhalf_3000',3000,ev),('full_3000',3000,np.arange(len(te)))]:
            r=np.random.RandomState(seed+2);mi=r.choice(len(mx),k,False);ni=r.choice(non,k,False)
            a,_=LC.adv_and_tpr(sm[mi],sn[ni]);rows.append(dict(seed=seed,boundary=side,pool=pool,advantage=a,min_client=min(len(v['y']) for v in c),n_train=len(mx),default_rate=my.mean()))
    return rows
if __name__=='__main__':
    rows=[]
    with ProcessPoolExecutor(max_workers=3) as e:
        for i,r in enumerate(e.map(run,range(17286,17386))):
            rows+=r
            if (i+1)%10==0:print('partition bridge',i+1,flush=True)
    pd.DataFrame(rows).to_csv('revision/results/partition_bridge.csv',index=False)
