"""Validation and seed-level inference for the extended protocol."""
from deep import *
from scipy.stats import t,ttest_1samp
def est(v):
    v=np.asarray(v,float);v=v[np.isfinite(v)];n=len(v)
    assert n>=2
    m=v.mean();sd=v.std(ddof=1);se=sd/np.sqrt(n)
    a=t.ppf(.975,n-1)*se;b=t.ppf(.95,n-1)*se
    return dict(n=n,mean=m,sd=sd,ci_low=m-a,ci_high=m+a,ci90_low=m-b,ci90_high=m+b,p_zero=float(ttest_1samp(v,0).pvalue) if sd>0 else (1. if m==0 else 0.))
def group_est(df,keys,metrics):
    rows=[]
    for k,d in df.groupby(keys,dropna=False,sort=True):
        if not isinstance(k,tuple):k=(k,)
        for met in metrics:
            v=d[met].dropna()
            if len(v)>=2:
                e=est(v)
                if met=='adv':e['abs_equivalent_005']=bool(e['ci90_low']>-.005 and e['ci90_high']<.005)
                rows.append(dict(zip(keys,k),metric=met,**e))
    return pd.DataFrame(rows)
def holm(p):
    p=np.asarray(p,float);order=np.argsort(p);adj=np.maximum.accumulate((len(p)-np.arange(len(p)))*p[order]).clip(0,1);out=np.empty(len(p));out[order]=adj;return out
def read(n):return pd.read_csv(O/(n+'.csv'))
def write(n,df):df.to_csv(O/(n+'.csv'),index=False)
def validate():
    fact=read('factor_raw');assert len(fact)==768 and not fact.duplicated(['seed',*FACTORS,'mode']).any() and fact.seed.nunique()==24
    assert fact.max_norm_residual.max()<1e-10
    assert fact.groupby(['seed',*FACTORS]).n_seen.nunique().max()==1
    f=fact.pivot(index=['seed',*FACTORS],columns='mode',values='auc').reset_index();f['delta']=f.D0C-f.normmatched
    write('factor_cell_summary',group_est(f,list(FACTORS),['D0C','normmatched','delta']))
    effects=[]
    for comb in [*( (a,) for a in FACTORS),*combinations(FACTORS,2)]:
        # high minus low for main effect; difference in differences for two-way.
        signs=np.prod(np.column_stack([2*f[k]-1 for k in comb]),axis=1)
        p=(f.delta*signs*2**len(comb)).groupby(f.seed).mean()
        effects.append(dict(factor=' × '.join(comb),degree=len(comb),**est(p)))
    fx=pd.DataFrame(effects);fx['p_holm']=holm(fx.p_zero);write('factor_effects',fx)
    stress=read('stress_raw');assert len(stress)==480 and not stress.duplicated(['seed','stress','sigma']).any() and stress.seed.nunique()==20
    assert stress.groupby(['seed','stress']).n_seen.nunique().max()==1
    for _,g in stress.groupby('seed'):
        assert np.all(np.diff(g.groupby('stress').n_train.first())<=0)
    write('stress_utility_summary',group_est(stress,['stress','sigma'],['auc','brier','ece','ap','prevalence','n_seen']))
    met=stress.pivot(index=['seed','stress'],columns='sigma',values='auc')
    cs=[]
    for j in range(4):
        for sg in SIGMAS[1:]:
            d=met.loc[(slice(None),j),sg]-met.loc[(slice(None),j),0.]
            cs.append(dict(stress=j,sigma=sg,**est(d)))
    write('stress_paired_auc',pd.DataFrame(cs))
    eps=[]
    for s in SIGMAS:
        if s==0:eps.append(dict(sigma=s,epsilon_basic=np.inf,order=np.nan))
        else:
            o,v,b,ti=rdp(.02,s,400);i=b.argmin();eps.append(dict(sigma=s,epsilon_basic=b[i],order=int(o[i])))
    write('stress_accountant',pd.DataFrame(eps))
    a=read('stress_attacks');assert len(a)==480*16 and a.adv.notna().all()
    assert (a.n_member==a.n_nonmember).all()
    ag=a.groupby(['seed','stress','sigma','pool'],as_index=False)[['adv','tpr_1pct','tpr_01pct','n_member']].mean()
    write('stress_attack_summary',group_est(ag,['stress','sigma','pool'],['adv','tpr_1pct','tpr_01pct','n_member']))
    cl=read('stress_clients');assert len(cl)==480*5;write('stress_client_summary',group_est(cl,['stress','sigma','client'],['auc','brier','ece','n_test','positives']))
    attack=read('independent_attacks');assert len(attack)==140*3*5*16 and attack.adv.notna().all()
    assert not attack.duplicated(['seed','cohort','bank','attack','pool','draw']).any()
    assert attack.groupby(['seed','bank','pool','draw']).n_member.nunique().max()==1
    assert attack.groupby(['seed','bank','pool','draw']).n_nonmember.nunique().max()==1
    audit=read('shadow_banks');assert set(audit.bank)=={'A','B','AB'} and audit.loc[audit.bank=='AB','n_shadows'].iloc[0]==128
    ag=attack.groupby(['seed','cohort','bank','attack','pool'],as_index=False)[['adv','tpr_1pct','tpr_01pct','n_member','n_nonmember']].mean()
    write('independent_attack_summary',group_est(ag,['cohort','bank','attack','pool'],['adv','tpr_1pct','tpr_01pct','n_member','n_nonmember']))
    pairs=ag.pivot(index=['seed','cohort','attack','pool'],columns='bank',values='adv').reset_index();pairs['A_minus_B']=pairs.A-pairs.B
    write('shadow_bank_stability',group_est(pairs,['cohort','attack','pool'],['A_minus_B']))
    comp=read('composition_null');assert len(comp)==140
    write('composition_summary',group_est(comp,['cohort'],['observed','perm_mean','residual']))
    ca=read('calibrated_attacks');assert len(ca)==140*5 and ca.cal_fpr.max()<=.01+1e-12
    write('calibrated_summary',group_est(ca,['cohort','attack'],['eval_fpr','eval_tpr','cal_fpr']))
    sub=read('within_stratum');assert len(sub)==140*5*10*2
    subg=sub.groupby(['seed','cohort','client','outcome','attack'],as_index=False)[['adv','n_member','n_nonmember']].mean()
    sf=group_est(subg,['cohort','attack','client','outcome'],['adv','n_member','n_nonmember'])
    sf['p_holm']=np.nan
    for key,d in sf[sf.metric=='adv'].groupby(['cohort','attack']):sf.loc[d.index,'p_holm']=holm(d.p_zero)
    write('within_stratum_summary',sf)
    neg=read('permutation_negative_control');assert len(neg)==140*5
    negg=neg.groupby(['seed','cohort'],as_index=False)[['adv','tpr_1pct','tpr_01pct']].mean()
    write('negative_control_summary',group_est(negg,['cohort'],['adv','tpr_1pct','tpr_01pct']))
    print('Validated: factorial',len(fact),'stress',len(stress),'stress attack metric records',len(a),'stress client records',len(cl),'independent attack records',len(attack),'calibrated',len(ca),'stratum',len(sub),'composition',len(comp),'negative controls',len(neg))
    print('Maximum norm residual:',fact.max_norm_residual.max())
    print('Shadow coverage:\n',audit.to_string(index=False))
if __name__=='__main__':validate()
