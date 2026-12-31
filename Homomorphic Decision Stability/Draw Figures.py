from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent; O=R/'outputs';F=R/'figures';F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':9,'legend.fontsize':8,'figure.dpi':170,'savefig.bbox':'tight'})
colors=['#214e77','#af5b36'];cfg=['Compact-low','Compact','Wide']
def save(fig,name):fig.savefig(F/(name+'.pdf'),bbox_inches='tight');fig.savefig(F/(name+'.png'),dpi=220,bbox_inches='tight');plt.close(fig)
d=pd.read_csv(O/'Error Summary.csv');d=d[(d.phase=='Test')&(~d.quantized)]
fig,axs=plt.subplots(1,2,figsize=(7.0,2.65),sharey=True)
for ax,(dataset,g) in zip(axs,d.groupby('dataset',sort=False)):
 for i,metric in enumerate(['p95','maximum']):
  a=g.groupby('configuration')[metric].agg(['min','max']).reindex(cfg);x=np.arange(3)+(i-.5)*.16
  ax.scatter(x,a['max'],s=32,c=colors[i],marker=['o','s'][i],label=['95th percentile','Maximum'][i],zorder=3)
  ax.vlines(x,a['min'],a['max'],colors=colors[i],lw=2)
 ax.set_title(dataset);ax.set_yscale('log');ax.set_xticks(range(3),['20-bit\nCompact-low','30-bit\nCompact','40-bit\nWide']);ax.grid(axis='y',alpha=.2)
axs[0].set_ylabel('Absolute logit error');axs[1].legend(loc='upper right',frameon=False);fig.tight_layout();save(fig,'Precision Error')
d=pd.read_csv(O/'Decision Agreement.csv');d=d[(~d.quantized)&(((d.dataset=='Adult')&(d.threshold==.5))|((d.dataset=='Bank')&(d.threshold==.1)))]
fig,axs=plt.subplots(1,2,figsize=(7,2.6))
for ax,(dataset,g) in zip(axs,d.groupby('dataset',sort=False)):
 for j,(c,col) in enumerate(zip(['flips','deferred'],colors)):
  a=(g[c]/g.n*100).groupby(g.configuration).mean().reindex(cfg)
  ax.bar(np.arange(3)+(j-.5)*.31,a,width=.3,color=col,label=['Decision changes','Deferred'][j])
  for k,v in enumerate(a):
   if v>0:ax.text(k+(j-.5)*.31,v+max(a)*.025,f'{v:.2f}%',ha='center',fontsize=7)
 ax.set_xticks(range(3),['Compact-low','Compact','Wide'],rotation=10);ax.set_title(f'{dataset} (threshold {g.threshold.iloc[0]:.2f})');ax.set_ylabel('% of test records');ax.set_ylim(0, max(0.8,ax.get_ylim()[1]*1.16));ax.grid(axis='y',alpha=.15)
axs[0].legend(frameon=False,loc='upper right');fig.tight_layout();save(fig,'Decision Changes')
d=pd.read_csv(O/'Packing.csv');d['ms_per_row']=d.total_ms/d.rows;d['kib_per_row']=(d.input_bytes+d.output_bytes)/d.rows/1024
fig,axs=plt.subplots(1,2,figsize=(7,2.65))
for ax,m,label in zip(axs,['ms_per_row','kib_per_row'],['Milliseconds per record','Payload KiB per record']):
 for (dataset,g),color in zip(d.groupby('dataset',sort=False),colors):
  a=g[g.layout=='Column'].groupby('rows')[m].median();ax.plot(a.index,a.values,'o-',color=color,label=f'{dataset}, column')
  b=g[g.layout=='Row'][m].median();ax.scatter(1,b,color=color,marker='D',s=40,label=f'{dataset}, row')
 ax.set(xscale='log',yscale='log',xlabel='Records per batch',ylabel=label);ax.set_xticks([1,16,128,512,2048],['1','16','128','512','2048']);ax.grid(which='major',alpha=.18)
axs[0].legend(frameon=False,fontsize=7);fig.tight_layout();save(fig,'Packing Tradeoff')
