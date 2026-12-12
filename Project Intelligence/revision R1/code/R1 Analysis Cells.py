# R1 revision analyses: every code cell of the analysis notebook, in the order run.
# This is an execution record, not a single script. Cells were re-run after kernel restarts and some
# early cells were superseded by later ones; the result files in results/ come from the last run of each cell.
# Run from the repository root (research-projects/) with a 'cache' folder and 'results/revision' created there.

# %% Cell 1
import os, pandas as pd, numpy as np, json, glob
R="Project Intelligence"
print(os.getcwd(), os.path.exists(R))
import sklearn, scipy; print(sklearn.__version__, scipy.__version__)
print(open(R+"/code/analysis/Run Prediction Models.py").read()[:9000])

# %% Cell 2
print(json.dumps(json.load(open(R+"/results/response timing/Response Timing Summary.json")),indent=0)[:3000])
src=open(R+"/code/analysis/Run Response Timing.py").read()
print(len(src)); print(src[:7000])

# %% Cell 3
import gzip
fs=sorted(glob.glob(R+"/datasets/raw/World Bank Document Text/Full/*.jsonl.gz"))
print(len(fs)); print(open(R+"/datasets/raw/World Bank Document Text/Full/manifest shard A.json").read())
with gzip.open(fs[0],'rt') as f:
    for i,l in enumerate(f):
        d=json.loads(l)
        if i<2: print({k:(str(v)[:600]) for k,v in d.items()})
        if i>3: break
n=0
with gzip.open(fs[0],'rt') as f:
    for l in f: n+=1
print("lines shard A",n)
for sub in ["Pilot","Validation"]:
    print(sub, os.listdir(R+"/datasets/raw/World Bank Document Text/"+sub)[:10])

# %% Cell 4
rows=[]
with gzip.open(fs[1],'rt') as f:
    for i,l in enumerate(f):
        d=json.loads(l); rows.append((d['docty'],int(d.get('text_chars') or 0),len(d.get('excerpt') or '')))
        if i>800: break
df=pd.DataFrame(rows,columns=['docty','chars','exlen'])
print(df.groupby('docty')[['chars','exlen']].describe().T)
with gzip.open(fs[1],'rt') as f:
    for l in f:
        d=json.loads(l)
        if d['docty'].startswith('Implementation') and int(d['text_chars'])>20000:
            print(d['excerpt'][:200]); ex=d['excerpt']; break
import re
print(len(ex)); 
for kw in ["Key Issues","Implementation Status","Overall Comments","Risk","Key Decisions"]:
    print(kw, [m.start() for m in re.finditer(kw,ex)][:5])

# %% Cell 5
print(re.sub(r'[ \t]{2,}',' ',ex)[:6000])

# %% Cell 6
s=open(R+"/code/analysis/Run Strict Analyses.py").read(); print(len(s)); print(s[:8000])

# %% Cell 7
import importlib.util, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
spec = importlib.util.spec_from_file_location("rpm", R+"/code/analysis/Run Prediction Models.py"); pm = importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
spec2 = importlib.util.spec_from_file_location("rsa", R+"/code/analysis/Run Strict Analyses.py"); 
OUT=Path("results/revision"); OUT.mkdir(parents=True,exist_ok=True)
SEED=20261129
# reproduce protocol D1 / D2
def proto_preds(dp):
    F=pd.read_csv(R+f"/datasets/processed/Features {dp}.csv"); F=F[F.y1.notna()].reset_index(drop=True)
    tr,te=F[F.split=="train"],F[F.split=="test"].reset_index(drop=True)
    preds={};Cs={}
    for k,(num,cat) in pm.SETS.items():
        m,c=pm.fit_logit(tr,tr.y1.astype(int).values,num,cat); preds[k]=m.predict_proba(te)[:,1]; Cs[k]=c
    m,prm=pm.fit_hgb(tr,tr.y1.astype(int).values,pm.I_NUM,pm.CAT); preds["I-GB"]=m.predict_proba(te)[:,1]
    preds["Rule"]=pm.triage_rank(te)/len(te)
    return F,tr,te,preds,Cs
store={}
for dp in ["D1","D2"]:
    F,tr,te,preds,Cs=proto_preds(dp); store[dp]=(F,tr,te,preds,Cs)
    old=pd.read_csv(R+f"/results/primary {dp}/Test Predictions.csv")
    y=te.y1.astype(int).values
    print(dp,len(te),y.sum(),Cs,{k:round(roc_auc_score(y,p),3) for k,p in preds.items()})
    print(" stored:",{k:round(roc_auc_score(old.y,old[k]),3) for k in old.columns[2:]}, "same ids", (old.project_id.values==te.project_id.values).all(), "maxdiff I", np.abs(old.I.values-preds["I"]).max())

# %% Cell 8
import os, json, glob, gzip, re, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, importlib.util
from pathlib import Path
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
import sklearn; print(sklearn.__version__); print([l for l in open("Project Intelligence/code/Requirements Lock.txt").read().split("\n") if any(x in l.lower() for x in ["scikit","statsm","lifel","numpy","pandas"])])
R="Project Intelligence"
spec = importlib.util.spec_from_file_location("rpm", R+"/code/analysis/Run Prediction Models.py"); pm = importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
OUT=Path("results/revision"); OUT.mkdir(parents=True,exist_ok=True)
SEED=20261129
def proto_preds(dp):
    F=pd.read_csv(R+f"/datasets/processed/Features {dp}.csv"); F=F[F.y1.notna()].reset_index(drop=True)
    tr,te=F[F.split=="train"],F[F.split=="test"].reset_index(drop=True)
    preds={};Cs={}
    for k,(num,cat) in pm.SETS.items():
        m,c=pm.fit_logit(tr,tr.y1.astype(int).values,num,cat); preds[k]=m.predict_proba(te)[:,1]; Cs[k]=c
    m,prm=pm.fit_hgb(tr,tr.y1.astype(int).values,pm.I_NUM,pm.CAT); preds["I-GB"]=m.predict_proba(te)[:,1]
    preds["Rule"]=pm.triage_rank(te)/len(te)
    return F,tr,te,preds,Cs
store={}
for dp in ["D1","D2"]:
    F,tr,te,preds,Cs=proto_preds(dp); store[dp]=(F,tr,te,preds,Cs)
    old=pd.read_csv(R+f"/results/primary {dp}/Test Predictions.csv")
    y=te.y1.astype(int).values
    print(dp,len(te),y.sum(),Cs,{k:round(roc_auc_score(y,p),3) for k,p in preds.items()})
    print(" stored:",{k:round(roc_auc_score(old.y,old[k]),3) for k in old.columns[2:]}, "same ids", (old.project_id.values==te.project_id.values).all(), "maxdiff I", np.abs(old.I.values-preds["I"]).max())

# %% Cell 9
spec2 = importlib.util.spec_from_file_location("rsa", R+"/code/analysis/Run Strict Analyses.py"); rsa = importlib.util.module_from_spec(spec2)
src=open(R+"/code/analysis/Run Strict Analyses.py").read()
# exec definitions only (avoid main)
cut=src.find('if __name__'); print(cut)
exec(compile(src[:cut] if cut>0 else src, "rsa","exec"), rsa.__dict__)
sets={}
cty={}
for dp in ["D1","D2"]:
    F=pd.read_csv(R+f"/datasets/processed/Features {dp}.csv")
    cty[dp]=F.set_index("project_id").apply(lambda r: ("MULTI_"+r.name) if (r.multi_country==True or pd.isna(r.iso3)) else r.iso3,axis=1)
# protocol chrono already in store; strict chrono + rolling, protocol rolling
for dp in ["D1","D2"]:
    F0,tr,te,preds,Cs=store[dp]
    sets[("protocol","chrono",dp)]=(te.project_id.values,te.y1.astype(int).values,preds)
    Fs=rsa.load(dp,"strict"); te_s,pr_s=rsa.predict_chrono(Fs,rsa.STRICT); pr_s["Rule"]=pr_s.pop("Triage rule")
    sets[("strict","chrono",dp)]=(te_s.project_id.values,te_s.y1.astype(int).values,pr_s)
    for sp,S in [("strict",rsa.STRICT),("protocol",rsa.PROTO)]:
        Fx=rsa.load(dp,sp); allp,pr,folds=rsa.predict_rolling(Fx,S); pr["Rule"]=pr.pop("Triage rule")
        sets[(sp,"rolling",dp)]=(allp.project_id.values,allp.y1.astype(int).values,pr)
for k,(ids,y,pr) in sets.items():
    print(k,len(y),y.sum(),{m:round(roc_auc_score(y,p),3) for m,p in pr.items()})
import pickle; pickle.dump(sets,open("cache/.cache_sets.pkl","wb"))

# %% Cell 10
from scipy import stats
def recall_k(y,s,f):
    k=max(1,int(round(f*len(y)))); idx=np.argsort(-s,kind="stable")[:k]; return y[idx].sum()/max(1,y.sum()), y[idx].sum(), k
def cl_boot(ids,y,pr,dp,B=2000,seed=SEED):
    cl=pd.Series(ids).map(cty[dp]).fillna(pd.Series(ids).radd("MULTI_")).values
    u,inv=np.unique(cl,return_inverse=True); groups=[np.where(inv==g)[0] for g in range(len(u))]
    rng=np.random.default_rng(seed); out=[]; fails=0
    while len(out)<B:
        g=rng.integers(0,len(u),len(u)); i=np.concatenate([groups[j] for j in g]); yb=y[i]
        if yb.sum()<5 or yb.sum()==len(yb): fails+=1; continue
        r={f"auc_{m}":roc_auc_score(yb,p[i]) for m,p in pr.items()}
        for f in (0.1,0.2,0.3):
            for m,p in pr.items(): r[f"rec{int(f*100)}_{m}"]=recall_k(yb,p[i],f)[0]
        out.append(r)
    return pd.DataFrame(out), fails, len(u)
boot={}
for key,(ids,y,pr) in sets.items():
    bdf,fails,nc=cl_boot(ids,y,pr,key[2]); boot[key]=(bdf,fails,nc); print(key,"clusters",nc,"failed resamples",fails)
pickle.dump(boot,open("cache/.cache_boot.pkl","wb"))

# %% Cell 11
import gzip, json, glob, re
fs=sorted(glob.glob("Project Intelligence/datasets/raw/World Bank Document Text/Full/*.jsonl.gz"))
shown=0
with gzip.open(fs[5],'rt') as f:
    for l in f:
        d=json.loads(l)
        if d['docty'].startswith('Implementation') and 'Implementation Status and Key Decisions' in d['excerpt']:
            t=re.sub(r'[ \t]{2,}',' ',d['excerpt']); print(t[:5000]); print("......"); shown+=1
            if shown>=1: break
with gzip.open(fs[5],'rt') as f:
    for l in f:
        d=json.loads(l)
        if d['docty'].startswith('Project Paper') and 'Restructuring' in d['excerpt'][:3000]:
            t=re.sub(r'[ \t]{2,}',' ',d['excerpt']); print(t[:4500]); break

# %% Cell 12
import gzip, json, glob, re, os, pandas as pd
fs=sorted(glob.glob("Project Intelligence/datasets/raw/World Bank Document Text/Full/*.jsonl.gz"))
os.makedirs("cache/",exist_ok=True)
START=re.compile(r"(Implementation Status Overview|Implementation Status and Key Decisions|Key Decisions Regarding Implementation)",re.I)
STOP=re.compile(r"(\n\s*Locations\b|\n\s*Results\b|\n\s*Risks?\b|\n\s*Data on Financial|\n\s*Restructuring History|\n\s*Related Project|\n\s*Systematic Operations Risk|\n\s*Key Risks|\n\s*Project Development Objective Indicators|\n\s*Intermediate Results Indicators|\[\[offset)",re.I)
PAGE=re.compile(r"(Page \d+ of \d+|Public Disclosure Copy|The World Bank\s+Implementation Status & Results Report.*|\d{1,2}/\d{1,2}/\d{4}|Report No: ISR\d+)")
def narrative(t):
    out=[]
    for m in START.finditer(t):
        seg=t[m.end():m.end()+6000]; s=STOP.search(seg); seg=seg[:s.start()] if s else seg
        seg=PAGE.sub(" ",seg); seg=re.sub(r"\s+"," ",seg).strip()
        if len(seg)>20: out.append(seg)
    return " ".join(dict.fromkeys(out))
PDOCH=re.compile(r"Has the Project Development Objective been changed since Board Approval[^?]*\?\s*(Yes|No)\s*(\n|PHR|$)",re.I)
rows=[]
for f in fs:
    with gzip.open(f,'rt') as fh:
        for l in fh:
            d=json.loads(l); t=d.get('excerpt') or ''
            if d['docty'].startswith('Implementation'):
                m=PDOCH.search(t); both=bool(re.search(r"Has the Project Development Objective been changed[^?]*\?\s*Yes\s+No",t))
                rows.append({"doc_id":str(d['doc_id']),"docty":"ISR","narr":narrative(t),"pdo_changed":(None if (both or not m) else m.group(1).title()),
                             "ttl_in_text":"Task Team Leader" in t,"chars":int(d.get('text_chars') or 0),"exlen":len(t)})
nd=pd.DataFrame(rows); nd["narr_len"]=nd.narr.str.len()
nd.to_csv("cache/isr_narratives.csv.gz",index=False)
print(len(nd), (nd.narr_len>0).mean(), nd.narr_len.describe(), nd.pdo_changed.value_counts(dropna=False), nd.ttl_in_text.mean())

# %% Cell 13
Z=2.8016  # z_0.975 + z_0.80
rows=[]
for key,(bdf,fails,nc) in boot.items():
    ids,y,pr=sets[key]; n=len(y); ev=int(y.sum())
    pt={m:roc_auc_score(y,p) for m,p in pr.items()}
    rc={m:recall_k(y,p,0.2)[0] for m,p in pr.items()}
    for lab,a,b,kind in [("AUROC I minus B2","I","B2","auc"),("AUROC Rule minus I","Rule","I","auc"),("Recall20 I minus Rule","I","Rule","rec20"),("Recall20 I minus B2","I","B2","rec20")]:
        v=(bdf[f"{kind}_{a}"]-bdf[f"{kind}_{b}"]).values
        est=(pt[a]-pt[b]) if kind=="auc" else (rc[a]-rc[b])
        se=v.std(ddof=1)
        rows.append(dict(spec=key[0],design=key[1],dp=key[2],n=n,events=ev,clusters=nc,comparison=lab,estimate=est,boot_mean=v.mean(),
            lo95=np.percentile(v,2.5),hi95=np.percentile(v,97.5),lo90=np.percentile(v,5),hi90=np.percentile(v,95),se=se,mde80=Z*se,B=len(v)))
res=pd.DataFrame(rows)
# equivalence / NI
def eq(r,m):
    return ("equivalent" if (r.lo90>-m and r.hi90<m) else ("not equivalent" if (r.lo90>m or r.hi90<-m) else "inconclusive"))
for m in [0.01,0.02,0.03]:
    res.loc[res.comparison.str.startswith("AUROC"),f"eq_{m}"]=res[res.comparison.str.startswith("AUROC")].apply(lambda r:eq(r,m),axis=1)
for m in [0.025,0.05,0.10]:
    res.loc[res.comparison.str.startswith("Recall"),f"eq_{m}"]=res[res.comparison.str.startswith("Recall")].apply(lambda r:eq(r,m),axis=1)
res.to_csv(OUT/"Cluster Bootstrap Differences.csv",index=False)
pd.set_option("display.width",250); pd.set_option("display.max_columns",30)
print(res[["spec","design","dp","n","events","clusters","comparison","estimate","lo95","hi95","lo90","hi90","se","mde80"]].round(3).to_string())
print(res[[c for c in res.columns if c.startswith("eq_")]+["spec","design","dp","comparison"]].to_string())

# %% Cell 14
ni=[]
for _,r in res.iterrows():
    if r.comparison=="AUROC Rule minus I":   # rule non-inferior to I if lo90 > -m
        for m in [0.01,0.02,0.03]: ni.append(dict(spec=r.spec,design=r.design,dp=r.dp,metric="AUROC",margin=m,lower_bound_rule_minus_I=r.lo90,rule_noninferior=r.lo90>-m))
    if r.comparison=="Recall20 I minus Rule":
        for m in [0.025,0.05,0.10]: ni.append(dict(spec=r.spec,design=r.design,dp=r.dp,metric="Recall20",margin=m,lower_bound_rule_minus_I=-r.hi90,rule_noninferior=(-r.hi90)>-m))
ni=pd.DataFrame(ni); ni.to_csv(OUT/"Non Inferiority Rule Versus Integrated.csv",index=False)
print(ni.pivot_table(index=["spec","design","dp"],columns=["metric","margin"],values="rule_noninferior").to_string())
# lift table
lift=[]
for key in [("protocol","chrono","D1"),("strict","chrono","D1"),("protocol","chrono","D2"),("strict","chrono","D2")]:
    ids,y,pr=sets[key]; bdf=boot[key][0]; n=len(y); E=y.sum(); prev=E/n
    for f in (0.1,0.2,0.3):
        k=int(round(f*n))
        lift.append(dict(spec=key[0],dp=key[2],capacity=f,policy="Random",selected=k,identified=round(f*E,1),recall=f,precision=prev,lift=1.0,extra_vs_random=0,extra_vs_rule=None,false_pos=round(k-f*E,1)))
        rrule=recall_k(y,pr["Rule"],f)[0]
        for m,p in pr.items():
            rec,idn,k=recall_k(y,p,f); bs=bdf[f"rec{int(f*100)}_{m}"]
            lo,hi=np.percentile(bs,[2.5,97.5]); dv=(bs-bdf[f"rec{int(f*100)}_Rule"])*E
            lift.append(dict(spec=key[0],dp=key[2],capacity=f,policy=m,selected=k,identified=int(idn),recall=rec,recall_lo=lo,recall_hi=hi,precision=idn/k,lift=rec/f,lift_lo=lo/f,lift_hi=hi/f,
                             extra_vs_random=idn-f*E,extra_vs_rule=idn-rrule*E,extra_vs_rule_lo=np.percentile(dv,2.5),extra_vs_rule_hi=np.percentile(dv,97.5),false_pos=k-idn))
lift=pd.DataFrame(lift); lift.to_csv(OUT/"Review Capacity Lift.csv",index=False)
print(lift[(lift.spec=="protocol")&(lift.dp=="D1")].round(3).to_string())
print(lift[(lift.spec=="strict")&(lift.dp=="D1")&(lift.capacity==0.2)].round(3).to_string())
print(lift[(lift.dp=="D2")&(lift.capacity==0.2)].round(3).to_string())

# %% Cell 15
pan=pd.read_csv(R+"/datasets/interim/ISR Panel.csv.gz",parse_dates=["report_date"],low_memory=False)
pan["year"]=pan.report_date.dt.year
print(pan.risk_cur.value_counts(dropna=False).sort_index())
g=pan[(pan.year>=2010)&(pan.year<=2026)].groupby("year")
rk=pd.DataFrame({"isrs":g.size(),"risk_missing":g.risk_cur.apply(lambda s:s.isna().mean()),
   "risk_sub_high_among_rated":g.risk_cur.apply(lambda s:(s.dropna()>=3).mean()),
   "risk_high_among_rated":g.risk_cur.apply(lambda s:(s.dropna()>=4).mean()),
   "old_layout_share":g.old_layout.apply(lambda s:(s==True).mean()),
   "warning_share":g.apply(lambda d:(d[["pdo_cur","ip_cur"]].min(axis=1)<=3).mean())})
for v in [1,2,3,4]: rk[f"risk_{v}"]=g.risk_cur.apply(lambda s:(s.dropna()==v).mean())
rk.to_csv(OUT/"Risk Rating History By Year.csv"); print(rk.round(3).to_string())
# by layout and quarter around Oct 2014
pan["q"]=pan.report_date.dt.to_period("Q")
sub=pan[(pan.report_date>="2013-07-01")&(pan.report_date<"2016-07-01")]
print(sub.groupby("q").agg(n=("risk_cur","size"),miss=("risk_cur",lambda s:s.isna().mean()),subhigh=("risk_cur",lambda s:(s.dropna()>=3).mean()),old=("old_layout",lambda s:(s==True).mean())).round(3).to_string())

# %% Cell 16
import statsmodels.formula.api as smf, statsmodels.api as sm
# structural break: quarterly logistic step at 2014Q4 on rated reports 2011-2019
d=pan[(pan.report_date>="2011-07-01")&(pan.report_date<"2019-07-01")&pan.risk_cur.notna()].copy()
d["t"]=(d.report_date-pd.Timestamp("2014-10-01")).dt.days/365.25; d["post"]=(d.t>=0).astype(int); d["sh"]=(d.risk_cur>=3).astype(int)
d["cl"]=d.project_id
mb=smf.glm("sh~t+post+t:post",d,family=sm.families.Binomial()).fit(cov_type="cluster",cov_kwds={"groups":pd.factorize(d.cl)[0]})
print(mb.summary().tables[1])
brk={"step_OR":float(np.exp(mb.params["post"])),"lo":float(np.exp(mb.conf_int().loc["post",0])),"hi":float(np.exp(mb.conf_int().loc["post",1])),
     "pre_slope_OR_per_year":float(np.exp(mb.params["t"])),"post_slope_OR_per_year":float(np.exp(mb.params["t"]+mb.params["t:post"])),"n":len(d)}
print(brk)
# no-risk refits
def rule_norisk(df):
    worst=df[["pdo_last","ip_last"]].min(axis=1).fillna(4.5); warn=(worst<=3).astype(int); tot=df[["pdo_last","ip_last"]].sum(axis=1,min_count=1).fillna(9)
    key=pd.DataFrame({"warn":-warn,"worst":worst,"tot":tot,"tie":np.arange(len(df))}); order=key.sort_values(["warn","worst","tot","tie"]).index
    return pd.Series(np.arange(len(df))[::-1],index=order).reindex(df.index).values.astype(float)/len(df)
def fit_sets(tr,te,S):
    pr={}
    for k,(num,cat) in S.items():
        m,_=pm.fit_logit(tr,tr.y1.astype(int).values,num,cat); pr[k]=m.predict_proba(te)[:,1]
    return pr
drop=["risk_last","risk_rose"]
NR_P={k:([c for c in v[0] if c not in drop],v[1]) for k,v in pm.SETS.items()}
NR_S={k:([c for c in v[0] if c not in drop],v[1]) for k,v in rsa.STRICT.items()}
# era: post-SORT indicator for the latest ISR before decision; risk set missing for pre-SORT ISRs (comparable period)
sets_risk={}
for dp in ["D1","D2"]:
    for sp,S,NR in [("protocol",pm.SETS,NR_P),("strict",rsa.STRICT,NR_S)]:
        F=rsa.load(dp,sp) if sp=="strict" else pd.read_csv(R+f"/datasets/processed/Features {dp}.csv",parse_dates=["decision_date"])
        F=F[F.y1.notna()].reset_index(drop=True)
        F["last_isr_date"]=F.decision_date-pd.to_timedelta(F.months_since_last_isr*30.44,unit="D")
        F["post_sort"]=(F.last_isr_date>="2014-10-01").astype(float)
        F["risk_cmp"]=np.where(F.post_sort==1,F.risk_last,np.nan)
        F["risk_x_era"]=F.risk_last*F.post_sort
        tr,te=F[F.split=="train"],F[F.split=="test"].reset_index(drop=True)
        y=te.y1.astype(int).values
        variants={"all risk":S,"no risk":NR,
                  "risk + era":{k:(v[0]+(["post_sort","risk_x_era"] if "risk_last" in v[0] else []),v[1]) for k,v in S.items()},
                  "comparable-period risk":{k:([("risk_cmp" if c=="risk_last" else c) for c in v[0]],v[1]) for k,v in S.items()}}
        for vn,V in variants.items():
            pr=fit_sets(tr,te,V); pr["Rule"]=(rule_norisk(te) if vn=="no risk" else pm.triage_rank(te)/len(te))
            sets_risk[(sp,vn,dp)]=(te.project_id.values,y,pr)
            print(sp,dp,vn,"train post-SORT share %.2f test %.2f"%(tr.post_sort.mean(),te.post_sort.mean()),{m:round(roc_auc_score(y,p),3) for m,p in pr.items()},
                  "rec20 I %.3f Rule %.3f"%(recall_k(y,pr["I"],.2)[0],recall_k(y,pr["Rule"],.2)[0]))
json.dump(brk,open(OUT/"Risk Rating Structural Break.json","w"),indent=1)

# %% Cell 17
spec3=importlib.util.spec_from_file_location("srt",R+"/code/analysis/Run Strict Response Timing.py"); srt=importlib.util.module_from_spec(spec3); spec3.loader.exec_module(srt)
c1,pan_s,ev,fin=srt.load()
for c in ["chg_closing_date","chg_pdo","chg_results","chg_components","chg_reallocation","chg_cancellation"]:
    ev[c]=ev[c].map({True:True,False:False,"True":True,"False":False}).fillna(False).astype(bool)
ev["level"]=ev.level.astype(str)
base=srt.build(c1,pan_s,ev,fin)   # 994
rr=ev[ev.pp_kind=="restructuring"].merge(base[["project_id","warn_date","landmark"]],on="project_id")
win=rr[(rr.event_date>=rr.warn_date)&(rr.event_date<=rr.landmark)]
types={"Closing-date extension":"chg_closing_date","Development objective change":"chg_pdo","Results-framework change":"chg_results",
       "Component change":"chg_components","Reallocation":"chg_reallocation","Partial cancellation":"chg_cancellation"}
win=win.assign(objective_changing=win.chg_pdo|win.chg_results, ext_only=win.chg_closing_date&~(win.chg_pdo|win.chg_results|win.chg_components|win.chg_reallocation|win.chg_cancellation),
               level2=win.level.str.startswith("2"), level1=win.level.str.startswith("1"))
anyw=set(win.project_id)
rows=[]
def run(label,exposed_ids,comparator="unrestructured"):
    d=base.copy(); d["early_restructuring"]=d.project_id.isin(exposed_ids).astype(int)
    if comparator=="unrestructured": d=d[(d.early_restructuring==1)|(~d.project_id.isin(anyw))]
    if d.early_restructuring.sum()<10: rows.append({"analysis":label,"comparator":comparator,"n":len(d),"exposed":int(d.early_restructuring.sum()),"note":"too few exposed"}); return
    m=srt.fit(d,"y1 ~ early_restructuring + "+srt.COV); r=srt.orrow(label,d,m); r["comparator"]=comparator
    # balance: SMD on worst rating & risk
    for v in ["warn_worst","warn_risk","months_to_warning"]:
        a,b=d[d.early_restructuring==1][v],d[d.early_restructuring==0][v]; r["smd_"+v]=(a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2)
    r["events_exposed"]=int(d[d.early_restructuring==1].y1.sum()); rows.append(r)
run("Any restructuring (original P2)",anyw,"all")
for lab,c in types.items(): run(lab,set(win[win[c]].project_id))
run("Extension only",set(win[win.ext_only].project_id))
run("Objective-changing (PDO or results framework)",set(win[win.objective_changing].project_id))
run("Non-objective-changing only",set(win.project_id)-set(win[win.objective_changing].project_id))
run("Level 1",set(win[win.level1].project_id)); run("Level 2",set(win[win.level2].project_id))
# exclude projects with any objective-changing restructuring at any time before evaluation
objever=set(ev[(ev.pp_kind=="restructuring")&(ev.chg_pdo|ev.chg_results)].project_id)
d=base[~base.project_id.isin(objever)].copy(); m=srt.fit(d,"y1 ~ early_restructuring + "+srt.COV); r=srt.orrow("Excluding projects with any objective-changing restructuring",d,m); r["comparator"]="all"; rows.append(r)
p2t=pd.DataFrame(rows); p2t.to_csv(OUT/"P2 By Restructuring Type.csv",index=False)
print(p2t.round(3).to_string())
print("Holm across type-specific p:",)
from statsmodels.stats.multitest import multipletests
sub=p2t[p2t.p_value.notna()&(p2t.analysis!="Any restructuring (original P2)")]
print(pd.DataFrame({"a":sub.analysis,"p":sub.p_value,"holm":multipletests(sub.p_value,method="holm")[1]}).round(3).to_string())

# %% Cell 18
def quick_ci(ids,y,pr,dp,pairs,B=2000):
    bdf,_,_=cl_boot(ids,y,pr,dp,B); out={}
    for a,b,kind in pairs:
        v=bdf[f"{kind}_{a}"]-bdf[f"{kind}_{b}"]
        est=(roc_auc_score(y,pr[a])-roc_auc_score(y,pr[b])) if kind=="auc" else recall_k(y,pr[a],.2)[0]-recall_k(y,pr[b],.2)[0]
        out[f"{kind} {a}-{b}"]=(round(est,3),round(np.percentile(v,2.5),3),round(np.percentile(v,97.5),3))
    return out
rk_rows=[]
for key,(ids,y,pr) in sets_risk.items():
    if key[1] in ("all risk","no risk"):
        o=quick_ci(ids,y,pr,key[2],[("I","B2","auc"),("Rule","I","auc"),("I","Rule","rec20")],B=1000)
        o.update(dict(spec=key[0],variant=key[1],dp=key[2],auc_I=roc_auc_score(y,pr["I"]),auc_Rule=roc_auc_score(y,pr["Rule"]),auc_B2=roc_auc_score(y,pr["B2"])))
        rk_rows.append(o); print(o)
pd.DataFrame(rk_rows).to_csv(OUT/"Risk Feature Sensitivity.csv",index=False)
# model-specific D1->D2 change on common cohort (strict and protocol)
cc=[]
for sp in ["protocol","strict"]:
    a=sets[(sp,"chrono","D1")]; b=sets[(sp,"chrono","D2")]
    da=pd.DataFrame({"pid":a[0],"y":a[1],**{m+"_1":v for m,v in a[2].items()}}); db=pd.DataFrame({"pid":b[0],**{m+"_2":v for m,v in b[2].items()}})
    c=da.merge(db,on="pid"); y=c.y.values
    # rule must be re-ranked within common cohort: use scores as given (monotone ranks) fine
    rng=np.random.default_rng(SEED)
    for m in ["B1","B2","I","Rule"]:
        est=roc_auc_score(y,c[m+"_2"])-roc_auc_score(y,c[m+"_1"]); bs=[]
        for _ in range(2000):
            i=rng.integers(0,len(y),len(y)); 
            if y[i].sum() in (0,len(i)): continue
            bs.append(roc_auc_score(y[i],c[m+"_2"].values[i])-roc_auc_score(y[i],c[m+"_1"].values[i]))
        cc.append(dict(spec=sp,model=m,n=len(y),events=int(y.sum()),auc_D1=roc_auc_score(y,c[m+"_1"]),auc_D2=roc_auc_score(y,c[m+"_2"]),change=est,lo=np.percentile(bs,2.5),hi=np.percentile(bs,97.5)))
cc=pd.DataFrame(cc); cc.to_csv(OUT/"D1 To D2 Change By Model Common Cohort.csv",index=False); print(cc.round(3).to_string())

# %% Cell 19
import numpy as np, pandas as pd, re, importlib.util, json, warnings; warnings.filterwarnings("ignore")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.metrics import roc_auc_score
R="Project Intelligence"; C="cache/"
spec=importlib.util.spec_from_file_location("rpm",R+"/code/analysis/Run Prediction Models.py"); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
src=open(R+"/code/analysis/Run Strict Analyses.py").read(); rsa=type(pm)("rsa"); exec(compile(src[:src.find('if __name__')],"rsa","exec"),rsa.__dict__)
SEED=20261129
nd=pd.read_csv(C+"isr_narratives.csv.gz",dtype={"doc_id":str})
pan=pd.read_csv(R+"/datasets/interim/ISR Panel.csv.gz",usecols=["doc_id","project_id","report_date","seq_no"],parse_dates=["report_date"],dtype={"doc_id":str})
pan=pan.merge(nd[["doc_id","narr"]],on="doc_id",how="left")
RAT=re.compile(r"\b(highly\s+|moderately\s+)?(un)?satisfactory\b|\b(substantial|high|moderate|low)\s+risk\b|\brisk\s+(rating|is)\s+\w+",re.I)
def mask(t): return RAT.sub(" ratingword ",t)
pan["narr"]=pan.narr.fillna("")
pan["narr_m"]=pan.narr.map(mask)
print("ISR rows",len(pan),"with narrative",(pan.narr.str.len()>0).mean().round(3), "rating words share of narratives", pan.narr.str.contains(RAT).mean().round(3))
def texts(F,col="narr_m",latest_only=False):
    p=pan.merge(F[["project_id","decision_date"]],on="project_id"); p=p[p.report_date<=p.decision_date].sort_values(["project_id","report_date"])
    if latest_only: p=p.groupby("project_id").tail(1)
    t=p.groupby("project_id")[col].apply(lambda s:" ".join(s)); return F.project_id.map(t).fillna("")
def nmodel():
    return GridSearchCV(Pipeline([("tf",TfidfVectorizer(ngram_range=(1,2),min_df=5,max_df=0.9,sublinear_tf=True,max_features=20000,stop_words="english")),
                                  ("lr",LogisticRegression(max_iter=5000))]),{"lr__C":[0.03,0.1,0.3,1,3]},cv=StratifiedKFold(5,shuffle=True,random_state=SEED),scoring="neg_log_loss")
out={}; cov={}
for sp in ["strict","protocol"]:
    for dp in ["D1","D2"]:
        F=rsa.load(dp,sp) if sp=="strict" else pd.read_csv(R+f"/datasets/processed/Features {dp}.csv",parse_dates=["decision_date"])
        F=F[F.y1.notna()].reset_index(drop=True); S=rsa.STRICT if sp=="strict" else pm.SETS
        for col,lo in [("narr_m",False),("narr",False),("narr_m",True)]:
            F["txt"]=texts(F,col,lo)
            tr,te=F[F.split=="train"].reset_index(drop=True),F[F.split=="test"].reset_index(drop=True); ytr,yte=tr.y1.astype(int).values,te.y1.astype(int).values
            g=nmodel().fit(tr.txt,ytr); best=g.best_estimator_
            oof=cross_val_predict(Pipeline(best.steps),tr.txt,ytr,cv=StratifiedKFold(5,shuffle=True,random_state=SEED),method="predict_proba")[:,1]
            nte=best.predict_proba(te.txt)[:,1]
            lg=lambda p:np.log(np.clip(p,1e-6,1-1e-6)/(1-np.clip(p,1e-6,1-1e-6)))
            tr["nscore"]=lg(oof); te["nscore"]=lg(nte)
            pr={"N1":nte}
            for nm,base in [("N2","B2"),("N3","I"),("B2","B2"),("I","I")]:
                num,cat=S[base]; num=num+(["nscore"] if nm.startswith("N") else [])
                m,_=pm.fit_logit(tr,ytr,num,cat); pr[nm]=m.predict_proba(te)[:,1]
            tag=f"{sp}|{dp}|{'masked' if col=='narr_m' else 'unmasked'}|{'latest' if lo else 'all'}"
            out[tag]=pd.DataFrame({"project_id":te.project_id,"y":yte,**pr})
            cov[tag]={"test_with_text":float((te.txt.str.len()>0).mean()),"train_with_text":float((tr.txt.str.len()>0).mean()),"C":g.best_params_["lr__C"],
                      "corr_N1_with_latest_worst_rating":float(pd.Series(nte).corr(te[["pdo_last","ip_last"]].min(axis=1),method="spearman")),
                      **{f"auc_{k}":round(roc_auc_score(yte,v),3) for k,v in pr.items()}}
            print(tag,cov[tag],flush=True)
pd.concat([d.assign(tag=t) for t,d in out.items()]).to_csv(C+"narrative_preds.csv.gz",index=False)
json.dump(cov,open("results/revision/Narrative Model Summary.json","w"),indent=1)

# %% Cell 20
import numpy as np, pandas as pd, re, importlib.util, json, warnings; warnings.filterwarnings("ignore")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.metrics import roc_auc_score
R="Project Intelligence"; C="cache/"
spec=importlib.util.spec_from_file_location("rpm",R+"/code/analysis/Run Prediction Models.py"); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
src=open(R+"/code/analysis/Run Strict Analyses.py").read(); rsa=type(pm)("rsa"); rsa.__dict__["__file__"]=R+"/code/analysis/Run Strict Analyses.py"; exec(compile(src[:src.find('if __name__')],"rsa","exec"),rsa.__dict__)
SEED=20261129
nd=pd.read_csv(C+"isr_narratives.csv.gz",dtype={"doc_id":str})
pan=pd.read_csv(R+"/datasets/interim/ISR Panel.csv.gz",usecols=["doc_id","project_id","report_date","seq_no"],parse_dates=["report_date"],dtype={"doc_id":str})
pan=pan.merge(nd[["doc_id","narr"]],on="doc_id",how="left")
RAT=re.compile(r"\b(highly\s+|moderately\s+)?(un)?satisfactory\b|\b(substantial|high|moderate|low)\s+risk\b|\brisk\s+(rating|is)\s+\w+",re.I)
def mask(t): return RAT.sub(" ratingword ",t)
pan["narr"]=pan.narr.fillna("")
pan["narr_m"]=pan.narr.map(mask)
print("ISR rows",len(pan),"with narrative",(pan.narr.str.len()>0).mean().round(3), "rating words share of narratives", pan.narr.str.contains(RAT).mean().round(3))
def texts(F,col="narr_m",latest_only=False):
    p=pan.merge(F[["project_id","decision_date"]],on="project_id"); p=p[p.report_date<=p.decision_date].sort_values(["project_id","report_date"])
    if latest_only: p=p.groupby("project_id").tail(1)
    t=p.groupby("project_id")[col].apply(lambda s:" ".join(s)); return F.project_id.map(t).fillna("")
def nmodel():
    return GridSearchCV(Pipeline([("tf",TfidfVectorizer(ngram_range=(1,2),min_df=5,max_df=0.9,sublinear_tf=True,max_features=20000,stop_words="english")),
                                  ("lr",LogisticRegression(max_iter=5000))]),{"lr__C":[0.03,0.1,0.3,1,3]},cv=StratifiedKFold(5,shuffle=True,random_state=SEED),scoring="neg_log_loss")
out={}; cov={}
for sp in ["strict","protocol"]:
    for dp in ["D1","D2"]:
        F=rsa.load(dp,sp) if sp=="strict" else pd.read_csv(R+f"/datasets/processed/Features {dp}.csv",parse_dates=["decision_date"])
        F=F[F.y1.notna()].reset_index(drop=True); S=rsa.STRICT if sp=="strict" else pm.SETS
        for col,lo in [("narr_m",False),("narr",False),("narr_m",True)]:
            F["txt"]=texts(F,col,lo)
            tr,te=F[F.split=="train"].reset_index(drop=True),F[F.split=="test"].reset_index(drop=True); ytr,yte=tr.y1.astype(int).values,te.y1.astype(int).values
            g=nmodel().fit(tr.txt,ytr); best=g.best_estimator_
            oof=cross_val_predict(Pipeline(best.steps),tr.txt,ytr,cv=StratifiedKFold(5,shuffle=True,random_state=SEED),method="predict_proba")[:,1]
            nte=best.predict_proba(te.txt)[:,1]
            lg=lambda p:np.log(np.clip(p,1e-6,1-1e-6)/(1-np.clip(p,1e-6,1-1e-6)))
            tr["nscore"]=lg(oof); te["nscore"]=lg(nte)
            pr={"N1":nte}
            for nm,base in [("N2","B2"),("N3","I"),("B2","B2"),("I","I")]:
                num,cat=S[base]; num=num+(["nscore"] if nm.startswith("N") else [])
                m,_=pm.fit_logit(tr,ytr,num,cat); pr[nm]=m.predict_proba(te)[:,1]
            tag=f"{sp}|{dp}|{'masked' if col=='narr_m' else 'unmasked'}|{'latest' if lo else 'all'}"
            out[tag]=pd.DataFrame({"project_id":te.project_id,"y":yte,**pr})
            cov[tag]={"test_with_text":float((te.txt.str.len()>0).mean()),"train_with_text":float((tr.txt.str.len()>0).mean()),"C":g.best_params_["lr__C"],
                      "corr_N1_with_latest_worst_rating":float(pd.Series(nte).corr(te[["pdo_last","ip_last"]].min(axis=1),method="spearman")),
                      **{f"auc_{k}":round(roc_auc_score(yte,v),3) for k,v in pr.items()}}
            print(tag,cov[tag],flush=True)
pd.concat([d.assign(tag=t) for t,d in out.items()]).to_csv(C+"narrative_preds.csv.gz",index=False)
json.dump(cov,open("results/revision/Narrative Model Summary.json","w"),indent=1)

# %% Cell 21
import gzip, json
f="Project Intelligence/datasets/raw/World Bank Projects/All fields/Projects API pages all fields.jsonl.gz"
with gzip.open(f,'rt') as fh:
    l=json.loads(fh.readline())
print(type(l), list(l.keys())[:20] if isinstance(l,dict) else len(l))
rec = l.get('projects') if isinstance(l,dict) else None
if isinstance(rec,dict): k=list(rec.keys())[0]; print(k, {a:str(b)[:80] for a,b in rec[k].items()})

# %% Cell 22
import gzip, json
f="Project Intelligence/datasets/raw/World Bank Projects/All fields/Projects API pages all fields.jsonl.gz"
with gzip.open(f,'rt') as fh:
    l=json.loads(fh.readline())
raw=l['raw']; print(type(raw)); 
if isinstance(raw,str): raw=json.loads(raw)
print(list(raw.keys())[:10]); pr=raw.get('projects'); k=list(pr.keys())[0]; print({a:str(b)[:60] for a,b in pr[k].items()})

# %% Cell 23
import gzip, json, pandas as pd, numpy as np
R="Project Intelligence"
f=R+"/datasets/raw/World Bank Projects/All fields/Projects API pages all fields.jsonl.gz"
recs={}
with gzip.open(f,'rt') as fh:
    for line in fh:
        raw=json.loads(json.loads(line)['raw'])
        for k,v in raw['projects'].items():
            recs[k]={c:v.get(c) for c in ["lendinginstr","status","boardapprovaldate","closingdate","totalamt","regionname","mjsector","projectfinancialtype","teamleaderupi","prodline_exact","countryshortname"]}
P=pd.DataFrame.from_dict(recs,orient="index"); P.index.name="project_id"; P=P.reset_index()
print(len(P)); print(P.lendinginstr.value_counts().head(12)); print(P.status.value_counts())
P.to_csv("cache/projects_api_fields.csv.gz",index=False)

# %% Cell 24
keys=set()
with gzip.open(f,'rt') as fh:
    for i,line in enumerate(fh):
        raw=json.loads(json.loads(line)['raw'])
        for v in raw['projects'].values(): keys|=set(v.keys())
        if i>30: break
print(sorted(k for k in keys if any(s in k.lower() for s in ["instr","lend","type","prod","stat","cancel","amt"])))

# %% Cell 25
import gzip, json
f="Project Intelligence/datasets/raw/World Bank Projects/All fields/Projects API pages all fields.jsonl.gz"
keys=set()
with gzip.open(f,'rt') as fh:
    for i,line in enumerate(fh):
        raw=json.loads(json.loads(line)['raw'])
        for v in raw['projects'].values(): keys|=set(v.keys())
        if i>60: break
print(sorted(k for k in keys if any(s in k.lower() for s in ["instr","lend","type","prod","stat","cancel","amt"])))

# %% Cell 26
import gzip, json, glob, re, pandas as pd, numpy as np
R="Project Intelligence"; C="cache/"
fs=sorted(glob.glob(R+"/datasets/raw/World Bank Document Text/Full/*.jsonl.gz"))
INS=re.compile(r"Lending Instrument:\s*([A-Za-z ,\-]+?)\s{2,}|\|\s*(Investment Project Financing|Program-for-Results Financing|Development Policy Lending|Specific Investment Loan|Adaptable Program Loan|Sector Investment and Maintenance Loan|Technical Assistance Loan|Financial Intermediary Loan|Emergency Recovery Loan|Learning and Innovation Loan|Programmatic Development Policy Loan|Development Policy Financing|Program-for-Results)\s*\|",re.I)
rows=[]
for f in fs:
    with gzip.open(f,'rt') as fh:
        for l in fh:
            d=json.loads(l)
            if not d['docty'].startswith('Implementation'): continue
            m=INS.search((d.get('excerpt') or '')[:3000])
            if m: rows.append((d['project_id'].split(',')[0],(m.group(1) or m.group(2)).strip()))
ins=pd.DataFrame(rows,columns=["project_id","instr"]).groupby("project_id").instr.agg(lambda s:s.value_counts().index[0])
print(ins.value_counts().head(15))
ins.to_csv(C+"instrument_from_isr.csv")

# %% Cell 27
C="cache/"
m=pd.read_csv(R+"/datasets/interim/Project Master.csv",parse_dates=["approval_date","closing_date_current","original_closing"],low_memory=False)
ins=pd.read_csv(C+"instrument_from_isr.csv").set_index("project_id").instr
api=pd.read_csv(C+"projects_api_fields.csv.gz").set_index("project_id")
INV={"Investment Project Financing","Specific Investment Loan","Adaptable Program Loan","Technical Assistance Loan","Emergency Recovery Loan","Sector Investment and Maintenance Loan","Financial Intermediary Loan","Learning and Innovation Loan"}
m["instr_isr"]=m.project_id.map(ins)
m["is_ipf"]=(m.instrument=="IPF")|(m.instrument.isna()&m.instr_isr.isin(INV))
pan_first=pan.sort_values(["project_id","report_date"]).groupby("project_id").head(1).set_index("project_id")
m["has_isr"]=m.project_id.isin(pan.project_id)
cohort=set(sets[("protocol","chrono","D1")][0])|set(store["D1"][0].project_id)
F1=pd.read_csv(R+"/datasets/processed/Features D1.csv"); cohort=set(F1.project_id)|set(pd.read_csv(R+"/datasets/processed/Features D2.csv").project_id)
# exact 1819 cohort per pipeline definition
c1819=m[(m.instrument=="IPF")&(m.approval_fy>=2011)&(m.complete_isr==True)&m.y1.notna()&(m.eval_type_first=="ICRR")&m.original_closing.notna()]
print("pipeline cohort",len(c1819))
U=m[(m.approval_fy>=2011)&(m.approval_fy<=2026)&m.has_isr&m.is_ipf].copy()
U["included"]=U.project_id.isin(c1819.project_id)
U["stage"]=np.select([U.included,U.status=="Active",(U.status=="Closed")&U.outcome_first.isna(),(U.status=="Closed")&U.outcome_first.notna()&(U.eval_type_first!="ICRR"),
                      (U.status=="Closed")&(U.complete_isr!=True)],["included","active","closed, not yet evaluated","closed, evaluated other than first ICRR rating","closed, incomplete ISR sequence"],"other")
print(U.stage.value_counts())
# characteristics
U["planned_years"]=(U.original_closing-U.approval_date).dt.days/365.25
U["log_commit"]=np.log1p(api.totalamt.reindex(U.project_id).astype(float).values)
U["first_worst"]=U.project_id.map(pan_first[["pdo_cur","ip_cur"]].min(axis=1)); U["first_warn"]=(U.first_worst<=3).astype(float); U.loc[U.first_worst.isna(),"first_warn"]=np.nan
U["first_risk_subhigh"]=U.project_id.map((pan_first.risk_cur>=3).astype(float).where(pan_first.risk_cur.notna()))
U["isr_per_year"]=U.n_seq/((pd.Timestamp("2026-11-29").where(U.status!="Closed",U.closing_date_current)-U.approval_date).dt.days/365.25).clip(lower=0.5)
evr=ev[ev.pp_kind=="restructuring"]
U["any_cancellation"]=U.project_id.isin(evr[evr.chg_cancellation].project_id).astype(float)
U["closed_early"]=((U.status=="Closed")&(U.closing_date_current<U.original_closing)).astype(float)
U["extended"]=(U.closing_date_current>U.original_closing+pd.Timedelta(days=30)).astype(float)
U["fcs"]=(U.fcs=="FCS").astype(float).where(U.fcs.notna())
def smd(a,b):
    a,b=a.dropna(),b.dropna(); 
    if len(a)<2 or len(b)<2: return np.nan
    return (a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2)
vars_=["approval_fy","planned_years","log_commit","first_warn","first_risk_subhigh","isr_per_year","any_cancellation","closed_early","extended"]
tab=[]
for grp,G in [("All eligible FY2011+",U),("Eligible FY2016+ (test era)",U[U.approval_fy>=2016]),("Eligible FY2011-2015 (training era)",U[U.approval_fy<=2015])]:
    inc,exc=G[G.included],G[~G.included]
    for v in vars_:
        tab.append(dict(group=grp,variable=v,n_inc=int(inc[v].notna().sum()),n_exc=int(exc[v].notna().sum()),mean_inc=inc[v].mean(),mean_exc=exc[v].mean(),smd=smd(inc[v],exc[v])))
    for reg in U.region.dropna().unique()[:0]: pass
tab=pd.DataFrame(tab); tab.to_csv(OUT/"Included Versus Excluded.csv",index=False); print(tab.round(3).to_string())
# region shares
rs=pd.crosstab(U.region,U.included,normalize="columns").round(3); print(rs)
# closed-early among recent approvals
print(U[U.approval_fy>=2019].groupby("included")[["closed_early","planned_years"]].mean())
U[["project_id","approval_fy","region","stage","included"]].to_csv(OUT/"Eligible Universe Stages.csv",index=False)
print("eligible",len(U),"included",U.included.sum())

# %% Cell 28
endd=U.closing_date_current.where(U.status=="Closed",pd.Timestamp("2026-11-29"))
U["isr_per_year"]=U.n_seq/(((endd-U.approval_date).dt.days/365.25).clip(lower=0.5))
evr=ev[ev.pp_kind=="restructuring"]
U["any_cancellation"]=U.project_id.isin(evr[evr.chg_cancellation].project_id).astype(float)
U["closed_early"]=((U.status=="Closed")&(U.closing_date_current<U.original_closing)).astype(float)
U["extended"]=(U.closing_date_current>U.original_closing+pd.Timedelta(days=30)).astype(float)
U["fcs_flag"]=(U.fcs=="FCS").astype(float).where(U.fcs.notna())
def smd(a,b):
    a,b=a.dropna(),b.dropna()
    if len(a)<2 or len(b)<2: return np.nan
    return (a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2)
vars_=["approval_fy","planned_years","log_commit","first_warn","first_risk_subhigh","isr_per_year","any_cancellation","closed_early","extended"]
tab=[]
for grp,G in [("All eligible FY2011+",U),("Eligible FY2016+ (test era)",U[U.approval_fy>=2016]),("Eligible FY2011-2015 (training era)",U[U.approval_fy<=2015])]:
    inc,exc=G[G.included],G[~G.included]
    for v in vars_:
        tab.append(dict(group=grp,variable=v,n_inc=int(inc[v].notna().sum()),n_exc=int(exc[v].notna().sum()),mean_inc=inc[v].mean(),mean_exc=exc[v].mean(),smd=smd(inc[v],exc[v])))
    # closed-only comparison (excluding active) 
tab=pd.DataFrame(tab); tab.to_csv(OUT/"Included Versus Excluded.csv",index=False); print(tab.round(3).to_string())
print(pd.crosstab(U.region,U.included,normalize="columns").round(3))
print(U.groupby(["approval_fy","stage"]).size().unstack(fill_value=0).to_string())
U[["project_id","approval_fy","region","stage","included"]].to_csv(OUT/"Eligible Universe Stages.csv",index=False)
print("eligible",len(U),"included",int(U.included.sum()))

# %% Cell 29
from sklearn.linear_model import LogisticRegression
# ---- IPW for test-era inclusion (approval FY2016-2019)
E=U[(U.approval_fy>=2016)&(U.approval_fy<=2019)].copy()
X=pd.get_dummies(E[["approval_fy","planned_years","log_commit","first_warn","first_risk_subhigh"]].assign(region=E.region.fillna("NA")),columns=["region"],dtype=float)
for c in ["planned_years","log_commit","first_warn","first_risk_subhigh"]:
    X[c+"_miss"]=X[c].isna().astype(float); X[c]=X[c].fillna(X[c].median())
from sklearn.preprocessing import StandardScaler
ps=LogisticRegression(max_iter=5000,C=1.0).fit(StandardScaler().fit_transform(X),E.included); E["p_inc"]=ps.predict_proba(StandardScaler().fit_transform(X))[:,1]
w=(1/E.set_index("project_id").p_inc); w=w.clip(upper=w.quantile(0.99))
ipw=[]
for key in [("protocol","chrono","D1"),("strict","chrono","D1"),("protocol","chrono","D2"),("strict","chrono","D2")]:
    ids,y,pr=sets[key]; ww=pd.Series(ids).map(w).values; ok=~np.isnan(ww)
    r=dict(spec=key[0],dp=key[2],n_weighted=int(ok.sum()),events=int(y[ok].sum()),ess=float(ww[ok].sum()**2/(ww[ok]**2).sum()))
    for mname in ["B2","I","Rule"]:
        r["auc_"+mname+"_unw"]=roc_auc_score(y[ok],pr[mname][ok]); r["auc_"+mname+"_ipw"]=roc_auc_score(y[ok],pr[mname][ok],sample_weight=ww[ok])
    r["I_minus_B2_unw"]=r["auc_I_unw"]-r["auc_B2_unw"]; r["I_minus_B2_ipw"]=r["auc_I_ipw"]-r["auc_B2_ipw"]; r["Rule_minus_I_ipw"]=r["auc_Rule_ipw"]-r["auc_I_ipw"]
    ipw.append(r)
ipw=pd.DataFrame(ipw); ipw.to_csv(OUT/"Selection Weighted Discrimination.csv",index=False); print(ipw.round(3).to_string())
print("propensity range included",E[E.included].p_inc.min().round(3),E[E.included].p_inc.max().round(3))
# ---- validation of classification vs ISR structured fields
nd=pd.read_csv(C+"isr_narratives.csv.gz",dtype={"doc_id":str},usecols=["doc_id","pdo_changed"])
P=pan.copy(); P["doc_id"]=P.doc_id.astype(str); P=P.merge(nd,on="doc_id",how="left")
P["rev_close"]=pd.to_datetime(P.revised_closing_date,errors="coerce")
P=P.sort_values(["project_id","report_date"])
r=ev[ev.pp_kind=="restructuring"].copy()
val=[]
for _,e in r.iterrows():
    h=P[P.project_id==e.project_id] if False else None
val=None
# vectorised: last ISR before event and first ISR within 9 months after
Pb=P[["project_id","report_date","rev_close","pdo_changed"]].dropna(subset=["report_date"])
rb=r[["doc_id","project_id","event_date","chg_closing_date","chg_pdo","chg_results"]].sort_values("event_date")
before=pd.merge_asof(rb,Pb.sort_values("report_date").rename(columns={"report_date":"event_date"}),on="event_date",by="project_id",direction="backward",suffixes=("","_b"))
after=pd.merge_asof(rb,Pb.sort_values("report_date").rename(columns={"report_date":"event_date"}),on="event_date",by="project_id",direction="forward",tolerance=pd.Timedelta(days=270),suffixes=("","_a"))
vv=rb.copy(); vv["close_b"]=before.rev_close.values; vv["close_a"]=after.rev_close.values; vv["pdo_b"]=before.pdo_changed.values; vv["pdo_a"]=after.pdo_changed.values
def agree(lab,pred,ref):
    d=pd.DataFrame({"p":pred.astype(int),"r":ref.astype(int)})
    tp=((d.p==1)&(d.r==1)).sum(); fp=((d.p==1)&(d.r==0)).sum(); fn=((d.p==0)&(d.r==1)).sum(); tn=((d.p==0)&(d.r==0)).sum(); n=len(d)
    po=(tp+tn)/n; pe=((tp+fp)*(tp+fn)+(fn+tn)*(fp+tn))/n**2; kap=(po-pe)/(1-pe)
    return dict(category=lab,n=n,tp=int(tp),fp=int(fp),fn=int(fn),tn=int(tn),agreement=po,precision=tp/(tp+fp),recall=tp/(tp+fn),f1=2*tp/(2*tp+fp+fn),kappa=kap)
a=vv.dropna(subset=["close_b","close_a"]); ref_ext=(a.close_a-a.close_b).dt.days>30
b=vv[vv.pdo_a.notna()&vv.pdo_b.notna()]; ref_pdo=(b.pdo_b=="No")&(b.pdo_a=="Yes")
b2=vv[vv.pdo_a.notna()]; 
vres=pd.DataFrame([agree("Closing-date extension",a.chg_closing_date,ref_ext),agree("Development objective change (transition No to Yes)",b.chg_pdo,ref_pdo)])
# bootstrap CI over projects for kappa/precision/recall
rng=np.random.default_rng(SEED)
for i,(lab,dd,pred,ref) in enumerate([("ext",a,a.chg_closing_date,ref_ext),("pdo",b,b.chg_pdo,ref_pdo)]):
    pid=dd.project_id.values; u=np.unique(pid); idx={p:np.where(pid==p)[0] for p in u}; ks=[];ps_=[];rs_=[]
    pv,rv=pred.values.astype(int),ref.values.astype(int)
    for _ in range(1000):
        s=np.concatenate([idx[p] for p in rng.choice(u,len(u))]); o=agree("",pd.Series(pv[s]),pd.Series(rv[s])); ks.append(o["kappa"]); ps_.append(o["precision"]); rs_.append(o["recall"])
    vres.loc[i,["kappa_lo","kappa_hi","precision_lo","precision_hi","recall_lo","recall_hi"]]=[*np.percentile(ks,[2.5,97.5]),*np.percentile(ps_,[2.5,97.5]),*np.percentile(rs_,[2.5,97.5])]
vres.to_csv(OUT/"Restructuring Classification Cross Source Validation.csv",index=False); print(vres.round(3).T)

# %% Cell 30
c2=m[(m.instrument.isin(["IPF"])|m.instrument.isna())&(m.approval_fy>=2011)&(m.complete_isr==True)]
w=pan[(pan.pdo_cur<=3)|(pan.ip_cur<=3)].sort_values("report_date").groupby("project_id").head(1).set_index("project_id")
d=c2.merge(w[["report_date"]].rename(columns={"report_date":"warn_date"}),left_on="project_id",right_index=True)
print("C2 warned",len(d))
d=d[d.warn_date<=pd.Timestamp("2026-11-29")-pd.DateOffset(months=12)].copy(); print("with 12m follow-up",len(d))
d["end12"]=d.warn_date+pd.DateOffset(months=12)
rr=ev[ev.pp_kind=="restructuring"].merge(d[["project_id","warn_date","end12"]],on="project_id"); rr=rr[(rr.event_date>=rr.warn_date)&(rr.event_date<=rr.end12)]
qual=rr[~(rr.chg_closing_date|rr.chg_reallocation)|(rr.chg_pdo|rr.chg_results|rr.chg_components|rr.chg_cancellation)]
up=pan.merge(d[["project_id","warn_date","end12"]],on="project_id"); up=up[(up.report_date>up.warn_date)&(up.report_date<=up.end12)&(up.pdo_cur>=4)&(up.ip_cur>=4)]
cl=d[(d.status=="Closed")&(d.closing_date_current<=d.end12)].project_id
fs_=fin.sort_values("snapshot_date"); f0=pd.merge_asof(d.sort_values("warn_date")[["project_id","warn_date"]],fs_.rename(columns={"snapshot_date":"warn_date"})[["project_id","warn_date","original","cancelled"]],on="warn_date",by="project_id",direction="backward")
f1=pd.merge_asof(d.sort_values("end12")[["project_id","end12"]],fs_.rename(columns={"snapshot_date":"end12"})[["project_id","end12","original","cancelled"]],on="end12",by="project_id",direction="backward")
fc=f0.merge(f1,on="project_id",suffixes=("0","1")); canc=fc[(fc.cancelled1-fc.cancelled0)>=0.2*fc.original0].project_id
flags=pd.DataFrame({"project_id":d.project_id})
flags["any_restructuring"]=flags.project_id.isin(rr.project_id); flags["qualifying_restructuring"]=flags.project_id.isin(qual.project_id)
flags["upgrade"]=flags.project_id.isin(up.project_id); flags["closure"]=flags.project_id.isin(cl); flags["cancellation_20pct"]=flags.project_id.isin(canc)
flags["finance_data"]=flags.project_id.isin(fc.project_id)
flags["any_qualifying_action"]=flags[["qualifying_restructuring","upgrade","closure","cancellation_20pct"]].any(axis=1)
bench=flags.drop(columns="project_id").mean().to_frame("share"); bench["n"]=len(flags); print(bench.round(3))
bench.to_csv(OUT/"Proactivity Style Benchmark.csv")

# %% Cell 31
def isr_feats(h,D):
    f={"n_isr":len(h)}
    if len(h)==0: return f
    last=h.iloc[-1]
    f.update(pdo_last=last.pdo_cur,ip_last=last.ip_cur,risk_last=last.risk_cur,pdo_min=h.pdo_cur.min(),ip_min=h.ip_cur.min(),months_since_last_isr=(D-last.report_date).days/30.44)
    worst=h[["pdo_cur","ip_cur"]].min(axis=1); f["share_warning"]=float((worst<=3).mean()) if worst.notna().any() else np.nan
    f["n_downgrades"]=int(((h.pdo_cur.diff()<0)|(h.ip_cur.diff()<0)).sum())
    r_=h.risk_cur.dropna(); f["risk_rose"]=float(r_.iloc[-1]>r_.iloc[0]) if len(r_)>=2 else (0.0 if len(r_)==1 else np.nan)
    g=h.report_date.diff().dt.days.dropna()/30.44; f["max_gap_months"]=g.max() if len(g) else np.nan
    return f
late=[]
Fs=rsa.load("D2","strict"); Fs=Fs[Fs.y1.notna()].reset_index(drop=True)
pg=pan.sort_values(["project_id","seq_no"]).groupby("project_id")
rowsF=[]
for _,rw in Fs.iterrows():
    h=pg.get_group(rw.project_id) if rw.project_id in pg.groups else pan.iloc[:0]
    h=h[h.report_date<=rw.decision_date]
    h=h.iloc[:-1]   # drop latest disclosed ISR
    rowsF.append(isr_feats(h,rw.decision_date))
X=pd.DataFrame(rowsF)
Fx=Fs.copy()
for c in X.columns: Fx[c]=X[c].values
tr,te=Fx[Fx.split=="train"],Fx[Fx.split=="test"].reset_index(drop=True)
pr=fit_sets(tr,te,rsa.STRICT); pr["Rule"]=pm.triage_rank(te)/len(te); y=te.y1.astype(int).values
o=quick_ci(te.project_id.values,y,pr,"D2",[("I","B2","auc"),("Rule","I","auc")],B=1000)
lat={"variant":"strict D2 excluding latest ISR","n":len(y),"events":int(y.sum()),**{"auc_"+k:roc_auc_score(y,v) for k,v in pr.items()},**{k:str(v) for k,v in o.items()},
     "projects_with_no_prior_isr":int((X.n_isr==0).sum())}
print(lat); json.dump(lat,open(OUT/"Late Discrimination Excluding Latest ISR.json","w"),indent=1,default=str)

# %% Cell 32
mm=m.set_index("project_id")
wa=pan[(pan.pdo_cur<=3)|(pan.ip_cur<=3)].sort_values("report_date").groupby("project_id").head(1)[["project_id","report_date"]].rename(columns={"report_date":"wd"})
wa["we"]=wa.wd+pd.DateOffset(months=12)
rst=ev[ev.pp_kind=="restructuring"][["project_id","event_date"]].merge(wa,on="project_id")
r12=set(rst[(rst.event_date>=rst.wd)&(rst.event_date<=rst.we)].project_id)
wa["r12"]=wa.project_id.isin(r12).astype(float); wa["iso3"]=wa.project_id.map(mm.iso3); wa["pg"]=wa.project_id.map(mm.practice_group)
gp=pan.sort_values(["project_id","report_date"]).assign(gap=lambda x:x.groupby("project_id").report_date.diff().dt.days/30.44).dropna(subset=["gap"])
gp["iso3"]=gp.project_id.map(mm.iso3); gp["pg"]=gp.project_id.map(mm.practice_group)
def unit_measures(F,unit):
    resp=[];nresp=[];gapm=[]
    W=wa.dropna(subset=[unit]); G=gp.dropna(subset=[unit])
    Wg={k:v for k,v in W.groupby(unit)}; Gg={k:v for k,v in G.groupby(unit)}
    for _,rw in F.iterrows():
        u=mm.at[rw.project_id,unit] if rw.project_id in mm.index else np.nan
        if pd.isna(u) or u not in Wg: resp.append(np.nan); nresp.append(0)
        else:
            w_=Wg[u]; w_=w_[(w_.we<=rw.decision_date)&(w_.project_id!=rw.project_id)]
            nresp.append(len(w_)); resp.append(w_.r12.mean() if len(w_)>=5 else np.nan)
        if pd.isna(u) or u not in Gg: gapm.append(np.nan)
        else:
            g_=Gg[u]; g_=g_[(g_.report_date<=rw.decision_date)&(g_.project_id!=rw.project_id)]
            gapm.append((g_.gap>9).mean() if len(g_)>=20 else np.nan)
    return np.array(resp),np.array(nresp),np.array(gapm)
F=rsa.load("D1","strict"); F=F[F.y1.notna()].reset_index(drop=True)
cap={}
for unit in ["iso3","pg"]:
    a,nn,g=unit_measures(F,unit); F[f"u_resp_{unit}"]=a; F[f"u_gap_{unit}"]=g
    cap[unit]={"coverage_resp":float(np.mean(~np.isnan(a))),"median_prior_warned":float(np.median(nn)),"coverage_gap":float(np.mean(~np.isnan(g))),
               "sd_resp":float(np.nanstd(a)),"mean_resp":float(np.nanmean(a))}
# ICC of r12 at unit level among warned projects (one-way ANOVA estimator)
def icc(df,unit,y):
    d_=df.dropna(subset=[unit,y]); g=d_.groupby(unit)[y]; k=g.size(); k=k[k>=3]; d_=d_[d_[unit].isin(k.index)]; g=d_.groupby(unit)[y]
    n0=(len(d_)-(g.size()**2).sum()/len(d_))/(g.ngroups-1); msb=(g.size()*(g.mean()-d_[y].mean())**2).sum()/(g.ngroups-1); msw=((d_[y]-g.transform("mean"))**2).sum()/(len(d_)-g.ngroups)
    return float((msb-msw)/(msb+(n0-1)*msw)), int(g.ngroups), len(d_)
for unit in ["iso3","pg"]:
    cap[unit]["icc_r12"],cap[unit]["units"],cap[unit]["warned_projects"]=icc(wa,unit,"r12")
    # stability: unit means 2011-2015 vs 2016-2020 warnings
    a1=wa[(wa.wd.dt.year>=2011)&(wa.wd.dt.year<=2015)].groupby(unit).r12.agg(["mean","size"]); a2=wa[(wa.wd.dt.year>=2016)&(wa.wd.dt.year<=2020)].groupby(unit).r12.agg(["mean","size"])
    j=a1[a1["size"]>=5].join(a2[a2["size"]>=5],lsuffix="1",rsuffix="2",how="inner"); cap[unit]["stability_corr"]=float(j.mean1.corr(j.mean2)); cap[unit]["stability_units"]=len(j)
print(json.dumps(cap,indent=1))
# incremental prediction: strict I + unit measures (country)
tr,te=F[F.split=="train"],F[F.split=="test"].reset_index(drop=True); y=te.y1.astype(int).values
num=rsa.STRICT["I"][0]; prc={}
for lab,extra in [("I",[]),("I+unit country",["u_resp_iso3","u_gap_iso3"]),("I+unit practice",["u_resp_pg","u_gap_pg"])]:
    mdl,_=pm.fit_logit(tr,tr.y1.astype(int).values,num+extra,[]); prc[lab]=mdl.predict_proba(te)[:,1]
prc["B2"]=sets[("strict","chrono","D1")][2]["B2"]
bdf,_,_=cl_boot(te.project_id.values,y,prc,"D1",1000)
for lab in ["I+unit country","I+unit practice"]:
    v=bdf["auc_"+lab]-bdf["auc_I"]; cap[lab]=dict(auc=roc_auc_score(y,prc[lab]),diff_vs_I=roc_auc_score(y,prc[lab])-roc_auc_score(y,prc["I"]),lo=float(np.percentile(v,2.5)),hi=float(np.percentile(v,97.5)))
print({k:cap[k] for k in ["I+unit country","I+unit practice"]})
# P2 moderation by lagged country response propensity (measured at warning date)
b=base.copy()
def lagresp(pid,wd,u):
    w_=wa[(wa.iso3==u)&(wa.we<=wd)&(wa.project_id!=pid)]; return w_.r12.mean() if len(w_)>=5 else np.nan
b["u_resp"]=[lagresp(p,wd_,mm.at[p,"iso3"] if p in mm.index else None) for p,wd_ in zip(b.project_id,b.warn_date)]
bb=b.dropna(subset=["u_resp"]).copy(); bb["u_resp_z"]=(bb.u_resp-bb.u_resp.mean())/bb.u_resp.std()
mi=srt.fit(bb,"y1 ~ early_restructuring * u_resp_z + "+srt.COV)
cap["P2_moderation_country_response"]={"n":len(bb),"events":int(bb.y1.sum()),**{t:[float(np.exp(mi.params[t])),*np.exp(mi.conf_int().loc[t]).tolist()] for t in ["early_restructuring","u_resp_z","early_restructuring:u_resp_z"]}}
print(cap["P2_moderation_country_response"])
json.dump(cap,open(OUT/"Capability Proxy Investigation.json","w"),indent=1)

# %% Cell 33
mm["pg"]=mm.practice_group
F=rsa.load("D1","strict"); F=F[F.y1.notna()].reset_index(drop=True)
cap={}
for unit in ["iso3","pg"]:
    a,nn,g=unit_measures(F,unit); F[f"u_resp_{unit}"]=a; F[f"u_gap_{unit}"]=g
    cap[unit]={"coverage_resp":float(np.mean(~np.isnan(a))),"median_prior_warned":float(np.median(nn)),"coverage_gap":float(np.mean(~np.isnan(g))),
               "sd_resp":float(np.nanstd(a)),"mean_resp":float(np.nanmean(a))}
for unit in ["iso3","pg"]:
    cap[unit]["icc_r12"],cap[unit]["units"],cap[unit]["warned_projects"]=icc(wa,unit,"r12")
    a1=wa[(wa.wd.dt.year>=2011)&(wa.wd.dt.year<=2015)].groupby(unit).r12.agg(["mean","size"]); a2=wa[(wa.wd.dt.year>=2016)&(wa.wd.dt.year<=2020)].groupby(unit).r12.agg(["mean","size"])
    j=a1[a1["size"]>=5].join(a2[a2["size"]>=5],lsuffix="1",rsuffix="2",how="inner"); cap[unit]["stability_corr"]=float(j.mean1.corr(j.mean2)); cap[unit]["stability_units"]=len(j)
print(json.dumps(cap,indent=1))
tr,te=F[F.split=="train"],F[F.split=="test"].reset_index(drop=True); y=te.y1.astype(int).values
num=rsa.STRICT["I"][0]; prc={}
for lab,extra in [("I",[]),("I+unit country",["u_resp_iso3","u_gap_iso3"]),("I+unit practice",["u_resp_pg","u_gap_pg"])]:
    mdl,_=pm.fit_logit(tr,tr.y1.astype(int).values,num+extra,[]); prc[lab]=mdl.predict_proba(te)[:,1]
bdf,_,_=cl_boot(te.project_id.values,y,prc,"D1",1000)
for lab in ["I+unit country","I+unit practice"]:
    v=bdf["auc_"+lab]-bdf["auc_I"]; cap[lab]=dict(auc=roc_auc_score(y,prc[lab]),diff_vs_I=roc_auc_score(y,prc[lab])-roc_auc_score(y,prc["I"]),lo=float(np.percentile(v,2.5)),hi=float(np.percentile(v,97.5)))
print({k:cap[k] for k in ["I+unit country","I+unit practice"]})
b=base.copy()
b["u_resp"]=[lagresp(p,wd_,mm.at[p,"iso3"] if p in mm.index else None) for p,wd_ in zip(b.project_id,b.warn_date)]
bb=b.dropna(subset=["u_resp"]).copy(); bb["u_resp_z"]=(bb.u_resp-bb.u_resp.mean())/bb.u_resp.std()
mi=srt.fit(bb,"y1 ~ early_restructuring * u_resp_z + "+srt.COV)
cap["P2_moderation_country_response"]={"n":len(bb),"events":int(bb.y1.sum()),**{t:[float(np.exp(mi.params[t])),*np.exp(mi.conf_int().loc[t]).tolist()] for t in ["early_restructuring","u_resp_z","early_restructuring:u_resp_z"]}}
print(cap["P2_moderation_country_response"])
json.dump(cap,open(OUT/"Capability Proxy Investigation.json","w"),indent=1)

# %% Cell 34
def icc(df,unit,y):
    d_=df.dropna(subset=[unit,y]); k=d_.groupby(unit).size(); d_=d_[d_[unit].isin(k[k>=3].index)]; g=d_.groupby(unit)[y]
    n0=(len(d_)-(g.size()**2).sum()/len(d_))/(g.ngroups-1); msb=(g.size()*(g.mean()-d_[y].mean())**2).sum()/(g.ngroups-1); msw=((d_[y]-g.transform("mean"))**2).sum()/(len(d_)-g.ngroups)
    return float((msb-msw)/(msb+(n0-1)*msw)), int(g.ngroups), len(d_)
def lagresp(pid,wd,u):
    w_=wa[(wa.iso3==u)&(wa.we<=wd)&(wa.project_id!=pid)]; return w_.r12.mean() if len(w_)>=5 else np.nan
cap={}
for unit in ["iso3","pg"]:
    a,nn,g=unit_measures(F,unit); F[f"u_resp_{unit}"]=a; F[f"u_gap_{unit}"]=g
    cap[unit]={"coverage_resp":float(np.mean(~np.isnan(a))),"median_prior_warned":float(np.median(nn)),"coverage_gap":float(np.mean(~np.isnan(g))),"sd_resp":float(np.nanstd(a)),"mean_resp":float(np.nanmean(a))}
    cap[unit]["icc_r12"],cap[unit]["units"],cap[unit]["warned_projects"]=icc(wa,unit,"r12")
    a1=wa[(wa.wd.dt.year>=2011)&(wa.wd.dt.year<=2015)].groupby(unit).r12.agg(["mean","size"]); a2=wa[(wa.wd.dt.year>=2016)&(wa.wd.dt.year<=2020)].groupby(unit).r12.agg(["mean","size"])
    j=a1[a1["size"]>=5].join(a2[a2["size"]>=5],lsuffix="1",rsuffix="2",how="inner"); cap[unit]["stability_corr"]=float(j.mean1.corr(j.mean2)); cap[unit]["stability_units"]=len(j)
print(json.dumps(cap,indent=1))
tr,te=F[F.split=="train"],F[F.split=="test"].reset_index(drop=True); y=te.y1.astype(int).values
num=rsa.STRICT["I"][0]; prc={}
for lab,extra in [("I",[]),("I+unit country",["u_resp_iso3","u_gap_iso3"]),("I+unit practice",["u_resp_pg","u_gap_pg"])]:
    mdl,_=pm.fit_logit(tr,tr.y1.astype(int).values,num+extra,[]); prc[lab]=mdl.predict_proba(te)[:,1]
bdf,_,_=cl_boot(te.project_id.values,y,prc,"D1",1000)
for lab in ["I+unit country","I+unit practice"]:
    v=bdf["auc_"+lab]-bdf["auc_I"]; cap[lab]=dict(auc=roc_auc_score(y,prc[lab]),diff_vs_I=roc_auc_score(y,prc[lab])-roc_auc_score(y,prc["I"]),lo=float(np.percentile(v,2.5)),hi=float(np.percentile(v,97.5)))
print({k:cap[k] for k in ["I+unit country","I+unit practice"]})
b=base.copy(); b["u_resp"]=[lagresp(p,wd_,mm.at[p,"iso3"] if p in mm.index else None) for p,wd_ in zip(b.project_id,b.warn_date)]
bb=b.dropna(subset=["u_resp"]).copy(); bb["u_resp_z"]=(bb.u_resp-bb.u_resp.mean())/bb.u_resp.std()
mi=srt.fit(bb,"y1 ~ early_restructuring * u_resp_z + "+srt.COV)
cap["P2_moderation_country_response"]={"n":len(bb),"events":int(bb.y1.sum()),**{t:[float(np.exp(mi.params[t])),*np.exp(mi.conf_int().loc[t]).tolist()] for t in ["early_restructuring","u_resp_z","early_restructuring:u_resp_z"]}}
print(cap["P2_moderation_country_response"])
json.dump(cap,open(OUT/"Capability Proxy Investigation.json","w"),indent=1)
# narrative CIs
npred=pd.read_csv(C+"narrative_preds.csv.gz")
nres=[]
for tag,g in npred.groupby("tag"):
    sp,dp,mk,sc=tag.split("|"); 
    if not (mk=="masked" and sc=="all"): continue
    g=g.reset_index(drop=True); yy=g.y.values; prn={k:g[k].values for k in ["N1","N2","N3","B2","I"]}
    bd,_,_=cl_boot(g.project_id.values,yy,prn,dp,1000)
    for a_,b_ in [("N1","B2"),("N2","B2"),("N3","I")]:
        v=bd["auc_"+a_]-bd["auc_"+b_]; vr=bd["rec20_"+a_]-bd["rec20_"+b_]
        nres.append(dict(spec=sp,dp=dp,comparison=f"{a_} minus {b_}",auc_a=roc_auc_score(yy,prn[a_]),auc_b=roc_auc_score(yy,prn[b_]),diff=roc_auc_score(yy,prn[a_])-roc_auc_score(yy,prn[b_]),lo=np.percentile(v,2.5),hi=np.percentile(v,97.5),
                         rec20_diff=recall_k(yy,prn[a_],.2)[0]-recall_k(yy,prn[b_],.2)[0],rec_lo=np.percentile(vr,2.5),rec_hi=np.percentile(vr,97.5)))
nres=pd.DataFrame(nres); nres.to_csv(OUT/"Narrative Model Comparison.csv",index=False); print(nres.round(3).to_string())

# %% Cell 35
import numpy as np, pandas as pd, json
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
R="Project Intelligence"; SEED=20261129
s=pd.read_csv(R+"/datasets/processed/UK Harmonised Panel.csv")
print(len(s), s.key.nunique(), s.split.value_counts().to_dict(), s.groupby("split").y.agg(["mean","sum","size"]).to_dict())
tr,te=s[s.split=="train"],s[s.split=="test"]
known=te.key.isin(tr.key); print("test rows from projects seen in training",known.mean().round(3),"test projects",te.key.nunique(),"of which seen",te[known].key.nunique())
print("releases per project median",s.groupby("key").size().median(), "train releases",sorted(tr.release_year.unique()),"test",sorted(te.release_year.unique()))
print("coverage test",te[["fy_variance","wlc_change","slip_months"]].notna().mean().round(3).to_dict(),"train",tr[["fy_variance","wlc_change","slip_months"]].notna().mean().round(3).to_dict())
base=["dca_now","dca_red_now"]; integ=base+["fy_variance","wlc_change","slip_months"]
def fit(trd,ted,cols,ind=True):
    m=Pipeline([("imp",SimpleImputer(strategy="median",add_indicator=ind)),("sc",StandardScaler()),("lr",LogisticRegression(C=1.0,max_iter=2000))]).fit(trd[cols],trd.y); return m.predict_proba(ted[cols])[:,1]
def compare(trd,ted,label,ind=True):
    pb=fit(trd,ted,base,ind); pi=fit(trd,ted,integ,ind); y=ted.y.values
    keys=ted.key.values; u=np.unique(keys); idx={k:np.where(keys==k)[0] for k in u}; rng=np.random.default_rng(SEED); dd=[]
    for _ in range(2000):
        i=np.concatenate([idx[k] for k in rng.choice(u,len(u))])
        if y[i].sum() in (0,len(i)): continue
        dd.append(roc_auc_score(y[i],pi[i])-roc_auc_score(y[i],pb[i]))
    return dict(design=label,n_train=len(trd),n_test=len(ted),test_projects=len(u),events_test=int(y.sum()),auc_base=roc_auc_score(y,pb),auc_integ=roc_auc_score(y,pi),
                diff=roc_auc_score(y,pi)-roc_auc_score(y,pb),lo=np.percentile(dd,2.5),hi=np.percentile(dd,97.5))
rows=[compare(tr,te,"Out-of-time, all test rows (original)"),
      compare(tr,te[~known],"Out-of-time, unseen projects only"),
      compare(tr,te[known],"Out-of-time, previously seen projects only"),
      compare(tr,te[te.interval==1],"Consecutive releases only"),
      compare(tr,te,"No missingness indicators",ind=False)]
cc=s.dropna(subset=integ); rows.append(compare(cc[cc.split=="train"],cc[cc.split=="test"],"Complete cases"))
# project-disjoint random split of projects (grouped), repeated 200 times, pooled across time
rng=np.random.default_rng(SEED); keys=s.key.unique(); diffs=[]
for r_ in range(200):
    tk=set(rng.choice(keys,int(0.6*len(keys)),replace=False)); a=s[s.key.isin(tk)]; b=s[~s.key.isin(tk)]
    if b.y.sum()<5: continue
    diffs.append(roc_auc_score(b.y,fit(a,b,integ))-roc_auc_score(b.y,fit(a,b,base)))
rows.append(dict(design="Project-disjoint grouped split (200 repeats, 60/40)",diff=float(np.mean(diffs)),lo=float(np.percentile(diffs,2.5)),hi=float(np.percentile(diffs,97.5)),n_test=None))
uk=pd.DataFrame(rows); print(uk.round(3).to_string())
uk.to_csv("results/revision/UK Transportability Designs.csv",index=False)
print(s.groupby("release_year").agg(n=("y","size"),y=("y","mean"),three=("three_point_now","mean")).round(3).to_string())

# %% Cell 36
la=pd.read_csv(R+"/results/response timing/Landmark Associations.csv"); print(la.round(3).to_string())
sl=pd.read_csv(R+"/results/strict/Strict Landmark Associations.csv")
mde=[]
for lab,(o,l,h) in {"P2 protocol":(0.95,0.65,1.38),"P2 strict":tuple(sl.iloc[1][["odds_ratio","or_lo","or_hi"]]),"P3 protocol":(1.02,0.75,1.40),"P3 strict":tuple(sl[sl.analysis.str.startswith("H3")].iloc[0][["odds_ratio","or_lo","or_hi"]]),
                    "Severe strict":tuple(sl[sl.analysis.str.startswith("Severe: Adjusted")].iloc[0][["odds_ratio","or_lo","or_hi"]])}.items():
    se=(np.log(h)-np.log(l))/(2*1.96); mde.append(dict(test=lab,OR=o,lo=l,hi=h,se_logOR=se,MDE_OR_low=np.exp(-2.8016*se),MDE_OR_high=np.exp(2.8016*se)))
mde=pd.DataFrame(mde); mde.to_csv(OUT/"MDE Association Tests.csv",index=False); print(mde.round(3))
# P2 base outcome rate for translation: unexposed rate 0.271; OR 0.60 implies
p0=0.271; 
for orr in [mde.iloc[1].MDE_OR_low]: print("risk under OR",orr, orr*p0/(1-p0+orr*p0))
print(json.load(open(R+"/results/strict/Severe Warning Diagnostics.json")))

# %% Cell 37
exec(open("Project Intelligence/revision R1/code/figures/fig1.py").read())
plt.close("all")

# %% Cell 38
exec(open("Project Intelligence/revision R1/code/figures/fig2.py").read()); plt.close("all")

# %% Cell 39
exec(open("Project Intelligence/revision R1/code/figures/fig3.py").read()); plt.close("all")

# %% Cell 40
s=open("Project Intelligence/revision R1/code/figures/fig3.py").read()
s=s.replace("ax.add_patch(plt.Rectangle((lx, y2 - 3.2), 2.6, 1.8","ax.add_patch(plt.Rectangle((lx, y2 - 0.6), 2.6, 1.8").replace('t(lx + 3.4, y2 - 2.3, "stages','t(lx + 3.4, y2 + 0.3, "stages')
s=s.replace('t(1.5, 4.0, "Core and domains','t(1.5, 1.2, "Core and domains')
open("Project Intelligence/revision R1/code/figures/fig3.py","w").write(s); exec(s); plt.close("all")

# %% Cell 41
import gzip, json, glob, re, os, pandas as pd, numpy as np
R="Project Intelligence"; C="cache/"
ev=pd.read_csv(R+"/datasets/interim/Response Events.csv",dtype={"doc_id":str})
print(len(ev), ev.pp_kind.value_counts().to_dict(), ev.title.value_counts().head(8).to_dict())
want=set(ev.doc_id)
docs={}
for f in sorted(glob.glob(R+"/datasets/raw/World Bank Document Text/Full/*.jsonl.gz")):
    with gzip.open(f,'rt') as fh:
        for l in fh:
            d=json.loads(l)
            if str(d['doc_id']) in want: docs[str(d['doc_id'])]=d
print("found",len(docs))
pd.to_pickle(docs,C+"pp_docs.pkl")
ev["year"]=pd.to_datetime(ev.event_date).dt.year
# sample texts by era
for yr in [2012,2017,2022]:
    sub=ev[(ev.year==yr)&(ev.pp_kind=="restructuring")&ev.doc_id.isin(docs)].head(1)
    for did in sub.doc_id:
        t=re.sub(r'[ \t]{2,}',' ',docs[did]['excerpt']); print("=====",yr,did,docs[did]['text_chars'],len(t)); print(t[:3500])

# %% Cell 42
import gzip, json, re, pandas as pd, numpy as np
R="Project Intelligence"; C="cache/"
docs=pd.read_pickle(C+"pp_docs.pkl")
ev=pd.read_csv(R+"/datasets/interim/Response Events.csv",dtype={"doc_id":str}); ev["year"]=pd.to_datetime(ev.event_date).dt.year
marks={"summary_changes":r"SUMMARY OF CHANGES","chg_tbl_closing":r"Change in Loan Closing Date","changed_notchanged":r"Changed\s+Not Changed|Not Changed",
 "proposed_closing_field":r"Proposed Closing Date \[if applicable\]","rev_pdo_field":r"7b\. Revised Project Development Objectives","ops_pdo":r"OPS_TABLE_PDO_CURRENTPDO",
 "pdo_unchanged":r"(PDO|development objective)s?\s+(will\s+)?remains?\s+unchanged|no change (to|in) the (PDO|project development objective)","proposed_new_pdo":r"Proposed New PDO|Revised PDO|New PDO",
 "desc_changes":r"DESCRIPTION OF PROPOSED CHANGES","extension_req":r"extend(ing|ed)?\s+the\s+(loan\s+|credit\s+|grant\s+)?closing date"}
r=ev[ev.pp_kind=="restructuring"].copy()
r["txt"]=r.doc_id.map(lambda d:docs[d]['excerpt'] if d in docs else "")
for k,p in marks.items(): r[k]=r.txt.str.contains(p,flags=re.I,regex=True)
r["era"]=pd.cut(r.year,[0,2015,2017,2030],labels=["to 2015","2016-17","2018+"])
print(r.groupby("era")[list(marks)].mean().round(2).T)
print(r.groupby("era").size())
# show a summary of changes block
ex=r[r.summary_changes].txt.iloc[5]; i=ex.upper().find("SUMMARY OF CHANGES"); print(re.sub(r'[ \t]{2,}',' ',ex[i:i+2500]))

# %% Cell 43
ex=r[r.summary_changes].txt.iloc[5]; i=ex.upper().find("SUMMARY OF CHANGES")
for line in ex[i:i+1200].split("\n")[:12]: print(repr(line))
# do other docs show tick column variation?
cnt=0
for t in r[r.summary_changes].txt.head(400):
    j=t.upper().find("SUMMARY OF CHANGES"); blk=t[j:j+2500]
    for line in blk.split("\n"):
        if "Closing Date" in line and "✔" in line:
            pos=line.index("✔")-len(line.split("✔")[0].rstrip()) ; cnt+=1
            if cnt<25: print(repr(line))
            break

# %% Cell 44
for t in r[(r.era=="2016-17")&r.chg_tbl_closing].txt.head(3):
    j=t.find("Change in Loan Closing Date"); 
    for line in t[max(0,j-1500):j+400].split("\n")[-30:]: print(repr(line[:160]))
    print("--------")

# %% Cell 45
import sys, importlib; sys.path.insert(0,"Project Intelligence/revision R1/code"); import classify_restructuring as cr; importlib.reload(cr)
rows=[]
for _,e in r.iterrows():
    lab,src,loc,evid=cr.classify(e.txt)
    d={"doc_id":e.doc_id,"project_id":e.project_id,"event_date":e.event_date,"year":e.year}
    for t in ["closing","pdo","results","components"]:
        d["new_"+t]=lab.get(t); d["src_"+t]=src.get(t); d["loc_"+t]=loc.get(t)
        d["ev_"+t]=(evid.get(t,(None,[]))[0] or "")
        d["filt_"+t]="; ".join(",".join(f) for _,f in evid.get(t,(None,[]))[1])
    rows.append(d)
cl=pd.DataFrame(rows)
for c in ["chg_closing_date","chg_pdo","chg_results","chg_components"]:
    cl[c]=r[c].map({True:True,False:False,"True":True,"False":False}).fillna(False).astype(bool).values
cl["era"]=r.era.values
for t in ["closing","pdo","results","components"]:
    print(t, cl["src_"+t].value_counts(dropna=False).to_dict(), "positive share", round(cl["new_"+t].mean(),3))
print(pd.crosstab(cl.chg_pdo,cl.new_pdo)); print(pd.crosstab(cl.chg_closing_date,cl.new_closing))
cl.to_csv("results/revision/Restructuring Classification Improved.csv.gz",index=False)

# %% Cell 46
nd=pd.read_csv(C+"isr_narratives.csv.gz",dtype={"doc_id":str},usecols=["doc_id","pdo_changed"])
pan=pd.read_csv(R+"/datasets/interim/ISR Panel.csv.gz",dtype={"doc_id":str},parse_dates=["report_date"],low_memory=False)
P=pan.merge(nd,on="doc_id",how="left"); P["rev_close"]=pd.to_datetime(P.revised_closing_date,errors="coerce")
Pb=P[["project_id","report_date","rev_close","pdo_changed"]].dropna(subset=["report_date"]).sort_values("report_date")
def isr_ref(df):
    rb=df[["doc_id","project_id","event_date"]].copy(); rb["event_date"]=pd.to_datetime(rb.event_date); rb=rb.sort_values("event_date")
    b=pd.merge_asof(rb,Pb.rename(columns={"report_date":"event_date"}),on="event_date",by="project_id",direction="backward")
    a=pd.merge_asof(rb,Pb.rename(columns={"report_date":"event_date"}),on="event_date",by="project_id",direction="forward",tolerance=pd.Timedelta(days=270))
    out=rb[["doc_id"]].copy(); out["close_b"]=b.rev_close.values; out["close_a"]=a.rev_close.values; out["pdo_b"]=b.pdo_changed.values; out["pdo_a"]=a.pdo_changed.values
    out["ref_ext"]=np.where(out.close_b.notna()&out.close_a.notna(),((out.close_a-out.close_b).dt.days>30).astype(float),np.nan)
    out["ref_pdo"]=np.where(out.pdo_b.notna()&out.pdo_a.notna(),((out.pdo_b=="No")&(out.pdo_a=="Yes")).astype(float),np.nan)
    return out.drop_duplicates("doc_id")
ref=isr_ref(cl); V=cl.merge(ref,on="doc_id",how="left")
def agree(p,rf):
    p=np.asarray(p).astype(int); rf=np.asarray(rf).astype(int); n=len(p)
    tp=((p==1)&(rf==1)).sum(); fp=((p==1)&(rf==0)).sum(); fn=((p==0)&(rf==1)).sum(); tn=((p==0)&(rf==0)).sum()
    po=(tp+tn)/n; pe=((tp+fp)*(tp+fn)+(fn+tn)*(fp+tn))/n**2
    return dict(n=n,tp=tp,fp=fp,fn=fn,tn=tn,agree=round(po,3),prec=round(tp/max(tp+fp,1),3),rec=round(tp/max(tp+fn,1),3),kappa=round((po-pe)/(1-pe),3))
for t,refc,old in [("closing","ref_ext","chg_closing_date"),("pdo","ref_pdo","chg_pdo")]:
    d=V[V[refc].notna()&V["new_"+t].notna()]
    print(t,"OLD",agree(d[old],d[refc])); print(t,"NEW",agree(d["new_"+t],d[refc]))
    for s,g in d.groupby("src_"+t): print("   ",s,agree(g["new_"+t],g[refc]))

# %% Cell 47
d=V[(V.src_pdo=="contextual rule")&(V.new_pdo==True)&(V.ref_pdo==0)]
for s in d.ev_pdo.sample(12,random_state=1): print("-",s[:260])
print("======= TP")
d=V[(V.src_pdo=="contextual rule")&(V.new_pdo==True)&(V.ref_pdo==1)]
for s in d.ev_pdo.sample(6,random_state=1): print("+",s[:260])

# %% Cell 48
importlib.reload(cr)
rows=[]
for _,e in r.iterrows():
    lab,src,loc,evid=cr.classify(e.txt)
    d={"doc_id":e.doc_id,"project_id":e.project_id,"event_date":e.event_date,"year":e.year}
    for t in ["closing","pdo","results","components"]:
        d["new_"+t]=lab.get(t); d["src_"+t]=src.get(t); d["loc_"+t]=loc.get(t)
        d["ev_"+t]=(evid.get(t,(None,[]))[0] or ""); d["filt_"+t]="; ".join(",".join(f) for _,f in evid.get(t,(None,[]))[1])
        d["filtsent_"+t]=" | ".join(s for s,_ in evid.get(t,(None,[]))[1])
    rows.append(d)
cl=pd.DataFrame(rows)
for c in ["chg_closing_date","chg_pdo","chg_results","chg_components"]:
    cl[c]=r[c].map({True:True,False:False,"True":True,"False":False}).fillna(False).astype(bool).values
cl["era"]=r.era.astype(str).values; cl["level"]=r.level.values
V=cl.merge(ref,on="doc_id",how="left")
val=[]
for t,refc,old in [("closing","ref_ext","chg_closing_date"),("pdo","ref_pdo","chg_pdo")]:
    d=V[V[refc].notna()&V["new_"+t].notna()]
    for lab,g,col in [("keyword (original)",d,old),("improved, all",d,"new_"+t)]+[("improved, "+s,g2,"new_"+t) for s,g2 in d.groupby("src_"+t)]:
        a=agree(g[col],g[refc]); 
        # project-cluster bootstrap CI for kappa
        pid=g.project_id.values; u=np.unique(pid); idx={p:np.where(pid==p)[0] for p in u}; rng=np.random.default_rng(20261129); ks=[];pr=[];rc=[]
        pv=g[col].astype(int).values; rv=g[refc].astype(int).values
        for _ in range(500):
            s_=np.concatenate([idx[p] for p in rng.choice(u,len(u))]); b=agree(pv[s_],rv[s_]); ks.append(b["kappa"]); pr.append(b["prec"]); rc.append(b["rec"])
        val.append(dict(category=t,classifier=lab,**{k:(int(v) if k in("n","tp","fp","fn","tn") else float(v)) for k,v in a.items()},
                        kappa_lo=np.percentile(ks,2.5),kappa_hi=np.percentile(ks,97.5),prec_lo=np.percentile(pr,2.5),prec_hi=np.percentile(pr,97.5),rec_lo=np.percentile(rc,2.5),rec_hi=np.percentile(rc,97.5)))
val=pd.DataFrame(val); val.to_csv("results/revision/Restructuring Classification Cross Source Validation Improved.csv",index=False)
print(val[["category","classifier","n","prec","rec","kappa","kappa_lo","kappa_hi"]].round(3).to_string())
for t in ["closing","pdo","results","components"]: print(t,cl["src_"+t].value_counts().to_dict(),round(cl["new_"+t].mean(),3))
cl.to_csv("results/revision/Restructuring Classification Improved.csv.gz",index=False)

# %% Cell 49
import numpy as np, pandas as pd, sys, json
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
R="Project Intelligence"; SEED=20261129
s=pd.read_csv(R+"/datasets/processed/UK Harmonised Panel.csv")
tr,te=s[s.split=="train"],s[s.split=="test"]
print("train outcome release years",tr.next_year.value_counts().sort_index().to_dict())
print("test release years",te.release_year.value_counts().sort_index().to_dict(),"test outcome years",te.next_year.value_counts().sort_index().to_dict())
late=tr[tr.next_year>=2021]; print("training rows whose outcome release is after the first test release (2020):",len(late),"; equal to 2020:",int((tr.next_year==2020).sum()))
# linkage checks
sys.path.insert(0,R+"/code/pipeline"); import piuk
d,audit=piuk.load(); d["key"]=d.project_name.map(piuk.norm_name)
dup=d.groupby(["key","release_year"]).size(); print("name-release collisions (rows sharing a normalised name in one release):",int((dup>1).sum()),"of",len(dup))
d["dept"]=d["department"].fillna("").str.strip().str.lower().map(piuk.DEPT).fillna(d["department"].astype(str).str.upper())
md=d.groupby("key").dept.nunique(); print("keys spanning >1 department:",int((md>1).sum()),"of",len(md))
print("releases in raw files:",sorted(d.release_year.dropna().unique().astype(int)))
base=["dca_now","dca_red_now"]; integ=base+["fy_variance","wlc_change","slip_months"]
def fitp(a,b,cols,ind=True):
    m=Pipeline([("imp",SimpleImputer(strategy="median",add_indicator=ind)),("sc",StandardScaler()),("lr",LogisticRegression(C=1.0,max_iter=2000))]).fit(a[cols],a.y); return m.predict_proba(b[cols])[:,1]
def boot(df,pb,pi,B=2000):
    y=df.y.values; keys=df.key.values; u=np.unique(keys); idx={k:np.where(keys==k)[0] for k in u}; rng=np.random.default_rng(SEED); dd=[]
    for _ in range(B):
        i=np.concatenate([idx[k] for k in rng.choice(u,len(u))])
        if y[i].sum() in (0,len(i)): continue
        dd.append(roc_auc_score(y[i],pi[i])-roc_auc_score(y[i],pb[i]))
    return np.percentile(dd,[2.5,97.5])
rows=[]
for label,embargo,ind in [("Rolling origin, outcome published before test release",1,True),("Rolling origin, outcome published by test release",0,True),
                          ("Rolling origin, embargo, no missingness indicators",1,False)]:
    parts=[]
    for Y in [2020,2021,2022,2023,2024]:
        a=s[(s.release_year<Y)&(s.next_year<=Y-embargo)]; b=s[s.release_year==Y]
        if b.y.sum()<3 or b.y.nunique()<2: continue
        parts.append(b.assign(pb=fitp(a,b,base,ind),pi=fitp(a,b,integ,ind),ntrain=len(a)))
    allp=pd.concat(parts)
    lo,hi=boot(allp,allp.pb.values,allp.pi.values)
    rows.append(dict(design=label,test_rows=len(allp),test_projects=allp.key.nunique(),events=int(allp.y.sum()),
                     auc_base=roc_auc_score(allp.y,allp.pb),auc_integ=roc_auc_score(allp.y,allp.pi),diff=roc_auc_score(allp.y,allp.pi)-roc_auc_score(allp.y,allp.pb),lo=lo,hi=hi,
                     train_rows_by_fold=str(allp.groupby("release_year").ntrain.first().to_dict())))
# original split with embargo: train rows with outcome published by 2020 only
a=tr[tr.next_year<=2019]; pb,pi=fitp(a,te,base),fitp(a,te,integ); lo,hi=boot(te,pb,pi)
rows.append(dict(design="Original split, training outcomes published before 2020",test_rows=len(te),test_projects=te.key.nunique(),events=int(te.y.sum()),auc_base=roc_auc_score(te.y,pb),auc_integ=roc_auc_score(te.y,pi),diff=roc_auc_score(te.y,pi)-roc_auc_score(te.y,pb),lo=lo,hi=hi,train_rows_by_fold=str(len(a))))
uk=pd.DataFrame(rows); print(uk.round(3).to_string())
uk.to_csv("results/revision/UK Strict Temporal Evaluation.csv",index=False)
json.dump({"training rows with outcome release after 2020":int(len(late)),"training rows with outcome release 2020":int((tr.next_year==2020).sum()),"training rows":len(tr),
           "name-release collisions":int((dup>1).sum()),"keys spanning more than one department":int((md>1).sum()),"raw releases":[int(x) for x in sorted(d.release_year.dropna().unique())]},
          open("results/revision/UK Temporal Audit.json","w"),indent=1)

# %% Cell 50
import importlib.util, warnings; warnings.filterwarnings("ignore")
spec3=importlib.util.spec_from_file_location("srt",R+"/code/analysis/Run Strict Response Timing.py"); srt=importlib.util.module_from_spec(spec3); spec3.loader.exec_module(srt)
c1,pan_s,ev0,fin=srt.load()
for c in ["chg_closing_date","chg_pdo","chg_results","chg_components","chg_reallocation","chg_cancellation"]:
    ev0[c]=ev0[c].map({True:True,False:False,"True":True,"False":False}).fillna(False).astype(bool)
ev0["doc_id"]=ev0.doc_id.astype(str)
base=srt.build(c1,pan_s,ev0,fin)
lab=cl.set_index("doc_id")[["new_closing","new_pdo","new_results","new_components","src_closing","src_pdo"]]
rr=ev0[ev0.pp_kind=="restructuring"].merge(base[["project_id","warn_date","landmark"]],on="project_id")
win=rr[(rr.event_date>=rr.warn_date)&(rr.event_date<=rr.landmark)].join(lab,on="doc_id")
for c in ["new_closing","new_pdo","new_results","new_components"]: win[c]=win[c].fillna(False).astype(bool)
win["structured_pdo"]=win.src_pdo.isin(["tick table","checkbox table","data sheet"]); win["structured_closing"]=win.src_closing.isin(["tick table","checkbox table","data sheet"])
anyw=set(win.project_id)
def fitrow(label,exposed,comparator_excl=True,dsub=None):
    d=(dsub if dsub is not None else base).copy(); d["early_restructuring"]=d.project_id.isin(exposed).astype(int)
    if comparator_excl: d=d[(d.early_restructuring==1)|(~d.project_id.isin(anyw))]
    if d.early_restructuring.sum()<10: return dict(analysis=label,n=len(d),exposed=int(d.early_restructuring.sum()),note="too few exposed")
    m=srt.fit(d,"y1 ~ early_restructuring + "+srt.COV); o=srt.orrow(label,d,m); o["events_exposed"]=int(d[d.early_restructuring==1].y1.sum()); return o
rows=[]
objchg=win.new_pdo|win.new_results
specs=[("Improved: closing-date extension",win.new_closing),("Improved: development objective change",win.new_pdo),("Improved: results-framework change",win.new_results),
       ("Improved: component change",win.new_components),("Improved: objective-changing (PDO or results framework)",objchg),
       ("Improved: extension only",win.new_closing&~(win.new_pdo|win.new_results|win.new_components)),
       ("Structured fields only: extension",win.new_closing&win.structured_closing),("Structured fields only: development objective change",win.new_pdo&win.structured_pdo)]
for lab_,mask in specs: rows.append(fitrow(lab_,set(win[mask].project_id)))
rows.append(fitrow("Improved: other restructuring only",set(win.project_id)-set(win[objchg].project_id)))
allobj=set(rr.join(lab,on="doc_id").query("new_pdo==True or new_results==True").project_id)
d=base[~base.project_id.isin(allobj)].copy(); m=srt.fit(d,"y1 ~ early_restructuring + "+srt.COV); o=srt.orrow("Improved: excluding projects with any objective-changing restructuring",d,m); rows.append(o)
p2i=pd.DataFrame(rows)
from statsmodels.stats.multitest import multipletests
ok=p2i.p_value.notna(); p2i.loc[ok,"holm_p"]=multipletests(p2i.loc[ok,"p_value"],method="holm")[1]
print(p2i[["analysis","n","events","exposed","events_exposed","odds_ratio","or_lo","or_hi","p_value","holm_p"]].round(3).to_string())
p2i.to_csv("results/revision/P2 By Restructuring Type Improved.csv",index=False)

# %% Cell 51
vimp=pd.read_csv("results/revision/Restructuring Classification Cross Source Validation Improved.csv").set_index(["category","classifier"])
def ppv_npv(cat):
    g=vimp.loc[(cat,"improved, all")]; return g.tp/(g.tp+g.fp), g.tn/(g.tn+g.fn)
rng=np.random.default_rng(20261129); sim=[]
for cat,col,label in [("closing","new_closing","extension"),("pdo","new_pdo","development objective change")]:
    ppv,npv=ppv_npv(cat); ors=[]; nexp=[]
    for b in range(500):
        flag=win[col].values; u=rng.random(len(win))
        true=np.where(flag,u<ppv,u<(1-npv))
        exposed=set(win.project_id[true])
        d=base.copy(); d["early_restructuring"]=d.project_id.isin(exposed).astype(int)
        # comparator: projects without any early restructuring
        d=d[(d.early_restructuring==1)|(~d.project_id.isin(anyw))]
        if d.early_restructuring.sum()<5: continue
        try:
            m=srt.fit(d,"y1 ~ early_restructuring + "+srt.COV); ors.append(np.exp(m.params["early_restructuring"])); nexp.append(d.early_restructuring.sum())
        except Exception: pass
    ors=np.array(ors); ors=ors[np.isfinite(ors)&(ors<1e3)]
    sim.append(dict(type=label,ppv=ppv,npv=npv,simulations=len(ors),median_or=np.median(ors),p2_5=np.percentile(ors,2.5),p97_5=np.percentile(ors,97.5),share_below_1=(ors<1).mean(),median_exposed=np.median(nexp)))
sim=pd.DataFrame(sim); print(sim.round(3).to_string()); sim.to_csv("results/revision/P2 Misclassification Simulation.csv",index=False)
# document-level disagreement causes (keyword positive, improved negative and vice versa)
def causes(t,old):
    g=cl[cl[old]!=cl["new_"+t]].copy()
    def why(rw):
        if rw[old] and not rw["new_"+t]:
            if rw["src_"+t] in ("tick table","checkbox table","data sheet"): return "keyword matched a table heading or empty field; structured field records no change"
            f=rw["filt_"+t] or ""
            if "negated" in f: return "negated statement (no change)"
            if "historical" in f: return "historical reference to an earlier change"
            if "deferred" in f: return "proposed for a later restructuring"
            if "indicator-only" in f: return "indicator change without objective change"
            return "keyword phrase without a qualifying sentence (heading or list)"
        else:
            if rw["src_"+t] in ("tick table","checkbox table","data sheet"): return "structured field records a change missed by keywords"
            return "contextual sentence missed by keywords"
    g["cause"]=g.apply(why,axis=1); return g.cause.value_counts()
dc=pd.concat({ "closing":causes("closing","chg_closing_date"),"pdo":causes("pdo","chg_pdo")}).rename("documents").reset_index()
dc.columns=["category","cause","documents"]; print(dc.to_string()); dc.to_csv("results/revision/Restructuring Disagreement Causes.csv",index=False)

# %% Cell 52
import numpy as np, pandas as pd, re, importlib.util, json, warnings; warnings.filterwarnings("ignore")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.metrics import roc_auc_score
R="Project Intelligence"; C="cache/"
spec=importlib.util.spec_from_file_location("rpm",R+"/code/analysis/Run Prediction Models.py"); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
src=open(R+"/code/analysis/Run Strict Analyses.py").read(); rsa=type(pm)("rsa"); rsa.__dict__["__file__"]=R+"/code/analysis/Run Strict Analyses.py"; exec(compile(src[:src.find('if __name__')],"rsa","exec"),rsa.__dict__)
SEED=20261129
nd=pd.read_csv(C+"isr_narratives.csv.gz",dtype={"doc_id":str})
pan=pd.read_csv(R+"/datasets/interim/ISR Panel.csv.gz",usecols=["doc_id","project_id","report_date"],parse_dates=["report_date"],dtype={"doc_id":str}).merge(nd[["doc_id","narr"]],on="doc_id",how="left")
RAT=re.compile(r"\b(highly\s+|moderately\s+)?(un)?satisfactory\b|\b(substantial|high|moderate|low)\s+risk\b|\brisk\s+(rating|is)\s+\w+",re.I)
pan["narr_m"]=pan.narr.fillna("").map(lambda t:RAT.sub(" ratingword ",t))
def texts(F):
    p=pan.merge(F[["project_id","decision_date"]],on="project_id"); p=p[p.report_date<=p.decision_date].sort_values(["project_id","report_date"])
    return F.project_id.map(p.groupby("project_id").narr_m.apply(" ".join)).fillna("")
def nmodel():
    return GridSearchCV(Pipeline([("tf",TfidfVectorizer(ngram_range=(1,2),min_df=5,max_df=0.9,sublinear_tf=True,max_features=20000,stop_words="english")),("lr",LogisticRegression(max_iter=5000))]),
                        {"lr__C":[0.1,0.3,1,3]},cv=StratifiedKFold(5,shuffle=True,random_state=SEED),scoring="neg_log_loss")
lg=lambda p:np.log(np.clip(p,1e-6,1-1e-6)/(1-np.clip(p,1e-6,1-1e-6)))
def fy(d): return d.year+(d.month>=7)
out={}
for dp in ["D1","D2"]:
    F=rsa.load(dp,"strict"); F=F[F.y1.notna()].reset_index(drop=True); F["txt"]=texts(F); F["dfy"]=F.decision_date.map(fy)
    parts=[]
    for Y in sorted(F.dfy.unique()):
        start=pd.Timestamp(year=int(Y)-1,month=7,day=1)
        tr=F[(F.eval_fy_first<=Y-1)&(F.decision_date<start)].reset_index(drop=True); te=F[F.dfy==Y].reset_index(drop=True)
        if tr.y1.sum()<80 or te.y1.sum()<1 or len(te)<10: continue
        ytr=tr.y1.astype(int).values; g=nmodel().fit(tr.txt,ytr); best=g.best_estimator_
        tr["nscore"]=lg(cross_val_predict(Pipeline(best.steps),tr.txt,ytr,cv=StratifiedKFold(5,shuffle=True,random_state=SEED),method="predict_proba")[:,1]); te["nscore"]=lg(best.predict_proba(te.txt)[:,1])
        o=te[["project_id","y1"]].copy(); o["N1"]=best.predict_proba(te.txt)[:,1]
        for nm,bs in [("B2","B2"),("I","I"),("N2","B2"),("N3","I")]:
            num,cat=rsa.STRICT[bs]; num=num+(["nscore"] if nm.startswith("N") else []); m,_=pm.fit_logit(tr,ytr,num,cat); o[nm]=m.predict_proba(te)[:,1]
        o["fold"]=Y; parts.append(o)
    allp=pd.concat(parts); out[dp]=allp
    y=allp.y1.astype(int).values; print(dp,len(allp),y.sum(),{k:round(roc_auc_score(y,allp[k]),3) for k in ["N1","N2","N3","B2","I"]},flush=True)
pd.concat([d.assign(dp=k) for k,d in out.items()]).to_csv(C+"narrative_rolling_preds.csv.gz",index=False)

# %% Cell 53
rng=np.random.default_rng(20261129)
V["kw_closing"]=V.chg_closing_date; V["kw_pdo"]=V.chg_pdo
def strata(t,refc,kw):
    s=np.select([V[refc].isna(), V[kw]!=V["new_"+t], (V["new_"+t]==True)&(V[refc]==1),(V["new_"+t]==False)&(V[refc]==0),(V["new_"+t]==True)&(V[refc]==0),(V["new_"+t]==False)&(V[refc]==1)],
                ["E: no ISR reference available","F: keyword and improved rule disagree","A: both positive","B: both negative","C: rule positive, ISR negative","D: rule negative, ISR positive"],"other")
    return pd.Series(s,index=V.index)
V["stratum_closing"]=strata("closing","ref_ext","kw_closing"); V["stratum_pdo"]=strata("pdo","ref_pdo","kw_pdo")
pick=[]
frame=[]
for cat in ["closing","pdo"]:
    for st,g in V.groupby("stratum_"+cat):
        k=min(30,len(g)); idx=rng.choice(g.index.values,k,replace=False); pick+=list(idx)
        frame.append(dict(category=cat,stratum=st,population=len(g),sampled=k,fraction=k/len(g)))
frame=pd.DataFrame(frame); print(frame.to_string())
S=V.loc[sorted(set(pick))].copy(); S=S.sample(frac=1,random_state=20261129).reset_index(drop=True)
S["sample_id"]=["R%03d"%(i+1) for i in range(len(S))]
print(len(S), S.era.value_counts().to_dict())
KW=re.compile(r"closing date|development objective|\bPDO\b|results framework|\bcomponents?\b",re.I)
def extracts(did):
    t=docs[did]['excerpt']; offs=[(m.start(),int(m.group(1))) for m in re.finditer(r"\[\[offset (\d+)\]\]",t)]
    def full_off(p):
        base=0;start=0
        for a,o in offs:
            if a<=p: base,start=o,a+len("[[offset %d]]"%o)
        return base+(p-start) if p>=start else p
    out=[]
    for m in re.finditer(r"[^\n]*(Changed\s+Not Changed|Yes\s*\[\s*X?\s*\]\s*No\s*\[\s*X?\s*\]|Proposed Closing Date \[if applicable\][^\n]*|7b\. Revised Project Development Objectives[^\n]*)[^\n]*",t):
        seg=t[m.start():m.start()+400] if "7b." in m.group(0) else m.group(0)
        out.append(("Structured field", re.sub(r"\s+"," ",seg).strip()[:400], m.start()))
    for m in re.finditer(r"[^\n]*✔[^\n]*",t):
        if re.search(r"closing|development objective|results framework|components",m.group(0),re.I): out.append(("Change table row",re.sub(r"\s{3,}","   |   ",m.group(0).strip())[:200],m.start()))
    n=0; pos=0; flat=t
    for sm in re.finditer(r"[^.!?]{20,400}[.!?]",flat):
        s_=sm.group(0)
        if KW.search(s_) and "✔" not in s_ and not re.search(r"Yes\s*\[",s_):
            out.append(("Narrative sentence",re.sub(r"\s+"," ",s_).strip()[:400],sm.start())); n+=1
            if n>=5: break
    out=sorted(out,key=lambda x:x[2])[:12]
    txt="\n".join(f"[{k} @ char {full_off(p)}] {s}" for k,s,p in out)
    return txt, "; ".join(sorted(set(k for k,_,_ in out)))
ex=[extracts(d) for d in S.doc_id]; S["extracts"]=[e[0] for e in ex]; S["extract_types"]=[e[1] for e in ex]
S["url"]=S.doc_id.map(lambda d:docs[d].get('txturl',''))
S["text_chars"]=S.doc_id.map(lambda d:docs[d].get('text_chars'))
S.to_pickle(C+"validation_sample.pkl"); frame.to_csv("results/revision/Validation Sampling Frame.csv",index=False)
print(S.extracts.str.len().describe()); print(S.extracts.iloc[0][:1500])

# %% Cell 54
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
wb=Workbook(); F="Arial"
H=Font(name=F,bold=True,color="FFFFFF"); HF=PatternFill("solid",fgColor="3E6A8A"); B=Font(name=F); BB=Font(name=F,bold=True)
Y=PatternFill("solid",fgColor="FFF2CC"); thin=Side(style="thin",color="BFBFBF"); BD=Border(top=thin,bottom=thin,left=thin,right=thin)
WR=Alignment(wrap_text=True,vertical="top")
def header(ws,cols,widths):
    for j,(c,w_) in enumerate(zip(cols,widths),1):
        x=ws.cell(1,j,c); x.font=H; x.fill=HF; x.alignment=WR; x.border=BD; ws.column_dimensions[get_column_letter(j)].width=w_
    ws.freeze_panes="A2"
# 1 Instructions
ws=wb.active; ws.title="Instructions"
lines=[("Restructuring classification validation workbook",True),("Project Intelligence as a Strategic Organisational Capability, revision R1",False),("",False),
("Purpose",True),("This workbook supports blinded manual validation of the automated classification of World Bank restructuring documents. It has not yet been coded. No human validation result is reported in the manuscript until both coders have completed it.",False),("",False),
("Who codes",True),("Two coders with knowledge of World Bank operations work independently. Coder A uses sheet 'Coder A' and Coder B uses sheet 'Coder B'. Coders do not confer until both sheets are complete.",False),("",False),
("What to do for each row",True),("1. Open the document from the link in column F. The extracts in column G are aids taken from the archived text excerpt; they are not complete and may omit the relevant passage.",False),
("2. Read the section that describes the changes made by this restructuring (for example 'Summary of Changes', 'Description of Proposed Changes' or the data sheet).",False),
("3. Code each change type in the yellow cells using the drop-down list: Yes, No or Unclear. Apply the definitions on sheet 'Coding Definitions'.",False),
("4. Record where the evidence is (section name or page) and your confidence (1 low, 2 medium, 3 high). Add a note for any Unclear code.",False),
("5. Do not open sheet 'Answer Key' until both coders have finished. It holds the automated labels and the sampling strata.",False),("",False),
("Adjudication",True),("After independent coding, the two coders or a third author resolve disagreements on sheet 'Adjudication' and enter the final code. Sheet 'Agreement Summary' then computes inter-coder agreement, Cohen's kappa and the accuracy of each automated classifier against the adjudicated codes.",False),("",False),
("Cells to edit",True),("Only the yellow cells on 'Coder A', 'Coder B' and the final-code columns on 'Adjudication'. All other cells are fixed or calculated.",False),("",False),
("Example of a completed row (illustrative format only)",True),
("Closing-date extension: Yes | Development objective change: No | Results framework change: Yes | Component change: No | Evidence location: Summary of Changes table, p. 4 | Confidence: 3 | Note: closing date extended from 30 June 2021 to 31 December 2022",False),("",False),
("Sample design",True),("355 documents drawn with seed 20261129 from 9,351 disclosed restructurings, stratified by agreement between the improved automated rule and independent ISR fields for closing-date extensions and development objective changes (sheet 'Sampling Frame'). Strata with disagreements and rare categories are oversampled, so unweighted accuracy figures from this sample do not describe the population without sampling weights; weights are 1 / sampling fraction.",False),
("Estimated workload",True),("About 5 to 8 minutes per document, or 30 to 45 hours per coder.",False)]
for i,(t,b) in enumerate(lines,1):
    c=ws.cell(i,1,t); c.font=Font(name=F,bold=b,size=13 if i==1 else 10); c.alignment=Alignment(wrap_text=True,vertical="top")
ws.column_dimensions["A"].width=130
# 2 Definitions
wd=wb.create_sheet("Coding Definitions")
header(wd,["Change type","Code Yes when","Code No when","Code Unclear when","Decision rules"],[24,55,55,35,60])
defs=[("Closing-date extension","This restructuring moves the closing date of at least one loan, credit or grant of the project to a later date.","The closing date is unchanged by this restructuring, including where the document mentions an earlier extension, quotes the current or revised closing date without changing it, or lists 'Change in Loan Closing Date(s)' as a heading marked Not Changed.","The document is incomplete or contradicts itself.","An extension proposed in this paper counts as a change because the paper is the approval package. Earlier extensions are history and do not count. An extension of only one financing counts."),
("Development objective change","The wording of the project development objective (PDO) is revised by this restructuring, including adding, dropping or reformulating an objective.","The PDO statement is unchanged, even if PDO indicators, targets, components or the results framework change; or the document states that the PDO remains unchanged; or the change is deferred to a later restructuring.","The text says objectives are 'clarified' without giving new wording.","Changes to PDO indicators alone are not objective changes. A revised PDO quoted from an earlier restructuring is history."),
("Results framework change","This restructuring adds, drops or revises indicators, baselines or targets in the results framework.","The results framework is unchanged or the change is only to reporting dates.","Unclear whether indicators are actually revised.","Record target reductions in the note column, because they can change the evaluation benchmark."),
("Component change","This restructuring adds, drops, merges or redefines a component or changes component costs.","Components and their costs are unchanged; reallocation between disbursement categories alone is not a component change.","Unclear from the document.","Reallocation of funds between categories is coded No unless component scope or cost changes.")]
for i,row in enumerate(defs,2):
    for j,v in enumerate(row,1): c=wd.cell(i,j,v); c.font=B; c.alignment=WR; c.border=BD
# 3/4 coder sheets
cols=["Sample ID","Document ID","Project ID","Disclosure date","Document type","Document link","Source extracts (aids only; location given as character offset in the full text)","Closing-date extension","Development objective change","Results framework change","Component change","Evidence location","Confidence (1 to 3)","Notes"]
widths=[10,12,11,12,14,38,90,14,14,14,14,22,11,30]
dv_ync='"Yes,No,Unclear"'
for name in ["Coder A","Coder B"]:
    w_=wb.create_sheet(name); header(w_,cols,widths)
    dv=DataValidation(type="list",formula1=dv_ync,allow_blank=True); dv2=DataValidation(type="list",formula1='"1,2,3"',allow_blank=True); w_.add_data_validation(dv); w_.add_data_validation(dv2)
    for i,rw in enumerate(S.itertuples(),2):
        vals=[rw.sample_id,rw.doc_id,rw.project_id,str(rw.event_date)[:10],"Restructuring Paper",rw.url,rw.extracts]
        for j,v in enumerate(vals,1): c=w_.cell(i,j,v); c.font=B; c.alignment=WR; c.border=BD
        for j in range(8,15): c=w_.cell(i,j); c.fill=Y; c.border=BD; c.font=B; c.alignment=WR
        dv.add(f"H{i}:K{i}"); dv2.add(f"M{i}")
        w_.row_dimensions[i].height=150
n=len(S); last=n+1
# 5 Adjudication
wa=wb.create_sheet("Adjudication")
acol=["Sample ID","Closing A","Closing B","Closing agree","Closing final","PDO A","PDO B","PDO agree","PDO final","Results A","Results B","Results agree","Results final","Components A","Components B","Components agree","Components final"]
header(wa,acol,[10,10,10,11,11,10,10,11,11,10,10,11,11,12,12,12,12])
dvf=DataValidation(type="list",formula1=dv_ync,allow_blank=True); wa.add_data_validation(dvf)
for i in range(2,last+1):
    wa.cell(i,1,f"='Coder A'!A{i}")
    for k,src_col in enumerate(["H","I","J","K"]):
        c0=2+k*4
        wa.cell(i,c0,f"=IF('Coder A'!{src_col}{i}=\"\",\"\",'Coder A'!{src_col}{i})"); wa.cell(i,c0+1,f"=IF('Coder B'!{src_col}{i}=\"\",\"\",'Coder B'!{src_col}{i})")
        a_=get_column_letter(c0); b_=get_column_letter(c0+1)
        wa.cell(i,c0+2,f"=IF(OR({a_}{i}=\"\",{b_}{i}=\"\"),\"\",IF({a_}{i}={b_}{i},\"Agree\",\"Disagree\"))")
        fc=wa.cell(i,c0+3); fc.fill=Y; dvf.add(fc.coordinate)
    for j in range(1,18): wa.cell(i,j).font=B; wa.cell(i,j).border=BD
# 6 Answer key
wk=wb.create_sheet("Answer Key")
kcols=["Sample ID","Document ID","Era","Stratum (closing)","Stratum (PDO)","Keyword closing","Keyword PDO","Improved closing","Improved PDO","Improved results","Improved components","Evidence source closing","Evidence source PDO","ISR reference closing","ISR reference PDO","Sampling weight closing","Sampling weight PDO"]
header(wk,kcols,[10,12,9,34,34,10,10,10,10,10,10,18,18,12,12,12,12])
fr=frame.set_index(["category","stratum"]).fraction
yn=lambda v:"" if pd.isna(v) else ("Yes" if bool(v) else "No")
for i,rw in enumerate(S.itertuples(),2):
    vals=[rw.sample_id,rw.doc_id,rw.era,rw.stratum_closing,rw.stratum_pdo,yn(rw.kw_closing),yn(rw.kw_pdo),yn(rw.new_closing),yn(rw.new_pdo),yn(rw.new_results),yn(rw.new_components),
          rw.src_closing,rw.src_pdo,yn(rw.ref_ext),yn(rw.ref_pdo),round(1/fr[("closing",rw.stratum_closing)],2),round(1/fr[("pdo",rw.stratum_pdo)],2)]
    for j,v in enumerate(vals,1): c=wk.cell(i,j,v); c.font=B; c.border=BD
# 7 Sampling frame
wf=wb.create_sheet("Sampling Frame"); header(wf,["Category","Stratum","Population (restructuring documents)","Sampled","Sampling fraction"],[14,40,18,10,14])
for i,rw in enumerate(frame.itertuples(),2):
    for j,v in enumerate([rw.category,rw.stratum,rw.population,rw.sampled,rw.fraction],1): c=wf.cell(i,j,v); c.font=B; c.border=BD
    wf.cell(i,5).number_format="0.0%"
wf.cell(len(frame)+3,1,"Documents may fall in strata for both categories; 360 draws gave 355 unique documents. Seed 20261129. Strata compare the improved automated rule with structured ISR fields recorded after the restructuring (revised closing date; 'Has the PDO been changed' field).").font=B
# 8 Agreement summary with formulas
ws2=wb.create_sheet("Agreement Summary")
header(ws2,["Measure","Closing-date extension","Development objective change","Results framework change","Component change"],[46,20,20,20,20])
rowsdef=["Rows coded by both coders (Yes or No)","Coder agreement (Yes/No rows)","Both Yes","Both No","A Yes, B No","A No, B Yes","Observed agreement","Expected agreement","Cohen's kappa (coders)","Adjudicated rows (Yes or No)","Improved rule: true positives","Improved rule: false positives","Improved rule: false negatives","Improved rule: precision (unweighted)","Improved rule: recall (unweighted)"]
kmap={"Closing":("B","C","E","H"),"PDO":("F","G","I","I"),"Results":("J","K","M","J"),"Components":("N","O","Q","K")}
keycol={"Closing":"H","PDO":"I","Results":"J","Components":"K"}
for r_,lab in enumerate(rowsdef,2): ws2.cell(r_,1,lab).font=BB
for j,(cat,(a,b,f,_)) in enumerate(kmap.items(),2):
    A_=f"Adjudication!${a}$2:${a}${last}"; B_=f"Adjudication!${b}$2:${b}${last}"; F_=f"Adjudication!${f}$2:${f}${last}"; K_=f"'Answer Key'!${keycol[cat]}$2:${keycol[cat]}${last}"
    L=get_column_letter(j)
    f_=[f"=SUMPRODUCT(((({A_}=\"Yes\")+({A_}=\"No\"))>0)*((({B_}=\"Yes\")+({B_}=\"No\"))>0))",
        f"=SUMPRODUCT(({A_}={B_})*((({A_}=\"Yes\")+({A_}=\"No\"))>0))",
        f"=COUNTIFS({A_},\"Yes\",{B_},\"Yes\")",f"=COUNTIFS({A_},\"No\",{B_},\"No\")",f"=COUNTIFS({A_},\"Yes\",{B_},\"No\")",f"=COUNTIFS({A_},\"No\",{B_},\"Yes\")",
        f"=IF({L}2=0,\"\",{L}3/{L}2)",
        f"=IF({L}2=0,\"\",(({L}4+{L}6)*({L}4+{L}7)+({L}5+{L}7)*({L}5+{L}6))/{L}2^2)",
        f"=IF(OR({L}2=0,{L}9=1),\"\",({L}8-{L}9)/(1-{L}9))",
        f"=COUNTIF({F_},\"Yes\")+COUNTIF({F_},\"No\")",
        f"=COUNTIFS({F_},\"Yes\",{K_},\"Yes\")",f"=COUNTIFS({F_},\"No\",{K_},\"Yes\")",f"=COUNTIFS({F_},\"Yes\",{K_},\"No\")",
        f"=IF(({L}12+{L}13)=0,\"\",{L}12/({L}12+{L}13))",f"=IF(({L}12+{L}14)=0,\"\",{L}12/({L}12+{L}14))"]
    for r_,fx in enumerate(f_,2):
        c=ws2.cell(r_,j,fx); c.font=B; c.border=BD
        if r_ in (8,9,10,15,16): c.number_format="0.000"
ws2.cell(18,1,"Values stay blank until coding is entered. Unweighted precision and recall describe the oversampled sample; apply the weights on 'Answer Key' for population estimates.").font=Font(name=F,italic=True)
wb.properties.creator="Dr Imo Enang"; wb.properties.lastModifiedBy="Dr Imo Enang"; wb.properties.title="Restructuring Classification Validation Workbook"
out="results/revision/Project Intelligence R1 Restructuring Validation Workbook.xlsx"; wb.save(out); print("saved",n)

# %% Cell 55
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
S["extracts"]=S.extracts.map(lambda s:ILLEGAL_CHARACTERS_RE.sub(" ",s))
S.to_pickle(C+"validation_sample.pkl")
import types
code=open("/dev/null").read()

# %% Cell 56
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
wb=Workbook(); F="Arial"
H=Font(name=F,bold=True,color="FFFFFF"); HF=PatternFill("solid",fgColor="3E6A8A"); B=Font(name=F); BB=Font(name=F,bold=True)
Y=PatternFill("solid",fgColor="FFF2CC"); thin=Side(style="thin",color="BFBFBF"); BD=Border(top=thin,bottom=thin,left=thin,right=thin)
WR=Alignment(wrap_text=True,vertical="top")
def header(ws,cols,widths):
    for j,(c,w_) in enumerate(zip(cols,widths),1):
        x=ws.cell(1,j,c); x.font=H; x.fill=HF; x.alignment=WR; x.border=BD; ws.column_dimensions[get_column_letter(j)].width=w_
    ws.freeze_panes="A2"
ws=wb.active; ws.title="Instructions"
lines=[("Restructuring classification validation workbook",True),("Project Intelligence as a Strategic Organisational Capability, revision R1",False),("",False),
("Purpose",True),("This workbook supports blinded manual validation of the automated classification of World Bank restructuring documents. It has not yet been coded. No human validation result is reported in the manuscript until both coders have completed it.",False),("",False),
("Who codes",True),("Two coders with knowledge of World Bank operations work independently. Coder A uses sheet 'Coder A' and Coder B uses sheet 'Coder B'. Coders do not confer until both sheets are complete.",False),("",False),
("What to do for each row",True),("1. Open the document from the link in column F. The extracts in column G are aids taken from the archived text excerpt; they are not complete and may omit the relevant passage.",False),
("2. Read the section that describes the changes made by this restructuring (for example 'Summary of Changes', 'Description of Proposed Changes' or the data sheet).",False),
("3. Code each change type in the yellow cells using the drop-down list: Yes, No or Unclear. Apply the definitions on sheet 'Coding Definitions'.",False),
("4. Record where the evidence is (section name or page) and your confidence (1 low, 2 medium, 3 high). Add a note for any Unclear code.",False),
("5. Do not open sheet 'Answer Key' until both coders have finished. It holds the automated labels and the sampling strata.",False),("",False),
("Adjudication",True),("After independent coding, the two coders or a third author resolve disagreements on sheet 'Adjudication' and enter the final code. Sheet 'Agreement Summary' then computes inter-coder agreement, Cohen's kappa and the accuracy of the improved automated rule against the adjudicated codes.",False),("",False),
("Cells to edit",True),("Only the yellow cells on 'Coder A', 'Coder B' and the final-code columns on 'Adjudication'. All other cells are fixed or calculated.",False),("",False),
("Example of a completed row (illustrative format only)",True),
("Closing-date extension: Yes | Development objective change: No | Results framework change: Yes | Component change: No | Evidence location: Summary of Changes table, p. 4 | Confidence: 3 | Note: closing date extended from 30 June 2021 to 31 December 2022",False),("",False),
("Sample design",True),("355 documents drawn with seed 20261129 from 9,351 disclosed restructurings, stratified by agreement between the improved automated rule and structured ISR fields for closing-date extensions and development objective changes (sheet 'Sampling Frame'). Strata with disagreements and rare categories are oversampled, so unweighted accuracy figures from this sample do not describe the population; sampling weights (1 / sampling fraction) are on 'Answer Key'.",False),
("Estimated workload",True),("About 5 to 8 minutes per document, or 30 to 45 hours per coder.",False)]
for i,(t,b) in enumerate(lines,1):
    c=ws.cell(i,1,t); c.font=Font(name=F,bold=b,size=13 if i==1 else 10); c.alignment=Alignment(wrap_text=True,vertical="top")
ws.column_dimensions["A"].width=130
wd=wb.create_sheet("Coding Definitions")
header(wd,["Change type","Code Yes when","Code No when","Code Unclear when","Decision rules"],[24,55,55,35,60])
defs=[("Closing-date extension","This restructuring moves the closing date of at least one loan, credit or grant of the project to a later date.","The closing date is unchanged by this restructuring, including where the document mentions an earlier extension, quotes the current or revised closing date without changing it, or lists 'Change in Loan Closing Date(s)' as a heading marked Not Changed.","The document is incomplete or contradicts itself.","An extension proposed in this paper counts as a change because the paper is the approval package. Earlier extensions are history and do not count. An extension of only one financing counts."),
("Development objective change","The wording of the project development objective (PDO) is revised by this restructuring, including adding, dropping or reformulating an objective.","The PDO statement is unchanged, even if PDO indicators, targets, components or the results framework change; or the document states that the PDO remains unchanged; or the change is deferred to a later restructuring.","The text says objectives are 'clarified' without giving new wording.","Changes to PDO indicators alone are not objective changes. A revised PDO quoted from an earlier restructuring is history."),
("Results framework change","This restructuring adds, drops or revises indicators, baselines or targets in the results framework.","The results framework is unchanged or the change is only to reporting dates.","Unclear whether indicators are actually revised.","Record target reductions in the note column, because they can change the evaluation benchmark."),
("Component change","This restructuring adds, drops, merges or redefines a component or changes component costs.","Components and their costs are unchanged; reallocation between disbursement categories alone is not a component change.","Unclear from the document.","Reallocation of funds between categories is coded No unless component scope or cost changes.")]
for i,row in enumerate(defs,2):
    for j,v in enumerate(row,1): c=wd.cell(i,j,v); c.font=B; c.alignment=WR; c.border=BD
cols=["Sample ID","Document ID","Project ID","Disclosure date","Document type","Document link","Source extracts (aids only; location given as character offset in the full text)","Closing-date extension","Development objective change","Results framework change","Component change","Evidence location","Confidence (1 to 3)","Notes"]
widths=[10,12,11,12,14,38,90,14,14,14,14,22,11,30]
dv_ync='"Yes,No,Unclear"'
for name in ["Coder A","Coder B"]:
    w_=wb.create_sheet(name); header(w_,cols,widths)
    dv=DataValidation(type="list",formula1=dv_ync,allow_blank=True); dv2=DataValidation(type="list",formula1='"1,2,3"',allow_blank=True); w_.add_data_validation(dv); w_.add_data_validation(dv2)
    for i,rw in enumerate(S.itertuples(),2):
        vals=[rw.sample_id,rw.doc_id,rw.project_id,str(rw.event_date)[:10],"Restructuring Paper",rw.url,rw.extracts]
        for j,v in enumerate(vals,1): c=w_.cell(i,j,v); c.font=B; c.alignment=WR; c.border=BD
        for j in range(8,15): c=w_.cell(i,j); c.fill=Y; c.border=BD; c.font=B; c.alignment=WR
        dv.add(f"H{i}:K{i}"); dv2.add(f"M{i}")
        w_.row_dimensions[i].height=150
n=len(S); last=n+1
wa=wb.create_sheet("Adjudication")
acol=["Sample ID","Closing A","Closing B","Closing agree","Closing final","PDO A","PDO B","PDO agree","PDO final","Results A","Results B","Results agree","Results final","Components A","Components B","Components agree","Components final"]
header(wa,acol,[10,10,10,11,11,10,10,11,11,10,10,11,11,12,12,12,12])
dvf=DataValidation(type="list",formula1=dv_ync,allow_blank=True); wa.add_data_validation(dvf)
for i in range(2,last+1):
    wa.cell(i,1,f"='Coder A'!A{i}")
    for k,src_col in enumerate(["H","I","J","K"]):
        c0=2+k*4
        wa.cell(i,c0,f"=IF('Coder A'!{src_col}{i}=\"\",\"\",'Coder A'!{src_col}{i})"); wa.cell(i,c0+1,f"=IF('Coder B'!{src_col}{i}=\"\",\"\",'Coder B'!{src_col}{i})")
        a_=get_column_letter(c0); b_=get_column_letter(c0+1)
        wa.cell(i,c0+2,f"=IF(OR({a_}{i}=\"\",{b_}{i}=\"\"),\"\",IF({a_}{i}={b_}{i},\"Agree\",\"Disagree\"))")
        fc=wa.cell(i,c0+3); fc.fill=Y; dvf.add(fc.coordinate)
    for j in range(1,18): wa.cell(i,j).font=B; wa.cell(i,j).border=BD
wk=wb.create_sheet("Answer Key")
kcols=["Sample ID","Document ID","Era","Stratum (closing)","Stratum (PDO)","Keyword closing","Keyword PDO","Improved closing","Improved PDO","Improved results","Improved components","Evidence source closing","Evidence source PDO","ISR reference closing","ISR reference PDO","Sampling weight closing","Sampling weight PDO"]
header(wk,kcols,[10,12,9,34,34,10,10,10,10,10,10,18,18,12,12,12,12])
fr=frame.set_index(["category","stratum"]).fraction
yn=lambda v:"" if pd.isna(v) else ("Yes" if bool(v) else "No")
for i,rw in enumerate(S.itertuples(),2):
    vals=[rw.sample_id,rw.doc_id,rw.era,rw.stratum_closing,rw.stratum_pdo,yn(rw.kw_closing),yn(rw.kw_pdo),yn(rw.new_closing),yn(rw.new_pdo),yn(rw.new_results),yn(rw.new_components),
          rw.src_closing,rw.src_pdo,yn(rw.ref_ext),yn(rw.ref_pdo),round(1/fr[("closing",rw.stratum_closing)],2),round(1/fr[("pdo",rw.stratum_pdo)],2)]
    for j,v in enumerate(vals,1): c=wk.cell(i,j,v); c.font=B; c.border=BD
wf=wb.create_sheet("Sampling Frame"); header(wf,["Category","Stratum","Population (restructuring documents)","Sampled","Sampling fraction"],[14,40,18,10,14])
for i,rw in enumerate(frame.itertuples(),2):
    for j,v in enumerate([rw.category,rw.stratum,rw.population,rw.sampled,rw.fraction],1): c=wf.cell(i,j,v); c.font=B; c.border=BD
    wf.cell(i,5).number_format="0.0%"
wf.cell(len(frame)+3,1,"Documents may fall in strata for both categories; 360 draws gave 355 unique documents. Seed 20261129. Strata compare the improved automated rule with structured ISR fields recorded after the restructuring (revised closing date; field recording whether the PDO has changed).").font=B
ws2=wb.create_sheet("Agreement Summary")
header(ws2,["Measure","Closing-date extension","Development objective change","Results framework change","Component change"],[46,20,20,20,20])
rowsdef=["Rows coded by both coders (Yes or No)","Coder agreement (Yes/No rows)","Both Yes","Both No","A Yes, B No","A No, B Yes","Observed agreement","Expected agreement","Cohen's kappa (coders)","Adjudicated rows (Yes or No)","Improved rule: true positives","Improved rule: false positives","Improved rule: false negatives","Improved rule: precision (unweighted)","Improved rule: recall (unweighted)"]
kmap={"Closing":("B","C","E"),"PDO":("F","G","I"),"Results":("J","K","M"),"Components":("N","O","Q")}
keycol={"Closing":"H","PDO":"I","Results":"J","Components":"K"}
for r_,lab in enumerate(rowsdef,2): ws2.cell(r_,1,lab).font=BB
for j,(cat,(a,b,f)) in enumerate(kmap.items(),2):
    A_=f"Adjudication!${a}$2:${a}${last}"; B_=f"Adjudication!${b}$2:${b}${last}"; F_=f"Adjudication!${f}$2:${f}${last}"; K_=f"'Answer Key'!${keycol[cat]}$2:${keycol[cat]}${last}"
    L=get_column_letter(j)
    f_=[f"=SUMPRODUCT(((({A_}=\"Yes\")+({A_}=\"No\"))>0)*((({B_}=\"Yes\")+({B_}=\"No\"))>0))",
        f"=SUMPRODUCT(({A_}={B_})*((({A_}=\"Yes\")+({A_}=\"No\"))>0))",
        f"=COUNTIFS({A_},\"Yes\",{B_},\"Yes\")",f"=COUNTIFS({A_},\"No\",{B_},\"No\")",f"=COUNTIFS({A_},\"Yes\",{B_},\"No\")",f"=COUNTIFS({A_},\"No\",{B_},\"Yes\")",
        f"=IF({L}2=0,\"\",{L}3/{L}2)",
        f"=IF({L}2=0,\"\",(({L}4+{L}6)*({L}4+{L}7)+({L}5+{L}7)*({L}5+{L}6))/{L}2^2)",
        f"=IF({L}2=0,\"\",IF({L}9=1,\"\",({L}8-{L}9)/(1-{L}9)))",
        f"=COUNTIF({F_},\"Yes\")+COUNTIF({F_},\"No\")",
        f"=COUNTIFS({F_},\"Yes\",{K_},\"Yes\")",f"=COUNTIFS({F_},\"No\",{K_},\"Yes\")",f"=COUNTIFS({F_},\"Yes\",{K_},\"No\")",
        f"=IF(({L}12+{L}13)=0,\"\",{L}12/({L}12+{L}13))",f"=IF(({L}12+{L}14)=0,\"\",{L}12/({L}12+{L}14))"]
    for r_,fx in enumerate(f_,2):
        c=ws2.cell(r_,j,fx); c.font=B; c.border=BD
        if r_ in (8,9,10,15,16): c.number_format="0.000"
ws2.cell(18,1,"Values stay blank until coding is entered. Unweighted precision and recall describe the oversampled sample; apply the weights on 'Answer Key' for population estimates.").font=Font(name=F,italic=True)
wb.properties.creator="Dr Imo Enang"; wb.properties.lastModifiedBy="Dr Imo Enang"; wb.properties.title="Restructuring Classification Validation Workbook"
out="results/revision/Project Intelligence R1 Restructuring Validation Workbook.xlsx"; wb.save(out); print("saved",n)

# %% Cell 57
for sh in wb.worksheets:
    for row in sh.iter_rows():
        for c in row:
            if isinstance(c.value,str) and not c.value.startswith("="): c.value=ILLEGAL_CHARACTERS_RE.sub(" ",c.value)
wb.save(out); print("ok")

# %% Cell 58
bad=re.compile("[^\u0009\u000A\u000D -퟿-�\U00010000-\U0010FFFF]")
cnt=0
for sh in wb.worksheets:
    for row in sh.iter_rows():
        for c in row:
            if isinstance(c.value,str) and bad.search(c.value): cnt+=1; c.value=bad.sub(" ",c.value)
print(cnt); wb.save(out); print("ok")

# %% Cell 59
from sklearn.metrics import roc_auc_score
cty={}
for dp in ["D1","D2"]:
    Fd=pd.read_csv(R+f"/datasets/processed/Features {dp}.csv")
    cty[dp]=dict(zip(Fd.project_id,[("MULTI_"+p) if (mc==True or pd.isna(i3)) else i3 for p,mc,i3 in zip(Fd.project_id,Fd.multi_country,Fd.iso3)]))
def recall_k(y,s,f):
    k=max(1,int(round(f*len(y)))); idx=np.argsort(-s,kind="stable")[:k]; return y[idx].sum()/max(1,y.sum())
def cl_boot(ids,y,pr,dp,B=2000,seed=20261129):
    cl_=np.array([cty[dp].get(p,"MULTI_"+p) for p in ids]); u,inv=np.unique(cl_,return_inverse=True); groups=[np.where(inv==g)[0] for g in range(len(u))]
    rng=np.random.default_rng(seed); out=[]
    while len(out)<B:
        g=rng.integers(0,len(u),len(u)); i=np.concatenate([groups[j] for j in g]); yb=y[i]
        if yb.sum()<5 or yb.sum()==len(yb): continue
        out.append({**{"auc_"+m:roc_auc_score(yb,p[i]) for m,p in pr.items()},**{"rec20_"+m:recall_k(yb,p[i],.2) for m,p in pr.items()}})
    return pd.DataFrame(out)
nr=pd.read_csv(C+"narrative_rolling_preds.csv.gz"); rows=[]
for dp,g in nr.groupby("dp"):
    g=g.reset_index(drop=True); y=g.y1.astype(int).values; pr={k:g[k].values for k in ["N1","N2","N3","B2","I"]}; bd=cl_boot(g.project_id.values,y,pr,dp,1000)
    for a_,b_ in [("N1","B2"),("N2","B2"),("N3","I")]:
        v=bd["auc_"+a_]-bd["auc_"+b_]
        rows.append(dict(design="strict rolling-origin",dp=dp,n=len(y),events=int(y.sum()),comparison=f"{a_} minus {b_}",auc_a=roc_auc_score(y,pr[a_]),auc_b=roc_auc_score(y,pr[b_]),diff=roc_auc_score(y,pr[a_])-roc_auc_score(y,pr[b_]),lo=np.percentile(v,2.5),hi=np.percentile(v,97.5)))
nrr=pd.DataFrame(rows); print(nrr.round(3).to_string()); nrr.to_csv("results/revision/Narrative Model Comparison Rolling Origin.csv",index=False)
# equivalence / non-inferiority supporting table
cb=pd.read_csv("results/revision/Cluster Bootstrap Differences.csv")
t=cb[cb.comparison.isin(["AUROC Rule minus I","Recall20 I minus Rule","AUROC I minus B2"])].copy()
def ni(rw):
    if rw.comparison=="AUROC Rule minus I": lb=rw.lo90; m=0.02; return lb, "met" if lb>-m else "not met"
    if rw.comparison=="Recall20 I minus Rule": lb=-rw.hi90; m=0.05; return lb, "met" if lb>-m else "not met"
    return np.nan,""
t["rule_lower_one_sided_95"]=[ni(rw)[0] for rw in t.itertuples()]; t["non_inferiority_primary_margin"]=[ni(rw)[1] for rw in t.itertuples()]
def eqv(rw):
    m=0.02 if rw.comparison.startswith("AUROC") else 0.05
    return "shown" if (rw.lo90>-m and rw.hi90<m) else "not shown"
t["equivalence_primary_margin"]=t.apply(eqv,axis=1)
t=t[["spec","design","dp","n","events","comparison","estimate","lo95","hi95","lo90","hi90","rule_lower_one_sided_95","mde80","equivalence_primary_margin","non_inferiority_primary_margin","eq_0.01","eq_0.02","eq_0.03","eq_0.025","eq_0.05","eq_0.1"]]
t.to_csv("results/revision/Equivalence And Non Inferiority Bounds.csv",index=False)
print(t[t.dp=="D1"][["spec","design","comparison","estimate","lo90","hi90","rule_lower_one_sided_95","equivalence_primary_margin","non_inferiority_primary_margin"]].round(3).to_string())

# %% Cell 60
import pandas as pd, numpy as np, pickle
V=pd.read_pickle('cache/validation_sample.pkl')
print(type(V)); 
if isinstance(V,pd.DataFrame): print(V.shape); print(V.columns.tolist()); print(V.head(3).T)
else: print(V.keys() if hasattr(V,'keys') else V)
C=pd.read_csv('results/revision/Restructuring Classification Improved.csv.gz'); print(C.shape); print(C.columns.tolist())

# %% Cell 61
import pandas as pd, numpy as np
R="Project Intelligence"; C="cache/"
cl=pd.read_csv('results/revision/Restructuring Classification Improved.csv.gz',dtype={"doc_id":str})
nd=pd.read_csv(C+"isr_narratives.csv.gz",dtype={"doc_id":str},usecols=["doc_id","pdo_changed"])
pan=pd.read_csv(R+"/datasets/interim/ISR Panel.csv.gz",dtype={"doc_id":str},parse_dates=["report_date"],low_memory=False)
P=pan.merge(nd,on="doc_id",how="left"); P["rev_close"]=pd.to_datetime(P.revised_closing_date,errors="coerce")
Pb=P[["project_id","report_date","rev_close","pdo_changed"]].dropna(subset=["report_date"]).sort_values("report_date")
def isr_ref(df):
    rb=df[["doc_id","project_id","event_date"]].copy(); rb["event_date"]=pd.to_datetime(rb.event_date); rb=rb.sort_values("event_date")
    b=pd.merge_asof(rb,Pb.rename(columns={"report_date":"event_date"}),on="event_date",by="project_id",direction="backward")
    a=pd.merge_asof(rb,Pb.rename(columns={"report_date":"event_date"}),on="event_date",by="project_id",direction="forward",tolerance=pd.Timedelta(days=270))
    out=rb[["doc_id"]].copy(); out["close_b"]=b.rev_close.values; out["close_a"]=a.rev_close.values; out["pdo_b"]=b.pdo_changed.values; out["pdo_a"]=a.pdo_changed.values
    out["ref_ext"]=np.where(out.close_b.notna()&out.close_a.notna(),((out.close_a-out.close_b).dt.days>30).astype(float),np.nan)
    out["ref_pdo"]=np.where(out.pdo_b.notna()&out.pdo_a.notna(),((out.pdo_b=="No")&(out.pdo_a=="Yes")).astype(float),np.nan)
    return out.drop_duplicates("doc_id")
V=cl.merge(isr_ref(cl),on="doc_id",how="left")
V["kw_closing"]=V.chg_closing_date; V["kw_pdo"]=V.chg_pdo
def strata(t,refc,kw):
    s=np.select([V[refc].isna(), V[kw]!=V["new_"+t], (V["new_"+t]==True)&(V[refc]==1),(V["new_"+t]==False)&(V[refc]==0),(V["new_"+t]==True)&(V[refc]==0),(V["new_"+t]==False)&(V[refc]==1)],
                ["E: no ISR reference available","F: keyword and improved rule disagree","A: both positive","B: both negative","C: rule positive, ISR negative","D: rule negative, ISR positive"],"other")
    return pd.Series(s,index=V.index)
V["stratum_closing"]=strata("closing","ref_ext","kw_closing"); V["stratum_pdo"]=strata("pdo","ref_pdo","kw_pdo")
print(V.stratum_closing.value_counts().sort_index()); print(V.stratum_pdo.value_counts().sort_index())
Reg=pd.read_pickle(C+"validation_sample.pkl")
chk=Reg[["doc_id","stratum_closing","stratum_pdo"]].merge(V[["doc_id","stratum_closing","stratum_pdo"]],on="doc_id",suffixes=("_reg","_pop"))
print("register strata reproduced:",(chk.stratum_closing_reg==chk.stratum_closing_pop).mean(),(chk.stratum_pdo_reg==chk.stratum_pdo_pop).mean(), len(chk))
V.to_pickle(C+"population_strata.pkl")

# %% Cell 62
import pandas as pd, numpy as np
C="cache/"
V=pd.read_pickle(C+"population_strata.pkl").reset_index(drop=True)
cats={"closing":("new_closing","stratum_closing"),"pdo":("new_pdo","stratum_pdo")}
ST=sorted(V.stratum_closing.unique())
# recreate the register's per-design draws (same RNG sequence as the original cell)
rng=np.random.default_rng(20261129); draws={}
for cat in ["closing","pdo"]:
    for st,g in V.groupby("stratum_"+cat):
        k=min(30,len(g)); draws[(cat,st)]=list(rng.choice(g.index.values,k,replace=False))
reg=sorted(set(i for v in draws.values() for i in v)); print("register size",len(reg))
Reg=pd.read_pickle(C+"validation_sample.pkl"); print("matches stored register:",set(V.loc[reg,"doc_id"])==set(Reg.doc_id))
N={(c,s):(V[cats[c][1]]==s).sum() for c in cats for s in ST}
def ptrue(cat,st,pred,cd=0.5):
    if cat=="closing": E1,E0=0.76,0.152
    else: E1,E0=0.336,0.02
    return np.select([st.str.startswith("A"),st.str.startswith("B"),st.str.startswith("C"),st.str.startswith("D"),st.str.startswith("E")],
                     [0.95,0.05 if cat=="closing" else 0.02,cd,1-cd,np.where(pred,E1,E0)],0.5)
def simulate(alloc,reps=600,cd=0.5,seed=1):
    r=np.random.default_rng(seed); res={c:[] for c in cats}; sizes=[]
    pt={c:ptrue(c,V[cats[c][1]],V[cats[c][0]].astype(bool).values,cd) for c in cats}
    for b in range(reps):
        truth={c:r.random(len(V))<pt[c] for c in cats}
        idx=set()
        for (c,s),n in alloc.items():
            pool=V.index[V[cats[c][1]]==s].values; idx|=set(r.choice(pool,min(n,len(pool)),replace=False))
        idx=np.array(sorted(idx)); sizes.append(len(idx))
        pc=np.array([alloc[("closing",s)]/N[("closing",s)] for s in V.loc[idx,"stratum_closing"]]); pp=np.array([alloc[("pdo",s)]/N[("pdo",s)] for s in V.loc[idx,"stratum_pdo"]])
        w=1/(1-(1-pc)*(1-pp))
        for c in cats:
            pr=V.loc[idx,cats[c][0]].astype(bool).values; t=truth[c][idx]
            tp=(w*(pr&t)).sum(); fp=(w*(pr&~t)).sum(); fn=(w*(~pr&t)).sum()
            # population truth values
            P_all=V[cats[c][0]].astype(bool).values; T=truth[c]
            res[c].append((tp/(tp+fp), tp/(tp+fn), (P_all&T).sum()/P_all.sum(), (P_all&T).sum()/T.sum()))
    out={}
    for c in cats:
        a=np.array(res[c]); out[c]=dict(prec_sd=np.nanstd(a[:,0]-a[:,2]),rec_sd=np.nanstd(a[:,1]-a[:,3]))
    return np.mean(sizes),out
designs={}
for k in [5,6,8,10,12,15,30]:
    designs[f"uniform {k}"]={(c,s):k for c in cats for s in ST}
pri={("closing","A: both positive"):8,("closing","B: both negative"):6,("closing","C: rule positive, ISR negative"):10,("closing","D: rule negative, ISR positive"):10,("closing","E: no ISR reference available"):10,("closing","F: keyword and improved rule disagree"):10,
     ("pdo","A: both positive"):12,("pdo","B: both negative"):6,("pdo","C: rule positive, ISR negative"):12,("pdo","D: rule negative, ISR positive"):12,("pdo","E: no ISR reference available"):12,("pdo","F: keyword and improved rule disagree"):10}
designs["prioritised"]=pri
rows=[]
for name,al in designs.items():
    for cd in [0.5,0.3]:
        n,o=simulate(al,reps=400,cd=cd)
        rows.append(dict(design=name,c_d_truth=cd,mean_unique_docs=round(n,1),
                         closing_prec_hw=round(1.96*o["closing"]["prec_sd"],3),closing_rec_hw=round(1.96*o["closing"]["rec_sd"],3),
                         pdo_prec_hw=round(1.96*o["pdo"]["prec_sd"],3),pdo_rec_hw=round(1.96*o["pdo"]["rec_sd"],3)))
D=pd.DataFrame(rows); print(D.to_string())
D.to_csv("results/revision/Validation Sample Size Simulation.csv",index=False)
import pickle; pickle.dump(dict(draws=draws,N=N),open(C+"register_draws.pkl","wb"))

# %% Cell 63
V["kwc"]=V.chg_closing_date.astype(bool); V["kwp"]=V.chg_pdo.astype(bool)
def dstrata(c):
    pred=V[cats[c][0]].astype(bool); st=V[cats[c][1]]; kw=V["kwc" if c=="closing" else "kwp"]
    hi=(~pred)&(st.str.startswith("D")|kw)
    return pd.Series(np.select([pred,hi],["P: classifier positive","H: classifier negative, ISR or keyword positive"],"L: classifier negative, other"),index=V.index)
for c in cats: V["vs_"+c]=dstrata(c)
print(V.vs_closing.value_counts(), V.vs_pdo.value_counts())
VS=sorted(V.vs_closing.unique())
Nv={(c,s):(V["vs_"+c]==s).sum() for c in cats for s in VS}
def simulate2(alloc,reps=500,cd=0.5,seed=2):
    r=np.random.default_rng(seed); res={c:[] for c in cats}; sizes=[]; kap=[]
    pt={c:ptrue(c,V[cats[c][1]],V[cats[c][0]].astype(bool).values,cd) for c in cats}
    for b in range(reps):
        truth={c:r.random(len(V))<pt[c] for c in cats}; idx=set()
        for (c,s),n in alloc.items():
            pool=V.index[V["vs_"+c]==s].values; idx|=set(r.choice(pool,min(n,len(pool)),replace=False))
        idx=np.array(sorted(idx)); sizes.append(len(idx))
        pc=np.array([alloc[("closing",s)]/Nv[("closing",s)] for s in V.loc[idx,"vs_closing"]]); pp=np.array([alloc[("pdo",s)]/Nv[("pdo",s)] for s in V.loc[idx,"vs_pdo"]])
        w=1/(1-(1-pc)*(1-pp))
        for c in cats:
            pr=V.loc[idx,cats[c][0]].astype(bool).values; t=truth[c][idx]
            tp=(w*(pr&t)).sum(); fp=(w*(pr&~t)).sum(); fn=(w*(~pr&t)).sum()
            P_all=V[cats[c][0]].astype(bool).values; T=truth[c]
            res[c].append((tp/(tp+fp), tp/(tp+fn) if tp+fn>0 else np.nan, (P_all&T).sum()/P_all.sum(), (P_all&T).sum()/T.sum(), pr.sum()))
    out={}
    for c in cats:
        a=np.array(res[c],dtype=float); out[c]=dict(prec_hw=1.96*np.nanstd(a[:,0]-a[:,2]),rec_hw=1.96*np.nanstd(a[:,1]-a[:,3]),n_pos=a[:,4].mean())
    return np.mean(sizes),out
rows=[]
for name,(cP,cH,cL,pP,pH,pL) in {"A 15/10/5 + 20/10/5":(15,10,5,20,10,5),"B 20/12/8 + 25/12/8":(20,12,8,25,12,8),"C 25/15/10 + 30/15/10":(25,15,10,30,15,10),"D 30/18/12 + 35/18/12":(30,18,12,35,18,12),"E 40/25/15 + 45/25/15":(40,25,15,45,25,15)}.items():
    al={("closing",VS[2]):cP,("closing",VS[0]):cH,("closing",VS[1]):cL,("pdo",VS[2]):pP,("pdo",VS[0]):pH,("pdo",VS[1]):pL}
    for cd in [0.5,0.3]:
        n,o=simulate2(al,reps=400,cd=cd)
        rows.append(dict(design=name,c_d_truth=cd,mean_unique_docs=round(n,1),closing_prec_hw=round(o["closing"]["prec_hw"],3),closing_rec_hw=round(o["closing"]["rec_hw"],3),
                         pdo_prec_hw=round(o["pdo"]["prec_hw"],3),pdo_rec_hw=round(o["pdo"]["rec_hw"],3),closing_pos_in_sample=round(o["closing"]["n_pos"],1),pdo_pos_in_sample=round(o["pdo"]["n_pos"],1)))
D2=pd.DataFrame(rows); print(VS); print(D2.to_string())

# %% Cell 64
import re
docs=pd.read_pickle(C+"pp_docs.pkl")
ALLOC={("closing","P: classifier positive"):25,("closing","H: classifier negative, ISR or keyword positive"):15,("closing","L: classifier negative, other"):10,
       ("pdo","P: classifier positive"):30,("pdo","H: classifier negative, ISR or keyword positive"):15,("pdo","L: classifier negative, other"):10}
rng2=np.random.default_rng(20261210); pick=set(); frame2=[]
for (c,s),n in ALLOC.items():
    pool=V.index[V["vs_"+c]==s].values; d=rng2.choice(pool,n,replace=False); pick|=set(d)
    frame2.append(dict(category=c,stratum=s,population=len(pool),sampled=n,fraction=n/len(pool)))
frame2=pd.DataFrame(frame2); fr2=frame2.set_index(["category","stratum"]).fraction
S2=V.loc[sorted(pick)].copy()
S2["pi"]=[1-(1-fr2[("closing",a)])*(1-fr2[("pdo",b)]) for a,b in zip(S2.vs_closing,S2.vs_pdo)]
S2["weight"]=1/S2.pi
S2=S2.sample(frac=1,random_state=20261210).reset_index(drop=True); S2["sample_id"]=["V%03d"%(i+1) for i in range(len(S2))]
Reg=pd.read_pickle(C+"validation_sample.pkl"); regmap=dict(zip(Reg.doc_id,Reg.sample_id))
S2["register_id"]=S2.doc_id.map(regmap).fillna("")
KW=re.compile(r"closing date|development objective|\bPDO\b|results framework|\bcomponents?\b",re.I)
def extracts(did):
    t=docs[did]['excerpt']; offs=[(m.start(),int(m.group(1))) for m in re.finditer(r"\[\[offset (\d+)\]\]",t)]
    def full_off(p):
        base=0;start=0
        for a,o in offs:
            if a<=p: base,start=o,a+len("[[offset %d]]"%o)
        return base+(p-start) if p>=start else p
    out=[]
    for m in re.finditer(r"[^\n]*(Changed\s+Not Changed|Yes\s*\[\s*X?\s*\]\s*No\s*\[\s*X?\s*\]|Proposed Closing Date \[if applicable\][^\n]*|7b\. Revised Project Development Objectives[^\n]*)[^\n]*",t):
        seg=t[m.start():m.start()+400] if "7b." in m.group(0) else m.group(0)
        out.append(("Structured field", re.sub(r"\s+"," ",seg).strip()[:400], m.start()))
    for m in re.finditer(r"[^\n]*✔[^\n]*",t):
        if re.search(r"closing|development objective|results framework|components",m.group(0),re.I): out.append(("Change table row",re.sub(r"\s{3,}","   |   ",m.group(0).strip())[:200],m.start()))
    n=0
    for sm in re.finditer(r"[^.!?]{20,400}[.!?]",t):
        s_=sm.group(0)
        if KW.search(s_) and "✔" not in s_ and not re.search(r"Yes\s*\[",s_):
            out.append(("Narrative sentence",re.sub(r"\s+"," ",s_).strip()[:400],sm.start())); n+=1
            if n>=5: break
    out=sorted(out,key=lambda x:x[2])[:12]
    return "\n".join(f"[{k} @ char {full_off(p)}] {s}" for k,s,p in out)
ILL=re.compile("[^\u0009\u000A\u000D -퟿-�\U00010000-\U0010FFFF]")
S2["extracts"]=[ILL.sub("",extracts(d)) for d in S2.doc_id]
S2["url"]=S2.doc_id.map(lambda d:docs[d].get('txturl',''))
S2["doc_type"]=S2.doc_id.map(lambda d:docs[d].get('doctype') or docs[d].get('title') or "Restructuring document")
print(len(S2), S2.register_id.ne("").sum(), "in register"); print(frame2.to_string())
print(S2.weight.describe()); print(S2.doc_type.astype(str).str[:40].value_counts().head())
print(S2.groupby(["vs_closing","vs_pdo"]).size())
S2.to_pickle(C+"validation_sample_streamlined.pkl"); frame2.to_csv("results/revision/Streamlined Validation Sampling Frame.csv",index=False)
print(list(docs[S2.doc_id[0]].keys()))

# %% Cell 65
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
S2["doc_type"]=S2.doc_id.map(lambda d:docs[d].get('docty') or "Restructuring document")
D2=pd.read_csv("results/revision/Validation Sample Size Simulation.csv")
wb=Workbook(); F="Arial"
H=Font(name=F,bold=True,color="FFFFFF"); HF=PatternFill("solid",fgColor="3E6A8A"); B=Font(name=F); BB=Font(name=F,bold=True)
Y=PatternFill("solid",fgColor="FFF2CC"); G=PatternFill("solid",fgColor="EEF3F7"); thin=Side(style="thin",color="BFBFBF"); BD=Border(top=thin,bottom=thin,left=thin,right=thin)
WR=Alignment(wrap_text=True,vertical="top")
def header(ws,cols,widths,row=1):
    for j,(c,w_) in enumerate(zip(cols,widths),1):
        x=ws.cell(row,j,c); x.font=H; x.fill=HF; x.alignment=WR; x.border=BD; ws.column_dimensions[get_column_letter(j)].width=w_
    ws.freeze_panes=f"A{row+1}"
n=len(S2); last=n+1
ws=wb.active; ws.title="Instructions"
lines=[("Streamlined restructuring classification validation workbook",True),("Project Intelligence as a Strategic Organisational Capability, revision R1. 105 documents.",False),("",False),
("Purpose",True),("Blinded manual validation of the automated classification of World Bank restructuring documents. The workbook is uncoded. No human validation result exists until two authors have coded it independently.",False),("",False),
("Independence",True),("Each author codes a separate copy of this file and fills only their own sheet ('Coder A' or 'Coder B'). Do not look at the other coder's sheet. When both are finished, paste Coder B's yellow range (columns H to N) into this file's 'Coder B' sheet in the same row order (Sample IDs must match). The automated labels and sampling strata are held on a concealed sheet and are not needed for coding.",False),("",False),
("What to do for each row",True),("1. Open the document from the link in column F. The extracts in column G are aids taken from the archived text; locations are character offsets in the full text. They may omit the relevant passage.",False),
("2. Read the section that describes the changes made by this restructuring ('Summary of Changes', 'Description of Proposed Changes' or the data sheet).",False),
("3. Required: code closing-date extension (column H) and development objective change (column I). Optional but recommended: results framework change (J) and component change (K). Use the drop-down: Yes, No or Unclear, applying 'Coding Definitions'.",False),
("4. Record where the evidence is (section or page), your confidence (1 low, 2 medium, 3 high) and a note for any Unclear code.",False),("",False),
("Adjudication",True),("After independent coding, resolve each disagreement on 'Adjudication' and enter the final code in the yellow column. Unclear codes that cannot be resolved stay Unclear and are excluded from accuracy figures; their number is reported.",False),("",False),
("Results",True),("'Validation Results' computes, for each change type: inter-coder agreement and Cohen's kappa with a 95 percent interval; precision, recall, F1 and kappa of the automated classifier against the adjudicated codes, unweighted with Wilson intervals; and population estimates using design weights (Horvitz-Thompson), with Wilson intervals on the Kish effective sample size. Cells stay blank until codes are entered.",False),("",False),
("Example of a completed row (illustrative format only)",True),("Closing-date extension: Yes | Development objective change: No | Results framework change: Yes | Component change: No | Evidence location: Data sheet, change table | Confidence: 3 | Note: closing date of IDA credit moved from 30 June 2021 to 31 December 2022",False),("",False),
("Estimated workload",True),("About 5 to 8 minutes per document: 9 to 14 hours per coder, plus about 1 hour of adjudication. The full 355-document register is kept separately and can be used to extend the sample.",False)]
for i,(t,b) in enumerate(lines,1):
    c=ws.cell(i,1,t); c.font=Font(name=F,bold=b,size=13 if i==1 else 10); c.alignment=WR
ws.column_dimensions["A"].width=130
wd=wb.create_sheet("Coding Definitions")
header(wd,["Change type","Code Yes when","Code No when","Code Unclear when","Decision rules"],[24,55,55,35,60])
defs=[("Closing-date extension","This restructuring moves the closing date of at least one loan, credit or grant of the project to a later date.","The closing date is unchanged by this restructuring, including where the document mentions an earlier extension, quotes the current or revised closing date without changing it, or lists 'Change in Loan Closing Date(s)' as a heading marked Not Changed.","The document is incomplete or contradicts itself.","An extension proposed in this paper counts because the paper is the approval package. Earlier extensions are history and do not count. An extension of only one financing counts."),
("Development objective change","The wording of the project development objective (PDO) is revised by this restructuring, including adding, dropping or reformulating an objective.","The PDO statement is unchanged, even if PDO indicators, targets, components or the results framework change; or the document states that the PDO remains unchanged; or the change is deferred to a later restructuring.","The text says objectives are 'clarified' without giving new wording.","Changes to PDO indicators alone are not objective changes. A revised PDO quoted from an earlier restructuring is history."),
("Results framework change","This restructuring adds, drops or revises indicators, baselines or targets in the results framework.","The results framework is unchanged or the change is only to reporting dates.","Unclear whether indicators are actually revised.","Record target reductions in the note column, because they can change the evaluation benchmark."),
("Component change","This restructuring adds, drops, merges or redefines a component or changes component costs.","Components and their costs are unchanged; reallocation between disbursement categories alone is not a component change.","Unclear from the document.","Reallocation of funds between categories is coded No unless component scope or cost changes.")]
for i,row in enumerate(defs,2):
    for j,v in enumerate(row,1): c=wd.cell(i,j,v); c.font=B; c.alignment=WR; c.border=BD
cols=["Sample ID","Document ID","Project ID","Disclosure date","Document type","Document link","Source extracts (aids only; location is a character offset in the full text)","Closing-date extension (required)","Development objective change (required)","Results framework change","Component change","Evidence location","Confidence (1 to 3)","Notes"]
widths=[10,12,11,12,16,38,90,14,14,14,14,22,11,30]
for name in ["Coder A","Coder B"]:
    w_=wb.create_sheet(name); header(w_,cols,widths)
    dv=DataValidation(type="list",formula1='"Yes,No,Unclear"',allow_blank=True); dv2=DataValidation(type="list",formula1='"1,2,3"',allow_blank=True); w_.add_data_validation(dv); w_.add_data_validation(dv2)
    for i,rw in enumerate(S2.itertuples(),2):
        vals=[rw.sample_id,rw.doc_id,rw.project_id,str(rw.event_date)[:10],str(rw.doc_type),rw.url,rw.extracts]
        for j,v in enumerate(vals,1): c=w_.cell(i,j,v); c.font=B; c.alignment=WR; c.border=BD
        if rw.url: w_.cell(i,6).hyperlink=rw.url
        for j in range(8,15): c=w_.cell(i,j); c.fill=Y; c.border=BD; c.font=B; c.alignment=WR
        dv.add(f"H{i}:K{i}"); dv2.add(f"M{i}"); w_.row_dimensions[i].height=150
wa=wb.create_sheet("Adjudication")
acol=["Sample ID","Closing A","Closing B","Closing agree","Closing final","PDO A","PDO B","PDO agree","PDO final","Results A","Results B","Results agree","Results final","Components A","Components B","Components agree","Components final"]
header(wa,acol,[10,10,10,11,11,10,10,11,11,10,10,11,11,12,12,12,12])
dvf=DataValidation(type="list",formula1='"Yes,No,Unclear"',allow_blank=True); wa.add_data_validation(dvf)
for i in range(2,last+1):
    wa.cell(i,1,f"='Coder A'!A{i}")
    for k,sc in enumerate(["H","I","J","K"]):
        c0=2+k*4; a_=get_column_letter(c0); b_=get_column_letter(c0+1)
        wa.cell(i,c0,f"=IF('Coder A'!{sc}{i}=\"\",\"\",'Coder A'!{sc}{i})"); wa.cell(i,c0+1,f"=IF('Coder B'!{sc}{i}=\"\",\"\",'Coder B'!{sc}{i})")
        wa.cell(i,c0+2,f"=IF(OR({a_}{i}=\"\",{b_}{i}=\"\"),\"\",IF({a_}{i}={b_}{i},\"Agree\",\"Disagree\"))")
        fc=wa.cell(i,c0+3); fc.fill=Y; dvf.add(fc.coordinate)
    for j in range(1,18): wa.cell(i,j).font=B; wa.cell(i,j).border=BD
# concealed key
wk=wb.create_sheet("Key")
kcols=["Sample ID","Document ID","Classifier closing","Classifier PDO","Classifier results","Classifier components","Design stratum (closing)","Design stratum (PDO)","Inclusion probability","Design weight","Register ID (355)","Keyword closing","Keyword PDO","ISR reference closing","ISR reference PDO"]
header(wk,kcols,[10,12,10,10,10,10,40,40,12,12,12,10,10,12,12])
yn=lambda v:"" if pd.isna(v) else ("Yes" if bool(v) else "No")
for i,rw in enumerate(S2.itertuples(),2):
    vals=[rw.sample_id,rw.doc_id,yn(rw.new_closing),yn(rw.new_pdo),yn(rw.new_results),yn(rw.new_components),rw.vs_closing,rw.vs_pdo,float(rw.pi),float(rw.weight),rw.register_id,yn(rw.kw_closing),yn(rw.kw_pdo),yn(rw.ref_ext),yn(rw.ref_pdo)]
    for j,v in enumerate(vals,1): c=wk.cell(i,j,v); c.font=B; c.border=BD
    wk.cell(i,9).number_format="0.00000"; wk.cell(i,10).number_format="0.00"
wk.sheet_state="veryHidden"
# results
wr=wb.create_sheet("Validation Results",2)
header(wr,["Measure","Closing-date extension","Development objective change","Results framework change","Component change"],[60,20,20,20,20])
kmap={"B":("B","C","E","C"),"C":("F","G","I","D"),"D":("J","K","M","E"),"E":("N","O","Q","F")}
labels=["INTER-CODER RELIABILITY","Documents coded Yes or No by both coders","Agreements","Both Yes","Both No","A Yes, B No","A No, B Yes","Observed agreement","Expected agreement","Cohen's kappa","Standard error of kappa (approximate)","Kappa 95% interval, lower","Kappa 95% interval, upper","Unclear codes (either coder)",
"CLASSIFIER AGAINST ADJUDICATED CODES, SAMPLE (UNWEIGHTED)","Adjudicated documents (Yes or No)","True positives","False positives","False negatives","True negatives","Precision","Precision 95% Wilson lower","Precision 95% Wilson upper","Recall","Recall 95% Wilson lower","Recall 95% Wilson upper","F1","Cohen's kappa, classifier against adjudicated",
"POPULATION ESTIMATES (DESIGN-WEIGHTED)","Weighted true positives","Weighted false positives","Weighted false negatives","Weighted true negatives","Precision","Effective sample size for precision (Kish)","Precision 95% interval, lower","Precision 95% interval, upper","Recall","Effective sample size for recall (Kish)","Recall 95% interval, lower","Recall 95% interval, upper","F1","Accuracy","Cohen's kappa, classifier against adjudicated","Unresolved Unclear after adjudication"]
for r_,lab in enumerate(labels,2):
    c=wr.cell(r_,1,lab); c.font=BB if lab.isupper() else B; c.border=BD
    if lab.isupper():
        for j in range(1,6): wr.cell(r_,j).fill=G
z="1.96"
def wil(x,nn,side):
    p=f"({x}/{nn})"; sgn="-" if side=="lo" else "+"
    return f"=IF(OR({nn}=\"\",{nn}=0),\"\",({p}+{z}^2/(2*{nn}){sgn}{z}*SQRT({p}*(1-{p})/{nn}+{z}^2/(4*{nn}^2)))/(1+{z}^2/{nn}))"
for L,(a,b,f,kc) in kmap.items():
    A_=f"Adjudication!${a}$2:${a}${last}"; B_=f"Adjudication!${b}$2:${b}${last}"; F_=f"Adjudication!${f}$2:${f}${last}"; K_=f"Key!${kc}$2:${kc}${last}"; W_=f"Key!$J$2:$J${last}"
    yn_=lambda X:f"((({X}=\"Yes\")+({X}=\"No\"))>0)"
    fx={3:f"=SUMPRODUCT({yn_(A_)}*{yn_(B_)})",4:f"=SUMPRODUCT(({A_}={B_})*{yn_(A_)}*{yn_(B_)})",5:f"=COUNTIFS({A_},\"Yes\",{B_},\"Yes\")",6:f"=COUNTIFS({A_},\"No\",{B_},\"No\")",
        7:f"=COUNTIFS({A_},\"Yes\",{B_},\"No\")",8:f"=COUNTIFS({A_},\"No\",{B_},\"Yes\")",9:f"=IF({L}3=0,\"\",{L}4/{L}3)",
        10:f"=IF({L}3=0,\"\",(({L}5+{L}7)*({L}5+{L}8)+({L}6+{L}8)*({L}6+{L}7))/{L}3^2)",11:f"=IF(OR({L}3=0,{L}10=1),\"\",({L}9-{L}10)/(1-{L}10))",
        12:f"=IF({L}11=\"\",\"\",SQRT({L}9*(1-{L}9)/({L}3*(1-{L}10)^2)))",13:f"=IF({L}11=\"\",\"\",{L}11-{z}*{L}12)",14:f"=IF({L}11=\"\",\"\",MIN(1,{L}11+{z}*{L}12))",
        15:f"=COUNTIF({A_},\"Unclear\")+COUNTIF({B_},\"Unclear\")",
        17:f"=COUNTIF({F_},\"Yes\")+COUNTIF({F_},\"No\")",18:f"=COUNTIFS({F_},\"Yes\",{K_},\"Yes\")",19:f"=COUNTIFS({F_},\"No\",{K_},\"Yes\")",20:f"=COUNTIFS({F_},\"Yes\",{K_},\"No\")",21:f"=COUNTIFS({F_},\"No\",{K_},\"No\")",
        22:f"=IF(({L}18+{L}19)=0,\"\",{L}18/({L}18+{L}19))",23:wil(f"{L}18",f"({L}18+{L}19)","lo").replace("=IF(OR(","=IF(OR(") ,24:wil(f"{L}18",f"({L}18+{L}19)","hi"),
        25:f"=IF(({L}18+{L}20)=0,\"\",{L}18/({L}18+{L}20))",26:wil(f"{L}18",f"({L}18+{L}20)","lo"),27:wil(f"{L}18",f"({L}18+{L}20)","hi"),
        28:f"=IF(OR({L}22=\"\",{L}25=\"\",({L}22+{L}25)=0),\"\",2*{L}22*{L}25/({L}22+{L}25))",
        29:f"=IF({L}17=0,\"\",IF((({L}18+{L}19)*({L}18+{L}20)+({L}20+{L}21)*({L}19+{L}21))/{L}17^2=1,\"\",(({L}18+{L}21)/{L}17-(({L}18+{L}19)*({L}18+{L}20)+({L}20+{L}21)*({L}19+{L}21))/{L}17^2)/(1-(({L}18+{L}19)*({L}18+{L}20)+({L}20+{L}21)*({L}19+{L}21))/{L}17^2)))",
        31:f"=SUMPRODUCT(({F_}=\"Yes\")*({K_}=\"Yes\")*{W_})",32:f"=SUMPRODUCT(({F_}=\"No\")*({K_}=\"Yes\")*{W_})",33:f"=SUMPRODUCT(({F_}=\"Yes\")*({K_}=\"No\")*{W_})",34:f"=SUMPRODUCT(({F_}=\"No\")*({K_}=\"No\")*{W_})",
        35:f"=IF(({L}31+{L}32)=0,\"\",{L}31/({L}31+{L}32))",
        36:f"=IF(({L}31+{L}32)=0,\"\",({L}31+{L}32)^2/SUMPRODUCT(({K_}=\"Yes\")*{yn_(F_)}*{W_}^2))",
        37:f"=IF({L}35=\"\",\"\",({L}35+{z}^2/(2*{L}36)-{z}*SQRT({L}35*(1-{L}35)/{L}36+{z}^2/(4*{L}36^2)))/(1+{z}^2/{L}36))",
        38:f"=IF({L}35=\"\",\"\",({L}35+{z}^2/(2*{L}36)+{z}*SQRT({L}35*(1-{L}35)/{L}36+{z}^2/(4*{L}36^2)))/(1+{z}^2/{L}36))",
        39:f"=IF(({L}31+{L}33)=0,\"\",{L}31/({L}31+{L}33))",
        40:f"=IF(({L}31+{L}33)=0,\"\",({L}31+{L}33)^2/SUMPRODUCT(({F_}=\"Yes\")*(({K_}=\"Yes\")+({K_}=\"No\"))*{W_}^2))",
        41:f"=IF({L}39=\"\",\"\",({L}39+{z}^2/(2*{L}40)-{z}*SQRT({L}39*(1-{L}39)/{L}40+{z}^2/(4*{L}40^2)))/(1+{z}^2/{L}40))",
        42:f"=IF({L}39=\"\",\"\",({L}39+{z}^2/(2*{L}40)+{z}*SQRT({L}39*(1-{L}39)/{L}40+{z}^2/(4*{L}40^2)))/(1+{z}^2/{L}40))",
        43:f"=IF(OR({L}35=\"\",{L}39=\"\",({L}35+{L}39)=0),\"\",2*{L}35*{L}39/({L}35+{L}39))",
        44:f"=IF(SUM({L}31:{L}34)=0,\"\",({L}31+{L}34)/SUM({L}31:{L}34))",
        45:f"=IF(SUM({L}31:{L}34)=0,\"\",IF((({L}31+{L}32)*({L}31+{L}33)+({L}33+{L}34)*({L}32+{L}34))/SUM({L}31:{L}34)^2=1,\"\",(({L}31+{L}34)/SUM({L}31:{L}34)-(({L}31+{L}32)*({L}31+{L}33)+({L}33+{L}34)*({L}32+{L}34))/SUM({L}31:{L}34)^2)/(1-(({L}31+{L}32)*({L}31+{L}33)+({L}33+{L}34)*({L}32+{L}34))/SUM({L}31:{L}34)^2)))",
        46:f"=COUNTIF({F_},\"Unclear\")"}
    for r_,v in fx.items():
        c=wr[f"{L}{r_}"]; c.value=v; c.font=B; c.border=BD
        if r_ in (9,10,11,12,13,14,22,23,24,25,26,27,28,29,35,37,38,39,41,42,43,44,45): c.number_format="0.000"
        if r_ in (31,32,33,34,36,40): c.number_format="0.0"
wr.cell(48,1,"Values stay blank until codes are entered. Unweighted figures describe the sample, which oversamples classifier positives and likely errors. Population estimates weight each document by the inverse of its inclusion probability under the two-category stratified design (Key sheet). Intervals for weighted estimates are Wilson intervals on the Kish effective sample size, an approximation. Kappa intervals use the large-sample standard error.").font=Font(name=F,italic=True)
wr.cell(48,1).alignment=WR; wr.row_dimensions[48].height=75
# design sheet
wdz=wb.create_sheet("Sample Design")
header(wdz,["Category","Design stratum","Documents in population","Sampled","Sampling fraction"],[26,48,20,10,16])
for i,rw in enumerate(frame2.itertuples(),2):
    for j,v in enumerate(["Closing-date extension" if rw.category=="closing" else "Development objective change",rw.stratum,int(rw.population),int(rw.sampled),float(rw.fraction)],1): c=wdz.cell(i,j,v); c.font=B; c.border=BD
    wdz.cell(i,5).number_format="0.00%"
r0=len(frame2)+3
txt=["Draws: 105 documents from 9,351 disclosed restructurings, random seed 20261210, drawn separately for each category; no document was drawn twice. Each document carries strata for both categories, so its inclusion probability is 1 minus the product of the two non-selection probabilities.",
"Why stratify on the classifier label: precision needs classifier positives and recall needs likely false negatives. Objective changes are rare (1,010 positives of 9,351), so a simple random sample of 105 documents would contain about 11 classifier positives and almost no false negatives.",
"Why 105 documents: in 400 simulated replications (below), this allocation gave 95 percent half-widths of about 0.14 for precision and 0.09 for recall of closing-date extensions and 0.17 and 0.22 for objective changes. About 85 documents gave 0.16 to 0.24 and 125 documents improved the objective-change figures by only 0.02. The 355-document register stratified on ISR agreement gave 0.21 and 0.18 for objective changes, because it samples few classifier positives.",
"Simulation assumptions (not data): the probability that the classifier label is correct was set at 0.95 where classifier and ISR field agree, 0.5 where they disagree (0.3 or 0.7 in a sensitivity run) and at the cross-source predictive values where no ISR reference exists. The assumptions affect only the planned precision, never the estimates computed from the authors' codes.",
"Expected inter-coder kappa precision: with 105 documents, a kappa near 0.8 at prevalence near 0.3 has a 95 percent half-width of about 0.12."]
for k,t in enumerate(txt): c=wdz.cell(r0+k,1,t); c.font=B; c.alignment=WR; wdz.merge_cells(start_row=r0+k,start_column=1,end_row=r0+k,end_column=5); wdz.row_dimensions[r0+k].height=48
r1=r0+len(txt)+1
cols2=["Design","Truth where sources disagree","Mean unique documents","Closing precision half-width","Closing recall half-width","Objective precision half-width","Objective recall half-width"]
for j,cn in enumerate(cols2,1): c=wdz.cell(r1,j,cn); c.font=H; c.fill=HF; c.border=BD; c.alignment=WR
sim=pd.concat([D2.assign(family="Register-type strata"),pd.DataFrame(D2b) if 'D2b' in globals() else None])
for i,rw in enumerate(D2.itertuples(),r1+1):
    for j,v in enumerate([rw.design+" (register strata)",rw.c_d_truth,rw.mean_unique_docs,rw.closing_prec_hw,rw.closing_rec_hw,rw.pdo_prec_hw,rw.pdo_rec_hw],1): wdz.cell(i,j,v).font=B
print("ok", n)
globals()['WB2']=wb

# %% Cell 66
rows=[]
for name,(cP,cH,cL,pP,pH,pL) in {"85 documents (20/12/8; 25/12/8)":(20,12,8,25,12,8),"105 documents, adopted (25/15/10; 30/15/10)":(25,15,10,30,15,10),"125 documents (30/18/12; 35/18/12)":(30,18,12,35,18,12),"65 documents (15/10/5; 20/10/5)":(15,10,5,20,10,5),"165 documents (40/25/15; 45/25/15)":(40,25,15,45,25,15)}.items():
    al={("closing",VS[2]):cP,("closing",VS[0]):cH,("closing",VS[1]):cL,("pdo",VS[2]):pP,("pdo",VS[0]):pH,("pdo",VS[1]):pL}
    for cd in [0.5,0.3]:
        nn,o=simulate2(al,reps=400,cd=cd)
        rows.append(dict(family="Label-stratified (streamlined)",design=name,c_d_truth=cd,mean_unique_docs=round(nn,1),closing_prec_hw=round(o["closing"]["prec_hw"],3),closing_rec_hw=round(o["closing"]["rec_hw"],3),pdo_prec_hw=round(o["pdo"]["prec_hw"],3),pdo_rec_hw=round(o["pdo"]["rec_hw"],3)))
Lab=pd.DataFrame(rows); Reg_=pd.read_csv("results/revision/Validation Sample Size Simulation.csv")
if "family" not in Reg_.columns: Reg_.insert(0,"family","ISR-agreement strata (register)")
ALL=pd.concat([Lab,Reg_],ignore_index=True); ALL.to_csv("results/revision/Validation Sample Size Simulation.csv",index=False); print(Lab.to_string())
wb=WB2; wdz=wb["Sample Design"]
# rewrite simulation block
r0=len(frame2)+3
wdz.cell(r0+2,1).value="Why 105 documents: in 400 simulated replications (table below), this allocation gave 95 percent half-widths of about 0.14 for precision and 0.09 for recall of closing-date extensions and 0.17 and 0.22 for objective changes. About 85 documents gave half-widths up to 0.24, while 125 documents improved the objective-change figures by 0.02 or less. The 355-document register, stratified on agreement with ISR fields, gave 0.21 and 0.18 for objective changes because it samples few classifier positives."
r1=r0+5+1
for row in wdz.iter_rows(min_row=r1,max_row=wdz.max_row):
    for c in row: c.value=None
cols2=["Sampling family and design","Truth where sources disagree","Mean unique documents","Closing precision half-width","Closing recall half-width","Objective precision half-width","Objective recall half-width"]
for j,cn in enumerate(cols2,1): c=wdz.cell(r1,j,cn); c.font=H; c.fill=HF; c.border=BD; c.alignment=WR
for i,rw in enumerate(ALL.itertuples(),r1+1):
    for j,v in enumerate([f"{rw.family}: {rw.design}",rw.c_d_truth,rw.mean_unique_docs,rw.closing_prec_hw,rw.closing_rec_hw,rw.pdo_prec_hw,rw.pdo_rec_hw],1): c=wdz.cell(i,j,v); c.font=B; c.border=BD
for col,wd_ in zip("FG",[16,16]): wdz.column_dimensions[col].width=wd_
wb.properties.creator="Dr Imo Enang"; wb.properties.lastModifiedBy="Dr Imo Enang"; wb.properties.title="Streamlined Restructuring Validation Workbook"
out="results/revision/Project Intelligence R1 Streamlined Validation Workbook.xlsx"; wb.save(out); print("saved", wb.sheetnames, [wb[s].sheet_state for s in wb.sheetnames])
