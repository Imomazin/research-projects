from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
P=Path(__file__).resolve().parent
O=P/'outputs';F=P/'figures'
F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelsize':10,'axes.titlesize':11,
 'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18,'figure.facecolor':'white',
 'savefig.dpi':250})
colors=['#344c72','#bf673c','#227a78'];arms=['control','vanilla','augmented'];names=['Control','Standard GPT','Safeguarded GPT']
def save(fig,n):
    fig.savefig(F/n,bbox_inches='tight',facecolor='white',pad_inches=.1)
    plt.close(fig)
q=pd.read_csv(O/'Grouped Prediction.csv');z=pd.read_csv(O/'Fixed Requirement Frontier.csv')
fig,ax=plt.subplots(1,2,figsize=(8.4,3.45),gridspec_kw={'wspace':.35})
x=np.arange(3)
for j,g in enumerate(['Class','teacher']):
    vals=q[q.held_out==g].set_index('arm').loc[arms,'r2_gain']
    ax[0].bar(x+(.17 if j else -.17),vals,.32,color=('#344c72','#b2bfd0')[j],label=g+' held out',zorder=3)
ax[0].set_xticks(x,['Control','Standard\nGPT','Safeguarded\nGPT']);ax[0].set_ylim(0,.205);ax[0].set_ylabel('Incremental held-out $R^2$');ax[0].set_title('(a) Predictive information',loc='left',fontweight='medium');ax[0].legend(frameon=False,fontsize=8,loc='upper right')
for a,n,c in zip(arms,names,colors):
    d=z[z.arm==a];ax[1].plot(d.coverage*100,d.conditional_mismatch*100,'o-',color=c,label=n,lw=1.8,ms=3.5)
    p=d[d.gate==.5].iloc[0];ax[1].scatter(p.coverage*100,p.conditional_mismatch*100,s=40,facecolor='white',edgecolor=c,zorder=5,linewidth=1.5)
ax[1].set(xlabel='Practice gate coverage (%)',ylabel='Conditional mismatch (%)',xlim=(0,100),ylim=(0,80))
ax[1].set_title('(b) Fixed independent requirement',loc='left',fontweight='medium');ax[1].legend(frameon=False,fontsize=8,loc='lower right')
save(fig,'Capability Evidence.png')
r=pd.read_csv(O/'Advice Contrasts.csv').set_index('metric');n=pd.read_csv(O/'Notice Scenarios.csv');n=n[n.subset=='All']
idx=['standardised_initial_accuracy','standardised_final_accuracy','standardised_advice_agreement','standardised_benefit_per_record','standardised_harm_per_record']
labels=['Initial accuracy','Final accuracy','Advice agreement','Beneficial transition','Harmful transition']
fig,ax=plt.subplots(1,2,figsize=(8.4,3.4),gridspec_kw={'wspace':.39})
t=r.loc[idx];y=np.arange(len(t))[::-1];v=t.ai_minus_human*100
ax[0].errorbar(v,y,xerr=np.vstack([(t.ai_minus_human-t.low)*100,(t.high-t.ai_minus_human)*100]),fmt='o',color=colors[0],capsize=3,lw=1.5)
ax[0].axvline(0,color='#555555',lw=.8);ax[0].set_yticks(y,labels,fontsize=8);ax[0].set_xlabel('AI minus human label (pp)');ax[0].set_xlim(-2.5,5.5);ax[0].set_title('(a) Unconditional contrasts',loc='left',fontweight='medium')
ax[1].plot(n.lead_days,n.identifier_shortfall*100,'o-',label='Model identifiers',color=colors[0],lw=1.8)
ax[1].plot(n.lead_days,n.provider_date_any_shortfall*100,'s-',label='Provider-date groups',color=colors[1],lw=1.8)
ax[1].set(xlabel='Required restoration time (days)',ylabel='Documented shortfall share (%)',ylim=(0,80),xticks=[30,60,90,120,180])
ax[1].set_title('(b) Continuity scenarios',loc='left',fontweight='medium');ax[1].legend(frameon=False,fontsize=8,loc='upper left')
save(fig,'Reliance and Notice.png')
r=pd.read_csv(O/'Strategic Restriction Contrasts.csv')
fig,ax=plt.subplots(1,2,figsize=(8.4,2.8),gridspec_kw={'wspace':.18})
namesx=['Pearson','Spearman','Top choice','Bottom choice'];namesy=['Model','Role','Prompt']
for i,a in enumerate(ax,1):
    w=r[r.study==i].pivot(index='removed',columns='metric',values='full_minus_restricted').loc[['model_diversity','role_diversity','prompt_diversity'],['pearson','spearman','top','bottom']].to_numpy()
    im=a.imshow(w,cmap='RdBu',vmin=-.025,vmax=.025,aspect='auto')
    for j in range(3):
        for k in range(4):
            a.text(k,j,format(w[j,k],'+.3f'),ha='center',va='center',fontsize=8,color='white' if abs(w[j,k])>.016 else '#17212a')
    a.set_xticks(range(4),namesx,rotation=30,ha='right',fontsize=8);a.set_yticks(range(3),namesy if i==1 else [])
    a.set_title('(a) AI-generated plans' if i==1 else '(b) Competition plans',loc='left',fontweight='medium');a.grid(False)
    for s in a.spines.values():s.set_visible(False)
fig.colorbar(im,ax=ax,shrink=.62,pad=.02,label='Full minus restricted')
save(fig,'Strategic Restriction.png')
