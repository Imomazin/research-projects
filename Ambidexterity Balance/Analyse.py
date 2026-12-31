"""Aggregate-only secondary analysis; Python 3.11+."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats, optimize
from sklearn.model_selection import KFold
P=argparse.ArgumentParser(); P.add_argument('--survey',required=True); P.add_argument('--external',required=True); P.add_argument('--out',default='outputs'); a=P.parse_args()
out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
raw=pd.read_excel(a.survey,sheet_name='Sheet0',skiprows=[1])
active=raw[(raw.Status==0)&(raw.Finished==1)&(raw.DistributionChannel!='preview')].copy()
external=pd.read_csv(a.external,encoding='utf-8-sig')
assert len(active)==407 and len(external)==530
def keys(q,n): return [f'Q{q}_{i}' for i in range(1,n+1)]
def ext(q,ids): return [f'{q}{i}' for i in ids]
A={'Exploration':keys(9,5),'Exploitation':keys(10,4),'Radical':keys(14,2),'Incremental':keys(15,2),'Speed':keys(16,4),'Competence exploration':keys(17,5),'Competence exploitation':keys(18,5),'Sensing':keys(19,3),'Learning':keys(20,5),'Integrating':keys(21,5),'Coordinating':[i for i in keys(22,6) if i!='Q22_5']}
B={'Exploration':ext('Y1.',range(1,5)),'Exploitation':ext('Y1.',range(6,10)),'Capability':ext('X',range(1,20)),'Competitive advantage':ext('Y2.',[18,20,21,24,25,26,28]),'Broad advantage':ext('Y2.',range(1,33))}
def scaled(d,mp,maxv):
  z={}
  for k,l in mp.items():
    x=d[l].apply(pd.to_numeric,errors='raise')
    assert x.notna().all().all() and x.min().min()>=1 and x.max().max()<=maxv
    z[k]=(x-1)/(maxv-1)
  return z
def build(d,mp,maxv):
  z=scaled(d,mp,maxv); f=pd.DataFrame({k:v.mean(axis=1) for k,v in z.items()})
  if 'Radical' in f:
    f['Joint innovation']=(f.Radical+f.Incremental)/2
    f['Capability']=f[['Sensing','Learning','Integrating','Coordinating']].mean(axis=1)
  return z,f
za,fa=build(active,A,7);zb,fb=build(external,B,5)
def save(name,records): pd.DataFrame(records).to_csv(out/(name+'.csv'),index=False,float_format='%.9g')
def hashfile(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
save('Data Audit',[dict(sample='Manager survey',received=len(raw),analysed=len(active),excluded_preview=len(raw)-len(active),coded_location_categories=active.Q1.nunique(),dominant_location_count=active.Q1.value_counts().max(),missing_selected_items=0,sha256=hashfile(a.survey)),dict(sample='Indonesian higher education',received=len(external),analysed=len(external),excluded_preview=0,exact_item_pattern_duplicates=int(external.duplicated().sum()),missing_selected_items=0,sha256=hashfile(a.external))])
measure=[]; cors=[]; ht=[]; summaries=[]; cfa=[]
def alpha(x):
  m=x.shape[1]; return m/(m-1)*(1-x.var(ddof=1).sum()/x.sum(axis=1).var(ddof=1))
def htmt(x,y):
  q=np.abs(np.corrcoef(np.column_stack([x,y]),rowvar=False)); p=x.shape[1]; r=y.shape[1]
  return q[:p,p:].mean()/np.sqrt(q[:p,:p][np.triu_indices(p,1)].mean()*q[p:,p:][np.triu_indices(r,1)].mean())
for name,z,f in [('Manager survey',za,fa),('Indonesian higher education',zb,fb)]:
  for k,x in z.items():
    measure.append(dict(sample=name,construct=k,items=x.shape[1],alpha=alpha(x),mean=x.mean(axis=1).mean(),sd=x.mean(axis=1).std(),minimum=x.mean(axis=1).min(),maximum=x.mean(axis=1).max()))
    for col in x:
      summaries.append(dict(sample=name,construct=k,item=col,mean=x[col].mean(),sd=x[col].std()))
  for k in f:
    for j in f:
      cors.append(dict(sample=name,variable=k,other=j,r=f[k].corr(f[j])))
  x,y=z['Exploration'].to_numpy(),z['Exploitation'].to_numpy()
  rng=np.random.default_rng(137)
  boot=np.array([htmt(x[ix],y[ix]) for ix in (rng.integers(0,len(x),len(x)) for _ in range(500))])
  ht.append(dict(sample=name,htmt=htmt(x,y),ci_lower=np.quantile(boot,.025),ci_upper=np.quantile(boot,.975)))
  # Continuous covariance CFA, unit factor variances, positive loadings, free residual variances.
  S=np.corrcoef(np.column_stack([x,y]),rowvar=False);p=len(S);n=len(x);pi=x.shape[1]; logdet=np.linalg.slogdet(S)[1]
  def fit(two):
    def sigma(t):
      lam=t[:p]; u=t[p:2*p]
      L=np.zeros((p,2 if two else 1));L[:pi,0]=lam[:pi]; L[pi:,1 if two else 0]=lam[pi:]
      Phi=np.array([[1,t[-1]],[t[-1],1]]) if two else np.ones((1,1))
      return L@Phi@L.T+np.diag(u)
    def obj(t):
      C=sigma(t); return np.linalg.slogdet(C)[1]+np.trace(np.linalg.solve(C,S))-logdet-p
    init=np.r_[np.full(p,.75),np.full(p,.45),[.75] if two else []];bounds=[(.001,1.5)]*p+[(.005,2)]*p+([(-.99,.999)] if two else [])
    fit=optimize.minimize(obj,init,method='L-BFGS-B',bounds=bounds,options={'maxiter':2000,'ftol':1e-12});C=sigma(fit.x); dof=p*(p+1)//2-len(init)
    chi=(n-1)*fit.fun; ch0=-(n-1)*logdet;df0=p*(p-1)//2
    return dict(sample=name,model='Correlated two-factor' if two else 'One-factor',converged=fit.success,chi_square=chi,df=dof,rmsea=np.sqrt(max((chi-dof)/(dof*(n-1)),0)),cfi=1-max(chi-dof,0)/max(ch0-df0,chi-dof,1e-10),srmr=np.sqrt(np.mean((S-C)[np.tril_indices(p)]**2)),aic_relative=chi+2*len(init),factor_correlation=fit.x[-1] if two else np.nan)
  cfa.extend([fit(False),fit(True)])
save('Measurement',measure);save('Item Summary',summaries);save('Correlations',cors);save('HTMT',ht);save('Measurement Models',cfa)
terms={'Level':['L'],'Additive':['L','D'],'Intensity curvature':['L','D','L2'],'Surface':['L','D','L2','LD','D2'],'Capability':['C'],'Level and capability':['L','C'],'Additive and capability':['L','D','C'],'Surface and capability':['L','D','L2','LD','D2','C']}
def vars(f):
  l=(f.Exploration+f.Exploitation)/2-.5;d=(f.Exploration-f.Exploitation)/2
  return pd.DataFrame({'Intercept':1.,'L':l,'D':d,'L2':l*l,'LD':l*d,'D2':d*d,'C':f.Capability-.5},index=f.index)
def ols(X,y):
  b=np.linalg.lstsq(X,y,rcond=None)[0];res=y-X@b;inv=np.linalg.pinv(X.T@X);h=np.sum((X@inv)*X,axis=1)
  cov=inv@((X*(res/np.maximum(1-h,1e-9))[:,None]).T@(X*(res/np.maximum(1-h,1e-9))[:,None]))@inv
  r2=1-np.sum(res**2)/np.sum((y-y.mean())**2)
  return b,cov,r2,res
def design(v,t): return v[['Intercept']+t].to_numpy(float)
def contrast(b,cov,labels,L,name,df):
  def row(l,d):return np.array([{'Intercept':1,'L':l,'D':d,'L2':l*l,'LD':l*d,'D2':d*d,'C':0}.get(k,0) for k in labels])
  w={'Level increase':row(L+.1,0)-row(L,0),'Balance vs exploration tilt':row(L,0)-row(L,.1),'Balance vs exploitation tilt':row(L,0)-row(L,-.1),'Balance vs average tilt':row(L,0)-(row(L,.1)+row(L,-.1))/2,'Exploration vs exploitation tilt':row(L,.1)-row(L,-.1)}[name]
  v=float(w@b);se=np.sqrt(max(float(w@cov@w),0));tc=stats.t.ppf(.975,df)
  return v,se,v-tc*se,v+tc*se
def crows(name,outcome,f,tag,model='Surface and capability'):
  v=vars(f);y=f[outcome].to_numpy();labels=['Intercept']+terms[model];x=design(v,terms[model]);b,cov,r2,_=ols(x,y);l=float(v.L.median());df=len(y)-len(labels)
  res=[]
  for k in ['Level increase','Balance vs exploration tilt','Balance vs exploitation tilt','Balance vs average tilt','Exploration vs exploitation tilt']:
    eff,se,lo,hi=contrast(b,cov,labels,l,k,df)
    res.append(dict(sample=name,outcome=outcome,specification=tag,model=model,contrast=k,level_at=l+.5,estimate=eff,se=se,ci_lower=lo,ci_upper=hi,n=len(y),r_squared=r2))
  return res
co=[];fits=[];cr=[];cv=[];support=[];grid=[]
for name,f,outs in [('Manager survey',fa,['Joint innovation','Radical','Incremental','Speed']),('Indonesian higher education',fb,['Competitive advantage','Broad advantage'])]:
  v=vars(f);L=float(v.L.median())
  for l,d,lab in [(L,0,'Balanced point'),(L+.1,0,'Higher level'),(L,.1,'Exploration tilt'),(L,-.1,'Exploitation tilt')]:
    support.append(dict(sample=name,point=lab,level=l+.5,gap=2*d,neighbourhood_count=int(((abs(v.L-l)<=.1)&(abs(v.D-d)<=.05)).sum())))
  for outcome in outs:
    y=f[outcome].to_numpy()
    for model,t in terms.items():
      x=design(v,t);b,cov,r2,res=ols(x,y);n,p=x.shape;se=np.sqrt(np.diag(cov));crit=stats.t.ppf(.975,n-p)
      for j,label in enumerate(['Intercept']+t):
        co.append(dict(sample=name,outcome=outcome,model=model,term=label,estimate=b[j],se=se[j],ci_lower=b[j]-crit*se[j],ci_upper=b[j]+crit*se[j],p=2*stats.t.sf(abs(b[j]/se[j]),n-p)))
      fits.append(dict(sample=name,outcome=outcome,model=model,n=n,parameters=p,r_squared=r2,adjusted_r_squared=1-(1-r2)*(n-1)/(n-p),rmse=np.sqrt(np.mean(res**2)),condition_number=np.linalg.cond(x)))
      ms=[]
      for seed in range(10):
        pred=np.zeros(n)
        for train,test in KFold(5,shuffle=True,random_state=100+seed).split(x):
          pred[test]=x[test]@np.linalg.lstsq(x[train],y[train],rcond=None)[0]
        ms.append([np.sqrt(np.mean((y-pred)**2)),np.mean(abs(y-pred)),1-np.sum((y-pred)**2)/np.sum((y-y.mean())**2)])
      ms=np.array(ms)
      cv.append(dict(sample=name,outcome=outcome,model=model,rmse=ms[:,0].mean(),rmse_sd=ms[:,0].std(ddof=1),mae=ms[:,1].mean(),oof_r_squared=ms[:,2].mean(),repetitions=10,folds=5))
    for model in ['Surface','Surface and capability']:
      cr.extend(crows(name,outcome,f,'Primary',model))
    if outcome in ['Joint innovation','Competitive advantage']:
      t=terms['Surface and capability'];x=design(v,t);b,cov,r2,res=ols(x,y); cmed=float(v.C.median())
      for e in np.linspace(0,1,41):
        for q in np.linspace(0,1,41):
          l=(e+q)/2-.5;d=(e-q)/2
          count=int(((abs(v.L-l)<=.1)&(abs(v.D-d)<=.05)).sum())
          if count>=10:
            grid.append(dict(sample=name,exploration=e,exploitation=q,prediction=float(np.array([1,l,d,l*l,l*d,d*d,cmed])@b),support_at_least_ten=True))
sensitivity=[]
def sens(label,f,outs,sample):
  for outcome in outs: sensitivity.extend(crows(sample,outcome,f,label))
af=fa.copy();af['Exploration']=af['Competence exploration'];af['Exploitation']=af['Competence exploitation'];sens('Competence scales',af,['Joint innovation'],'Manager survey')
aa=A.copy();aa['Sensing']=keys(19,4);_,af=build(active,aa,7);sens('Reinstate sensing item',af,['Joint innovation'],'Manager survey')
_,af=build(raw,A,7);sens('Include preview',af,['Joint innovation'],'Manager survey')
sens('Exclude dominant coded location',fa.loc[active.Q1!=active.Q1.value_counts().idxmax()],['Joint innovation'],'Manager survey')
bb=B.copy();bb['Exploration']=ext('Y1.',range(1,6));_,ff=build(external,bb,5);sens('Include generic innovation item',ff,['Competitive advantage'],'Indonesian higher education')
sens('Remove repeated answer pattern',fb.loc[~external.duplicated()],['Competitive advantage'],'Indonesian higher education')
sens('Broad advantage measure',fb,['Broad advantage'],'Indonesian higher education')
for name,rows in [('Model Coefficients',co),('Model Fit',fits),('Surface Contrasts',cr),('Predictive Validation',cv),('Support',support),('Surface Grid',grid),('Sensitivity',sensitivity)]: save(name,rows)
print('Run complete',len(active),len(external))
# Additional check of index coherence; alpha of the composite is descriptive.
aux=[]
for label,x,y in [('Strategic activities',za['Exploration'],za['Exploitation']),('Competence activities',za['Competence exploration'],za['Competence exploitation']),('External innovation activities',zb['Exploration'],zb['Exploitation'])]:
 aux.append(dict(measure=label,htmt=htmt(x.to_numpy(),y.to_numpy()),composite_correlation=x.mean(axis=1).corr(y.mean(axis=1))))
save('Scale Alternatives',aux)
print('Innovation index alpha',alpha(pd.concat([za['Radical'],za['Incremental']],axis=1)))
