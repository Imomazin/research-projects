"""Reproducible research on assisted performance and withdrawal.
Run python Analyse.py EDUCATION_CSV ADVICE_CSV from the replication directory.
Do not redistribute source microdata. All published outputs are aggregates.
"""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, rankdata
from itertools import product

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs'
OUT.mkdir(exist_ok=True)
RNG=np.random.default_rng(20261231)
B=4000
ARMS=['control','vanilla','augmented']

def save(df,name):
    df.to_csv(OUT/name,index=False,float_format='%.8f')

def ci(x):
    return np.quantile(x,[.025,.975],axis=0)

def ratio(n,d):
    return np.divide(n,d,out=np.full(np.broadcast(n,d).shape,np.nan),where=d!=0)

def draws(group,fields):
    mat=group[fields].to_numpy(float)
    ix=RNG.integers(0,len(mat),(B,len(mat)))
    return mat[ix].sum(axis=1)

def hash_blob(p):
    a=Path(p).read_bytes()
    return hashlib.sha1(f'blob {len(a)}\0'.encode()+a).hexdigest()

def loo_predictions(d,group):
    d=d.copy()
    # Complete-case analysis; fixed design categories are year and session, not outcomes.
    # OLS trained without held group. Intercept + GPA + year/session dummy terms.
    Z=pd.get_dummies(d[['Year','Session']].astype(str),drop_first=True,dtype=float).to_numpy()
    x=np.column_stack([np.ones(len(d)),d.gpa_prev.to_numpy(),Z])
    X=np.column_stack([x,d.Part2Tot.to_numpy()])
    y=d.Part3Tot.to_numpy()
    base=np.empty(len(y));full=np.empty(len(y))
    G=d[group].to_numpy()
    for g in np.unique(G):
        tr=G!=g; te=~tr
        base[te]=x[te]@np.linalg.lstsq(x[tr],y[tr],rcond=None)[0]
        full[te]=X[te]@np.linalg.lstsq(X[tr],y[tr],rcond=None)[0]
    sst=np.sum((y-y.mean())**2)
    return {'n':len(y),'groups':len(np.unique(G)),'r2_base':1-np.sum((y-base)**2)/sst,
            'r2_full':1-np.sum((y-full)**2)/sst,
            'r2_gain':(np.sum((y-base)**2)-np.sum((y-full)**2))/sst,
            'rmse_base':np.sqrt(np.mean((y-base)**2)),'rmse_full':np.sqrt(np.mean((y-full)**2))}

def education(path):
    assert hash_blob(path)=='b6b9babbfafc2fe5f140498cb1ed96ea00890919', 'Unexpected educational blob'
    d=pd.read_csv(path)
    d=d.dropna(subset=['Part2Tot','Part3Tot'])
    assert len(d)==3255 and d['Class'].nunique()==50
    assert d.groupby('Class')['Treatment arm'].nunique().max()==1
    assert d.groupby('Student ID')['Class'].nunique().max()==1
    rows=[]; thresholds=[]; pred=[]; interior=[]; risk=[]; frontier=[]; arm_draws={}
    for arm in ARMS:
        x=d[d['Treatment arm']==arm].copy()
        x['n']=1; x['p']=x.Part2Tot; x['e']=x.Part3Tot
        grp=x.groupby('Class')[['n','p','e']].sum()
        boot=draws(grp,['n','p','e'])
        means=boot[:,1:]/boot[:,:1]
        arm_draws[arm]=means
        p,e=x.p.to_numpy(),x.e.to_numpy()
        # Grouped bootstrap for Pearson correlation using sufficient statistics.
        x['pp']=p*p;x['ee']=e*e;x['pe']=p*e
        b=draws(x.groupby('Class')[['n','p','e','pp','ee','pe']].sum(),['n','p','e','pp','ee','pe'])
        n,sp,se,spp,see,spe=b.T
        cor=ratio(spe-sp*se/n,np.sqrt((spp-sp*sp/n)*(see-se*se/n)))
        rows.append(dict(arm=arm,n=len(x),students=x['Student ID'].nunique(),classes=x.Class.nunique(),
                         teachers=x.teacher.nunique(),practice_mean=p.mean(),exam_mean=e.mean(),
                         correlation=pearsonr(p,e).statistic,corr_low=ci(cor)[0],corr_high=ci(cor)[1],
                         practice_zero=(p==0).mean(),practice_one=(p==1).mean()))
        for t in [.4,.5,.6,.7]:
            x['accept']=(x.p>=t).astype(int);x['fail']=((x.p>=t)&(x.e<t)).astype(int)
            x['exam_pass']=(x.e>=t).astype(int)
            x['false_reject']=((x.p<t)&(x.e>=t)).astype(int)
            g=x.groupby('Class')[['n','accept','fail','exam_pass','false_reject']].sum()
            b=draws(g,['n','accept','fail','exam_pass','false_reject'])
            point=x[['n','accept','fail','exam_pass','false_reject']].sum()
            mismatch=ratio(b[:,2],b[:,1]); low,high=np.nanquantile(mismatch,[.025,.975])
            thresholds.append(dict(arm=arm,threshold=t,n=point.n,practice_pass=point.accept,
                                   exam_pass=point.exam_pass,mismatch=point.fail,false_reject=point.false_reject,
                                   coverage=point.accept/point.n,conditional_mismatch=point.fail/point.accept,
                                   mismatch_low=low,mismatch_high=high,joint_mismatch=point.fail/point.n))
        # Fix the unaided requirement at 0.50 and vary only the practice gate.
        for t in np.arange(.1,1.01,.1).round(2):
            ok=x.p>=t; fail=x.e<.5
            frontier.append(dict(arm=arm,gate=t,exam_requirement=.5,n=len(x),
                                 admitted=int(ok.sum()),mismatch=int((ok&fail).sum()),
                                 missed_pass=int((~ok&~fail).sum()),
                                 coverage=ok.mean(),conditional_mismatch=(ok&fail).sum()/ok.sum(),
                                 false_admission_per_record=(ok&fail).mean()))
        z=x[(x.p>0)&(x.p<1)]
        interior.append(dict(arm=arm,n=len(z),correlation=pearsonr(z.p,z.e).statistic))
        for group in ['Class','teacher']:
            z=x.dropna(subset=['gpa_prev',group])
            pred.append(dict(arm=arm,held_out=group,**loo_predictions(z,group)))
    for arm in ARMS[1:]:
        diff=arm_draws[arm]-arm_draws['control']
        vals=ci(diff)
        a=d[d['Treatment arm']==arm];c=d[d['Treatment arm']=='control']
        for j,col in enumerate(['Part2Tot','Part3Tot']):
            risk.append(dict(arm=arm,outcome=col,mean_difference=a[col].mean()-c[col].mean(),
                             low=vals[0,j],high=vals[1,j]))
    save(pd.DataFrame(rows),'Education Summary.csv');save(pd.DataFrame(thresholds),'Threshold Audit.csv')
    save(pd.DataFrame(pred),'Grouped Prediction.csv');save(pd.DataFrame(interior),'Interior Scores.csv')
    save(pd.DataFrame(risk),'Education Mean Contrasts.csv');save(pd.DataFrame(frontier),'Fixed Requirement Frontier.csv')
    return {'rows':len(d),'students':d['Student ID'].nunique(),'classes':d.Class.nunique(),
            'gpa_complete':int(d.gpa_prev.notna().sum())}

def advice(path):
    # Full source hash is checked when the complete upstream file is supplied.
    if len(pd.read_csv(path,nrows=0).columns)>8:
        assert hash_blob(path)=='320e0f9be42bab5e2688d2dec89ae65bc4db06bb', 'Unexpected advice blob'
    d=pd.read_csv(path,usecols=['task_name','task_instance_id','advice_source','advice','participant_id','response_1','response_2','perceived_accuracy'])
    assert len(d)==35670 and d.participant_id.nunique()==1125
    assert d.groupby('participant_id').advice_source.nunique().max()==1
    assert d[['advice','response_1','response_2']].notna().all().all()
    d['n']=1
    d['initial_ok']=(d.response_1>0).astype(int);d['final_ok']=(d.response_2>0).astype(int)
    d['agree']=((d.response_2*d.advice)>0).astype(int)
    d['eligible_b']=( (d.response_1<0)&(d.advice>0) ).astype(int)
    d['eligible_h']=( (d.response_1>0)&(d.advice<0) ).astype(int)
    d['benefit']=( (d.eligible_b==1)&(d.response_2>0) ).astype(int)
    d['harm']=( (d.eligible_h==1)&(d.response_2<0) ).astype(int)
    f=['n','initial_ok','final_ok','agree','eligible_b','benefit','eligible_h','harm']
    def metrics(a):
        n,ini,fin,ag,eb,be,eh,ha=np.moveaxis(a,-1,0)
        return np.stack([ini/n,fin/n,ag/n,be/n,ha/n,ratio(be,eb),ratio(ha,eh),ratio(be,eb)-ratio(ha,eh)],axis=-1)
    labels=['initial_accuracy','final_accuracy','advice_agreement','benefit_per_record','harm_per_record','beneficial_acceptance','harmful_acceptance','discrimination']
    rows=[];diffs=[];strata=[]
    crowd=d[d.task_name!='dermatology'].copy()
    boot={};point={}
    for arm in ['human','ai']:
        z=crowd[crowd.advice_source==arm]
        g=z.groupby('participant_id')[f].sum();counts=g.sum().to_numpy()
        point[arm]=metrics(counts);boot[arm]=metrics(draws(g,f))
        q=ci(boot[arm]); vals=point[arm]
        for j,name in enumerate(labels):
            rows.append(dict(group=arm,metric=name,n_records=len(z),n_participants=len(g),estimate=vals[j],low=q[0,j],high=q[1,j]))
        for task,x in z.groupby('task_name'):
            r=x[f].sum().to_numpy();v=metrics(r)
            strata.append(dict(group=arm,task=task,n=len(x),eligible_b=r[4],benefits=r[5],eligible_h=r[6],harms=r[7],beneficial_acceptance=v[5],harmful_acceptance=v[6]))
        rows.append(dict(group=arm,metric='eligible_b_count',n_records=len(z),n_participants=len(g),estimate=counts[4],low=np.nan,high=np.nan))
        rows.append(dict(group=arm,metric='eligible_h_count',n_records=len(z),n_participants=len(g),estimate=counts[6],low=np.nan,high=np.nan))
    diff=boot['ai']-boot['human'];q=ci(diff)
    for j,name in enumerate(labels):diffs.append(dict(metric=name,ai_minus_human=point['ai'][j]-point['human'][j],low=q[0,j],high=q[1,j]))
    # Standardisation of unconditional estimates across task / advertised accuracy strata.
    # Participant randomisation, record-weighted within-stratum and standardised to pooled record weights.
    # Resample participants within each fixed stratum/arm; participants occur in one stratum.
    gvars=['task_name','perceived_accuracy']
    assert crowd.groupby('participant_id')[gvars].nunique().max().max()==1
    pooled=crowd.groupby(gvars).size()/len(crowd)
    p={a:np.zeros(5) for a in ['ai','human']};b={a:np.zeros((B,5)) for a in p}
    for key,w in pooled.items():
        for a in p:
            z=crowd[(crowd.task_name==key[0])&(crowd.perceived_accuracy==key[1])&(crowd.advice_source==a)]
            g=z.groupby('participant_id')[f].sum()
            p[a]+=w*metrics(g.sum().to_numpy())[:5]
            b[a]+=w*metrics(draws(g,f))[:,:5]
    for j,name in enumerate(labels[:5]):
        intervals=ci(b['ai'][:,j]-b['human'][:,j])
        diffs.append(dict(metric='standardised_'+name,ai_minus_human=p['ai'][j]-p['human'][j],low=intervals[0],high=intervals[1]))
    expert=d[d.task_name=='dermatology'];r=expert[f].sum().to_numpy()
    save(pd.DataFrame(rows),'Advice Summary.csv');save(pd.DataFrame(diffs),'Advice Contrasts.csv');save(pd.DataFrame(strata),'Advice Tasks.csv')
    save(pd.DataFrame([dict(n=len(expert),participants=expert.participant_id.nunique(),eligible_b=r[4],benefits=r[5],eligible_h=r[6],harms=r[7])]),'Expert Descriptives.csv')
    return {'rows':len(d),'participants':d.participant_id.nunique(),'crowd_rows':len(crowd),'crowd_participants':crowd.participant_id.nunique(),'neutral_initial':int((d.response_1==0).sum()),'neutral_final':int((d.response_2==0).sum())}

def provider():
    d=pd.read_csv(ROOT/'data'/'Provider Notices.csv')
    assert not d.duplicated(['provider','model_id']).any()
    d['days']=(pd.to_datetime(d.retirement_date)-pd.to_datetime(d.notice_date)).dt.days
    assert (d.days>=0).all()
    summary=[];scenarios=[]
    for subset,x in [('All',d),*list(d.groupby('provider')),('Past only',d[d.status_as_of_cutoff=='past'])]:
        date=x.groupby(['provider','notice_date']).days
        med=date.median();mn=date.min()
        for unit,v in [('identifier',x.days),('provider-date median',med),('provider-date minimum',mn)]:
            summary.append(dict(subset=subset,unit=unit,n=len(v),median=v.median(),q1=v.quantile(.25),q3=v.quantile(.75),minimum=v.min(),under90=(v<90).mean()))
        for lead in [30,60,90,120,180]:
            scenarios.append(dict(subset=subset,lead_days=lead,identifier_shortfall=(x.days<lead).mean(),provider_date_any_shortfall=(mn<lead).mean()))
    save(pd.DataFrame(summary),'Notice Summary.csv');save(pd.DataFrame(scenarios),'Notice Scenarios.csv')
    return {'identifiers':len(d),'provider_dates':d.groupby(['provider','notice_date']).ngroups}
def strategic():
    d=pd.read_csv(ROOT/'data'/'Strategic Configurations.csv')
    factors=['model_diversity','role_diversity','prompt_diversity'];outs=['pearson','spearman','top','bottom']
    z=d[d.max_evaluations==300]
    assert len(z)==16 and len(d)==30
    res=[];marg=[];scenario=[]
    for study,x in z.groupby('study'):
        assert len(x)==8
        baseline=x[(x[factors]==1).all(axis=1)].iloc[0]
        for f in factors:
            partial=x[(x[[i for i in factors if i!=f]]==1).all(axis=1)&(x[f]==0)].iloc[0]
            for o in outs:
                res.append(dict(study=study,removed=f,metric=o,full=baseline[o],restricted=partial[o],full_minus_restricted=baseline[o]-partial[o]))
                marg.append(dict(study=study,factor=f,metric=o,average_marginal_difference=x[x[f]==1][o].mean()-x[x[f]==0][o].mean()))
        for metric in outs:
            full=d[(d.study==study)&(d[factors]==1).all(axis=1)].sort_values('max_evaluations')
            scenario.append(dict(study=study,metric=metric,mixed_300=full.iloc[0][metric],comprehensive=full.iloc[-1][metric],difference=full.iloc[-1][metric]-full.iloc[0][metric]))
    save(pd.DataFrame(res),'Strategic Restriction Contrasts.csv');save(pd.DataFrame(marg),'Strategic Marginal Contrasts.csv');save(pd.DataFrame(scenario),'Strategic Scale Contrasts.csv')
    return {'configurations':len(d),'fixed_budget_configurations':len(z)}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('education');p.add_argument('advice');a=p.parse_args()
    report={'education':education(a.education),'advice':advice(a.advice),'provider':provider(),'strategic':strategic(),
            'bootstrap_draws':B,'seed':20261231,'libraries':{'numpy':np.__version__,'pandas':pd.__version__}}
    (OUT/'Run Summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
