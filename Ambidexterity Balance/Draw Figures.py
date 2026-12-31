from pathlib import Path
import numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':10,'figure.dpi':220})
p=R/'figures';p.mkdir(exist_ok=True)
c=pd.read_csv(R/'outputs/Surface Contrasts.csv')
c=c[(c.specification=='Primary')&(c.model=='Surface and capability')]
samples=[('Manager survey','Joint innovation'),('Indonesian higher education','Competitive advantage')]
labels=['Higher joint level','Balance vs exploration tilt','Balance vs exploitation tilt','Balance vs average tilt']
fig,ax=plt.subplots(figsize=(8.0,3.35))
for i,(s,o) in enumerate(samples):
 d=c[(c['sample']==s)&(c['outcome']==o)].iloc[:4]
 y=np.arange(4)+(i-.5)*.21
 x=d.estimate.values*100;lo=d.ci_lower.values*100;hi=d.ci_upper.values*100
 ax.errorbar(x,y,xerr=[x-lo,hi-x],fmt='o' if i==0 else 's',capsize=3,label=s,color=['#245573','#a1582e'][i],lw=1.4,ms=5)
ax.axvline(0,color='0.5',lw=1);ax.set_yticks(range(4),labels);ax.invert_yaxis();ax.set_xlabel('Estimated difference (percentage points of response scale)');ax.legend(loc='upper center',bbox_to_anchor=(.5,1.18),ncol=2,frameon=False);ax.grid(axis='x',alpha=.15);fig.tight_layout();fig.savefig(p/'Contrasts.png',bbox_inches='tight');plt.close(fig)
g=pd.read_csv(R/'outputs/Surface Grid.csv')
fig,axes=plt.subplots(1,2,figsize=(8.0,3.55),layout='constrained')
for ax,(s,o) in zip(axes,samples):
 d=g[g['sample']==s];q=d.pivot(index='exploitation',columns='exploration',values='prediction').reindex(index=np.linspace(0,1,41).round(9),columns=np.linspace(0,1,41).round(9))
 img=ax.pcolormesh(q.columns,q.index,q.values,shading='nearest',cmap='viridis',vmin=.3,vmax=.85);ax.plot([0,1],[0,1],':',color='black',lw=1);ax.set(xlim=(.15,1),ylim=(.15,1),xlabel='Exploration score',ylabel='Exploitation score',title=s);ax.set_aspect('equal');fig.colorbar(img,ax=ax,label='Fitted outcome',shrink=.81)
fig.savefig(p/'Surfaces.png',bbox_inches='tight');plt.close(fig)
v=pd.read_csv(R/'outputs/Predictive Validation.csv')
models=['Level','Additive','Surface','Capability','Level and capability','Additive and capability','Surface and capability']
fig,ax=plt.subplots(figsize=(8.0,3.85))
for i,(s,o) in enumerate(samples):
 d=v[(v['sample']==s)&(v['outcome']==o)].set_index('model').loc[models]
 y=np.arange(len(models))+(i-.5)*.23
 ax.scatter(d.rmse,y,label=s,marker=['o','s'][i],color=['#245573','#a1582e'][i],s=32)
ax.set_yticks(range(len(models)),models);ax.invert_yaxis();ax.set_xlabel('Mean held-out RMSE (lower is better)');ax.legend(loc='upper center',bbox_to_anchor=(.5,1.14),ncol=2,frameon=False);ax.grid(axis='x',alpha=.18);fig.tight_layout();fig.savefig(p/'Prediction.png',bbox_inches='tight');plt.close(fig)
