from pathlib import Path
import pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent;OUT=R/'outputs';F=R/'figures';F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#20272e','xtick.color':'#20272e','ytick.color':'#20272e','axes.titleweight':'bold','figure.facecolor':'white','axes.axisbelow':True})
navy='#264b67'; teal='#007e80'; grey='#8795a0'
def save(fig,name):
 fig.savefig(F/name,dpi=240,bbox_inches='tight',pad_inches=.18);plt.close(fig)
a=pd.read_csv(OUT/'Original Index Bands.csv');x=np.arange(len(a));labels=['Zero','>0–0.1','>0.1–0.3','>0.3–0.6','>0.6']
fig,ax=plt.subplots(1,2,figsize=(8.4,3.3),layout='constrained')
for q,v,t,c in [(ax[0],a.customers/a.customers.sum()*100,'Customer distribution (%)',navy),(ax[1],a.return_share*100,'Later purchase rate (%)',teal)]:
 q.bar(x,v,color=c,width=.64);q.set_xticks(x,labels,rotation=25,ha='right');q.set_ylabel(t);q.set_ylim(0,max(v)*1.21);q.grid(axis='y',alpha=.18)
 for i,y in enumerate(v):q.text(i,y+max(v)*.024,f'{y:.1f}',ha='center',fontsize=9)
fig.supxlabel('Continuity index band',fontsize=10);save(fig,'Continuity Profile.png')
c=pd.read_csv(OUT/'Model Contrasts.csv');fig,axes=plt.subplots(1,2,figsize=(8.4,3.7),sharey=True,layout='constrained')
for ax,d in zip(axes,['Synerise','UCI']):
 picks=[]
 for setup,alg,pop in [('Primary','HGB','All'),('Primary','HGB','Repeat'),('Primary','HGB','At least three'),('Primary','Logistic','All'),('Six-week baseline','HGB','All')]:
  picks.append(c[(c.dataset==d)&(c.setup==setup)&(c.algorithm==alg)&(c.population==pop)&(c.from_model=='Activity')&(c.to_model=='Cadence')].iloc[0])
 b=pd.DataFrame(picks);y=np.arange(len(b))[::-1];v=b.brier_reduction*1000
 ax.errorbar(v,y,xerr=np.vstack([(b.brier_reduction-b.low)*1000,(b.high-b.brier_reduction)*1000]),fmt='o',color=navy,ecolor=navy,capsize=3);ax.axvline(0,color=grey,linestyle='--',linewidth=1)
 ax.set_title(d);ax.set_yticks(y,['All, HGB','Repeat, HGB','3+ days, HGB','All, logistic','Six-week, HGB']);ax.grid(axis='x',alpha=.2);ax.set_xlabel('Brier reduction × 1,000')
save(fig,'Predictive Contrasts.png')
s=pd.read_csv(OUT/'Capacity Summary.csv');s=s[(s.setup=='Primary')&(s.from_model=='Activity')]
fig,ax=plt.subplots(1,2,figsize=(8.4,3.4),layout='constrained')
for d,col in [('Synerise',navy),('UCI',teal)]:
 b=s[s.dataset==d];x=b.coverage*100
 ax[0].plot(x,b.base_precision*100,'o-',color=col,label=f'{d}, activity');ax[0].plot(x,b.cadence_precision*100,'s--',color=col,label=f'{d}, cadence')
 ax[1].plot(x,b.changed_share*100,'o-',color=col,label=d)
for q in ax:q.set_xticks([5,10,20]);q.set_xlabel('Screening capacity (%)');q.grid(alpha=.2);q.legend(frameon=False,fontsize=8);q.set_ylim(bottom=0)
ax[0].set_ylabel('Observed return precision (%)');ax[1].set_ylabel('Selected seats changed (%)')
save(fig,'Screening Decisions.png')
