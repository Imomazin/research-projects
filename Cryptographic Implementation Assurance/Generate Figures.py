from pathlib import Path
import csv, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':8.5,'axes.titlesize':9,'axes.labelsize':8.5,'xtick.labelsize':7.5,'ytick.labelsize':8,'legend.fontsize':7.5,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
def read(n):return list(csv.DictReader((ROOT/'Results'/n).open()))
y=read('Publication Year Summary.csv')
groups=['ElGamal direct','OpenPGP context','Diffie-Hellman context','Additional ECC comparator']
labels=['ElGamal direct','OpenPGP','Diffie–Hellman','ECC comparator']
colors=['#333333','#777777','#c2c2c2','#ffffff'];hatches=['','//','..','xx']
fig,ax=plt.subplots(figsize=(7.05,2.65))
year=[int(x['year']) for x in y]; baseline=np.zeros(len(y))
for group,label,color,ha in zip(groups,labels,colors,hatches):
 val=np.array([int(x[group]) for x in y]);ax.bar(year,val,bottom=baseline,width=.8,color=color,edgecolor='#333333',linewidth=.35,hatch=ha,label=label);baseline+=val
ax.set(xlabel='NVD publication year',ylabel='Unique CVE records',xticks=year)
ax.tick_params(axis='x',rotation=45)
ax.legend(ncol=4,loc='upper center',bbox_to_anchor=(.5,1.17),frameon=False)
ax.set_ylim(0,max(baseline)*1.18);ax.set_yticks(range(0,int(max(baseline))+3,5))
ax.grid(axis='y',alpha=.2,linewidth=.5);fig.subplots_adjust(left=.09,right=.985,bottom=.22,top=.82)
fig.savefig(ROOT/'Results'/'Publication Timeline.pdf',bbox_inches='tight');plt.close(fig)
c=read('Contract Summary.csv'); labels=['Local only','Policy only','Local + policy','All contracts']
fig,ax=plt.subplots(figsize=(3.45,2.55))
deny=np.array([int(x['admitted_known_denial']) for x in c]);review=np.array([int(x['admitted_review']) for x in c])
ticks=np.arange(4)
ax.bar(ticks,deny,.68,label='Admitted denial',color='#454545',edgecolor='#202020',linewidth=.4)
ax.bar(ticks,review,.68,bottom=deny,label='Admitted review',color='#bcbcbc',edgecolor='#202020',hatch='//',linewidth=.4)
for i,(a,b) in enumerate(zip(deny,review)):ax.text(i,a+b+.35,str(a+b),ha='center',fontsize=8)
ax.set_xticks(ticks,labels,rotation=19,ha='right');ax.set_ylabel('Non-allow fixtures admitted');ax.set_ylim(0,26);ax.set_yticks(np.arange(0,26,5))
ax.legend(frameon=False,loc='upper right');ax.grid(axis='y',alpha=.2,linewidth=.5)
fig.subplots_adjust(left=.19,bottom=.23,right=.97,top=.95)
fig.savefig(ROOT/'Results'/'Contract Baselines.pdf',bbox_inches='tight');plt.close(fig)
