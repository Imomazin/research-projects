"""Produce seed-level estimates and paired contrasts, checking full run coverage."""
import pandas as pd,numpy as np
from scipy.stats import t
from pathlib import Path
P=Path('revision/results')
def ci(x):
    x=np.asarray(pd.Series(x).dropna(),float);n=len(x);m=x.mean()
    h=t.ppf(.975,n-1)*x.std(ddof=1)/np.sqrt(n) if n>1 else np.nan
    return dict(n=n,mean=m,ci_low=m-h,ci_high=m+h,sd=x.std(ddof=1))
def summaries(d,keys,values,name):
    rows=[]
    for k,g in d.groupby(keys):
        k=k if isinstance(k,tuple) else (k,)
        for v in values:rows.append(dict(zip(keys,k),metric=v,**ci(g[v])))
    pd.DataFrame(rows).to_csv(P/name,index=False)
def contrast(d,keys,level,left,right,vals,name):
    rows=[]
    for k,g in d.groupby(keys):
        k=k if isinstance(k,tuple) else (k,)
        for v in vals:
            a=g.pivot(index='seed',columns=level,values=v)
            if left not in a or right not in a:continue
            rows.append(dict(zip(keys,k),contrast=left+' minus '+right,metric=v,**ci(a[left]-a[right])))
    pd.DataFrame(rows).to_csv(P/name,index=False)
u=pd.read_csv(P/'utility.csv');a=pd.read_csv(P/'attacks.csv');l=pd.read_csv(P/'lira.csv');c=pd.read_csv(P/'matching_counts.csv');b=pd.read_csv(P/'bridge.csv');pb=pd.read_csv(P/'partition_bridge.csv');r=pd.read_csv(P/'historical_accountant_crosscheck.csv')
assert len(u)==1600 and u.groupby(['design','condition','mode']).seed.nunique().eq(100).all()
assert len(a)==24800 and a.groupby(['condition','mode','attack','pool','draw']).seed.nunique().eq(100).all(),a.shape
assert len(l)==9600 and l.groupby(['mode','attack','pool','draw']).seed.nunique().eq(100).all(),l.shape
assert len(c)==12000 and (c.post_member==c.post_nonmember).all() and (c.post_member<=c.pre_member).all() and (c.post_nonmember<=c.pre_nonmember).all(),c.shape
assert len(b)==200 and len(pb)==600 and len(r)==600
assert (u.loc[u['mode']=='normmatched','max_norm_residual']<1e-10).all()
assert (a.n_member==a.n_nonmember).all()
assert np.allclose(a.adv,2*a.auc-1) and np.allclose(l.adv,2*l.auc-1)
assert np.max(abs(r.archived-r.tight_eps))<1e-10
# historical result reproduction:
old=pd.read_csv('inputs/main_archive.csv');old=old[(old.dataset=='main matrix')&(old.condition=='C2')&(old.treatment=='D2')]
mat=pd.read_csv('inputs/matched_archive.csv');mat=mat[(mat.treatment=='D2')&(mat.selection=='unmatched')]
mc=b[b.cohort=='controlled_archive'].merge(mat,on='seed')
assert len(mc)==100 and np.max(abs(mc.controlled_refhalf_3000-mc.advantage))<1e-10
mo=b[b.cohort=='main_archive'].merge(old,on='seed')
historical={'archive_main_mean':old.adv_loss_observed.mean(),'archive_controlled_mean':mat.advantage.mean(),'overlap':len(set(old.seed)&set(mat.seed)),'main_extension_replay_mean':mo.main_extension_replay.mean(),'main_replay_mae':abs(mo.main_extension_replay-mo.adv_loss_observed).mean(),'main_replay_max_abs':abs(mo.main_extension_replay-mo.adv_loss_observed).max(),'controlled_max_abs':abs(mc.controlled_refhalf_3000-mc.advantage).max()}
pd.Series(historical).to_json(P/'historical_audit.json',indent=2)
summaries(u,['design','condition','mode'],['auc','brier','ece','clip_fraction','n_train','n_seen','q_min','q_max','n_min','mean_clipped_unclipped_norm_ratio','empty_steps'],'utility_summary.csv')
for aa,bb in [('D0C','D0'),('D2','D0C'),('D0C','normmatched'),('normmatched','D0')]:
    contrast(u,['design','condition'],'mode',aa,bb,['auc','brier','ece'],f'paired_{aa}_minus_{bb}.csv')
# Repeated matches are averaged within seed, not counted as independent observations.
ab=pd.concat([a,l],ignore_index=True)
seed=ab.groupby(['seed','condition','mode','attack','pool'],as_index=False)[['auc','adv','tpr_1pct','tpr_01pct','n_member','n_nonmember']].mean()
seed.to_csv(P/'attack_seed_average.csv',index=False)
summaries(seed,['condition','mode','attack','pool'],['adv','tpr_1pct','tpr_01pct','n_member','n_nonmember'],'attack_summary.csv')
contrast(seed[seed.attack=='loss'],['condition','mode','attack'],'pool','segment_outcome','ref_disjoint_unmatched',['adv','tpr_1pct','tpr_01pct'],'paired_matching.csv')
contrast(seed[seed.attack.isin(['online_LiRA_fixed_variance','loss_LiRA_eligible'])],['condition','mode','pool'],'attack','online_LiRA_fixed_variance','loss_LiRA_eligible',['adv','tpr_1pct','tpr_01pct'],'paired_lira_vs_loss.csv')
summaries(b,['cohort'],['main_extension_replay','controlled_refhalf_3000','controlled_all_3000','controlled_all_4000','main_min_n','controlled_min_n'],'bridge_summary.csv')
summaries(pb,['boundary','pool'],['advantage','min_client','n_train','default_rate'],'partition_bridge_summary.csv')
contrast(pb,['pool'],'boundary','left','right',['advantage','min_client','n_train'],'paired_boundary.csv')
summaries(c.groupby(['seed','condition','matching','draw'],as_index=False)[['pre_member','pre_nonmember','post_member','post_nonmember']].sum().groupby(['seed','condition','matching'],as_index=False).mean(numeric_only=True),['condition','matching'],['pre_member','pre_nonmember','post_member','post_nonmember'],'matching_counts_summary.csv')
print('All validation gates passed; utility',len(u),'attacks',len(a),'LiRA',len(l),'matching stratum counts',len(c),'bridge',len(b),'partition bridge',len(pb),'accountant',len(r))
print(historical)
