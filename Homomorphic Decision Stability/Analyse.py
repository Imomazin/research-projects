"""Measured CKKS inference on public tabular benchmarks. No exported microdata or keys."""
from pathlib import Path
import csv, io, json, hashlib, platform, time, os, math, sys, zipfile
os.environ.setdefault('OMP_NUM_THREADS','1')
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
import pandas as pd
import scipy, sklearn, tenseal as ts
from scipy.special import expit, logit
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,balanced_accuracy_score,roc_auc_score,average_precision_score,brier_score_loss,log_loss
R=Path(__file__).resolve().parent
OUT=R/'outputs';OUT.mkdir(exist_ok=True)
RAW=R/'raw';SEED=20261231
CONFIGS={'Compact-low':(4096,[36,20,36],20),'Compact':(4096,[36,30,36],30),'Wide':(8192,[60,40,60],40)}
THRESHOLDS=[.05,.10,.15,.20,.50,.80]
RESULT={}
def record(table,**row):RESULT.setdefault(table,[]).append(row)
def export_all():
 for name,rows in RESULT.items():
  pd.DataFrame(rows).to_csv(OUT/(name+'.csv'),index=False,float_format='%.12g')
def timer():return time.perf_counter_ns()/1e6
def sha(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def load_data():
 cols=['age','workclass','fnlwgt','education','education-num','marital-status','occupation','relationship','race','sex','capital-gain','capital-loss','hours-per-week','native-country','income']
 with zipfile.ZipFile(RAW/'Adult.zip') as z:
  train=pd.read_csv(z.open('adult.data'),names=cols,skipinitialspace=True)
  test=pd.read_csv(z.open('adult.test'),names=cols,skiprows=1,skipinitialspace=True)
 for x in [train,test]:
  for c in x.select_dtypes('object'):x[c]=x[c].str.strip()
  x['income']=x.income.str.rstrip('.')
  assert set(x.income)=={'<=50K','>50K'}
 train_missing=int(train.eq('?').any(axis=1).sum());test_missing=int(test.eq('?').any(axis=1).sum())
 tr,ca=train_test_split(train,test_size=.2,stratify=train.income,random_state=SEED)
 yield 'Adult',tr,ca,test,'income','>50K',['fnlwgt','race','sex'],['sex','race'],dict(raw_train=len(train),raw_test=len(test),unknown_rows_original_train=train_missing,unknown_rows_original_test=test_missing,source='adult.data; adult.test')
 with zipfile.ZipFile(RAW/'Bank Marketing.zip') as z:
  with zipfile.ZipFile(io.BytesIO(z.read('bank-additional.zip'))) as a:
   bank=pd.read_csv(a.open('bank-additional/bank-additional-full.csv'),sep=';')
 assert len(bank)==41188 and set(bank.y)=={'yes','no'}
 n=len(bank);a=int(n*.64);b=int(n*.8)
 bank['age group']=pd.cut(bank.age,[0,29,49,64,120],labels=['Under 30','30 to 49','50 to 64','65 or older']).astype(str)
 yield 'Bank',bank.iloc[:a],bank.iloc[a:b],bank.iloc[b:],'y','yes',['duration','age group'],['age group'],dict(raw_train=b,raw_test=n-b,unknown_rows_original_train=int(bank.iloc[:b].eq('unknown').any(axis=1).sum()),unknown_rows_original_test=int(bank.iloc[b:].eq('unknown').any(axis=1).sum()),source='bank-additional-full.csv in source order')
def make_data(name,tr,ca,te,target,pos,exclude,groups,source):
 features=[c for c in tr.columns if c not in [target]+exclude]
 nums=list(tr[features].select_dtypes('number').columns);cats=[c for c in features if c not in nums]
 pre=ColumnTransformer([('numeric',StandardScaler(),nums),('category',OneHotEncoder(handle_unknown='ignore',sparse_output=False),cats)],sparse_threshold=0)
 X=pre.fit_transform(tr[features]);X=np.clip(X,-8,8)
 def transform(d):return np.clip(pre.transform(d[features]),-8,8),d[target].eq(pos).to_numpy(dtype=int)
 y=tr[target].eq(pos).to_numpy(dtype=int); XC,YC=transform(ca);XT,YT=transform(te)
 model=LogisticRegression(C=1,solver='lbfgs',max_iter=2000,random_state=SEED,tol=1e-7).fit(X,y)
 w=model.coef_.ravel();b=float(model.intercept_[0])
 # Retain all rows, keep known unknown tokens as categories, exclude constant zero weight columns from ciphertext transport.
 active=np.flatnonzero(w!=0);X=X[:,active];XC=XC[:,active];XT=XT[:,active];w=w[active]
 scores=XT@w+b;sc_cal=XC@w+b
 record('Data Audit',dataset=name,**source,training=len(tr),calibration=len(ca),test=len(te),encoded_features=int(len(pre.get_feature_names_out())),active_features=len(w),train_positive=float(y.mean()),calibration_positive=float(YC.mean()),test_positive=float(YT.mean()),excluded='; '.join(exclude),iterations=int(model.n_iter_[0]),test_score_min=float(scores.min()),test_score_max=float(scores.max()))
 record('Model Performance',dataset=name,method='Plaintext',configuration='None',trial=0,**metrics(YT,scores))
 # Independent deterministic sample from calibration; training untouched.
 sample=np.sort(np.random.default_rng(SEED+int(name=='Bank')).choice(len(XC),min(2048,len(XC)),replace=False))
 return X,y,XC[sample],YC[sample],XT,YT,te.reset_index(drop=True),groups,w,b,sc_cal[sample],scores
def metrics(y,s):
 p=expit(s);pred=s>=0
 return dict(n=len(y),accuracy=accuracy_score(y,pred),balanced_accuracy=balanced_accuracy_score(y,pred),auc=roc_auc_score(y,s),average_precision=average_precision_score(y,s),brier=brier_score_loss(y,p),logloss=log_loss(y,p,labels=[0,1]),mean_probability=float(p.mean()),positive_predictions=int(pred.sum()))
def create_context(config,row=False):
 n,mod,scale=CONFIGS[config];t=timer()
 client=ts.context(ts.SCHEME_TYPE.CKKS,poly_modulus_degree=n,coeff_mod_bit_sizes=mod,n_threads=1)
 client.global_scale=2**scale
 if row:client.generate_galois_keys()
 public=client.serialize(save_public_key=True,save_secret_key=False,save_galois_keys=row,save_relin_keys=False)
 server=ts.context_from(public,n_threads=1)
 assert not server.has_secret_key() and client.has_secret_key()
 return client,server,len(public),timer()-t
def make_batch(client,server,X,w,b,row=False):
 start=timer()
 # In column packing, slot i of each vector corresponds to record i.
 if row: messages=[ts.ckks_vector(client,X[0].tolist()).serialize()]
 else:messages=[ts.ckks_vector(client,X[:,j].tolist()).serialize() for j in range(X.shape[1])]
 enc=timer()-start
 t=timer()
 if row:r=ts.ckks_vector_from(server,messages[0]).dot(w.tolist())+b
 else:
  r=None
  for j,wire in enumerate(messages):
   ct=ts.ckks_vector_from(server,wire)*float(w[j])
   r=ct if r is None else r+ct
  r=r+b
 out=r.serialize();server_ms=timer()-t;t=timer()
 pred=np.asarray(ts.ckks_vector_from(client,out).decrypt())[:len(X)]
 decr=timer()-t
 assert len(pred)==len(X) and np.isfinite(pred).all()
 clear=[]
 for _ in range(20):
  t=timer();_z=X@w+b;clear.append(timer()-t)
 return pred,dict(rows=len(X),input_ciphertexts=len(messages),output_ciphertexts=1,input_bytes=sum(map(len,messages)),output_bytes=len(out),plain_input_bytes=X.size*8,plain_compute_ms=float(np.median(clear)),encrypt_ms=enc,server_ms=server_ms,decrypt_ms=decr,total_ms=enc+server_ms+decr)
def evaluate_encryption(name,config,phase,trial,X,w,b,packed=None,quantized=False):
 n,mod,s=CONFIGS[config];client,server,public_len,setup=create_context(config)
 record('Context Setup',dataset=name,configuration=config,phase=phase,trial=trial,layout='Column',quantized=quantized,degree=n,coefficient_bits=';'.join(map(str,mod)),sum_bits=sum(mod),scale_bits=s,slots=n//2,public_context_bytes=public_len,context_setup_ms=setup)
 S=[];batch=packed or n//2
 for j in range(0,len(X),batch):
  a=X[j:j+batch];sc,stat=make_batch(client,server,a,w,b)
  S.append(sc)
  record('Batch Results',dataset=name,configuration=config,phase=phase,trial=trial,layout='Column',quantized=quantized,batch=j//batch+1,**stat)
 del client,server
 return np.concatenate(S)
def err_summary(name,config,phase,trial,actual,baseline,quantized=False):
 err=np.abs(actual-baseline)
 record('Error Summary',dataset=name,configuration=config,phase=phase,trial=trial,quantized=quantized,n=len(err),mean_abs=float(err.mean()),rmse=float(np.sqrt(np.mean(err**2))),p50=float(np.quantile(err,.5)),p95=float(np.quantile(err,.95)),p99=float(np.quantile(err,.99)),maximum=float(err.max()),mean_signed=float((actual-baseline).mean()))
 return err
def decisions(name,config,trial,y,actual,baseline,guard,te,groups,quantized=False):
 record('Model Performance',dataset=name,method='CKKS quantized' if quantized else 'CKKS',configuration=config,trial=trial,**metrics(y,actual))
 for th in THRESHOLDS:
  cutoff=float(logit(th));p=baseline>=cutoff;q=actual>=cutoff;dis=p!=q;acc=np.abs(actual-cutoff)>guard
  record('Decision Agreement',dataset=name,configuration=config,trial=trial,quantized=quantized,threshold=th,n=len(y),base_positive=int(p.sum()),encrypted_positive=int(q.sum()),flips=int(dis.sum()),negative_to_positive=int((~p&q).sum()),positive_to_negative=int((p&~q).sum()),base_accuracy=float(np.mean(p==y)),encrypted_accuracy=float(np.mean(q==y)),base_true_positive=int((p&(y==1)).sum()),encrypted_true_positive=int((q&(y==1)).sum()),base_false_positive=int((p&(y==0)).sum()),encrypted_false_positive=int((q&(y==0)).sum()),guard_radius=guard,accepted=int(acc.sum()),deferred=int((~acc).sum()),accepted_flips=int((acc&dis).sum()),deferred_flips=int((~acc&dis).sum()),error_exceeds_guard=int((np.abs(actual-baseline)>guard).sum()))
  for group in groups:
   for val in sorted(te[group].unique()):
    mask=te[group].to_numpy()==val
    if mask.sum()<30:continue
    record('Subgroup Agreement',dataset=name,configuration=config,trial=trial,quantized=quantized,threshold=th,group=group,value=str(val),n=int(mask.sum()),base_positive=int((mask&p).sum()),encrypted_positive=int((mask&q).sum()),flips=int((mask&dis).sum()),deferred=int((mask&~acc).sum()),accepted_flips=int((mask&acc&dis).sum()),base_accuracy=float(np.mean(p[mask]==y[mask])),encrypted_accuracy=float(np.mean(q[mask]==y[mask])))
 for q in [.05,.1,.2]:
  k=math.ceil(q*len(y));i=np.argsort(-baseline,kind='stable')[:k];j=np.argsort(-actual,kind='stable')[:k];ss=np.sort(actual)[::-1];gap=ss[k-1]-ss[k]
  changed=k-len(np.intersect1d(i,j))
  record('Top K',dataset=name,configuration=config,trial=trial,quantized=quantized,capacity=q,n=len(y),selected=k,changed=changed,overlap=k-changed,base_observed_positive=int(y[i].sum()),encrypted_observed_positive=int(y[j].sum()),encrypted_boundary_gap=float(gap),twice_guard=2*guard,gap_exceeds_twice_guard=bool(gap>2*guard))
def quantized(X,w,b,frac):
 k=2.**frac;return np.round(X*k)/k,np.round(w*k)/k,float(np.round(b*k)/k)
def pack_bench(name,X,w,b):
 cfg='Compact';client,server,public_len,setup=create_context(cfg)
 record('Context Setup',dataset=name,configuration=cfg,phase='Packing',trial=0,layout='Column',quantized=False,degree=4096,coefficient_bits='36;30;36',sum_bits=102,scale_bits=30,slots=2048,public_context_bytes=public_len,context_setup_ms=setup)
 for trial in range(1,4):
  for rows in [1,16,128,512,2048]:
   a=X[:rows];out,stat=make_batch(client,server,a,w,b)
   record('Packing',dataset=name,configuration=cfg,trial=trial,layout='Column',max_abs_error=float(np.max(abs(out-(a@w+b)))),**stat)
 del client,server
 client,server,public_len,setup=create_context(cfg,row=True)
 record('Context Setup',dataset=name,configuration=cfg,phase='Packing',trial=0,layout='Row',quantized=False,degree=4096,coefficient_bits='36;30;36',sum_bits=102,scale_bits=30,slots=2048,public_context_bytes=public_len,context_setup_ms=setup)
 for j in range(30):
  a=X[j:j+1];out,stat=make_batch(client,server,a,w,b,row=True)
  record('Packing',dataset=name,configuration=cfg,trial=j+1,layout='Row',max_abs_error=float(np.max(abs(out-(a@w+b)))),**stat)
 del client,server
def main():
 for (name,tr,ca,te,target,pos,exclude,groups,source) in load_data():
  X,y,XC,YC,XT,YT,te,groups,w,b,cal,base=make_data(name,tr,ca,te,target,pos,exclude,groups,source)
  print('Dataset',name,X.shape,XC.shape,XT.shape,flush=True)
  for cfg in CONFIGS:
   s=evaluate_encryption(name,cfg,'Calibration',0,XC,w,b)
   e=err_summary(name,cfg,'Calibration',0,s,cal)
   guard=float(e.max()*1.25+1e-9)
   record('Guard Calibration',dataset=name,configuration=cfg,quantized=False,calibration_n=len(e),calibration_max=float(e.max()),multiplier=1.25,guard=guard)
   for trial in [1,2]:
    s=evaluate_encryption(name,cfg,'Test',trial,XT,w,b)
    e=err_summary(name,cfg,'Test',trial,s,base)
    decisions(name,cfg,trial,YT,s,base,guard,te,groups)
    print(name,cfg,trial,'max',e.max(),'flips@.5',int(((s>=0)!=(base>=0)).sum()),flush=True)
   export_all()
  # Fractional fixed-point rounding sensitivity, not a bit-width claim and not encryption.
  for frac in [4,8,12]:
   qx,qw,qb=quantized(XT,w,b,frac);z=qx@qw+qb;dq=qx-XT;dw=qw-w
   bound=np.abs(dq)@np.abs(w)+np.abs(XT)@np.abs(dw)+np.abs(dq)@np.abs(dw)+abs(qb-b)
   assert np.all(np.abs(z-base)<=bound+1e-10)
   for th in THRESHOLDS:
    cut=logit(th);flip=(z>=cut)!=(base>=cut);cert=np.abs(z-cut)>bound
    assert not (cert&flip).any()
    record('Quantization',dataset=name,fractional_bits=frac,threshold=th,n=len(z),flips=int(flip.sum()),certified=int(cert.sum()),certified_flips=int((cert&flip).sum()),max_abs_error=float(np.max(abs(z-base))),mean_abs_error=float(np.mean(abs(z-base))),max_bound=float(bound.max()),mean_bound=float(bound.mean()),accuracy=float(np.mean((z>=cut)==YT)))
   if frac==8:
    qcal,qcw,qcb=quantized(XC,w,b,frac);zc=qcal@qcw+qcb
    out=evaluate_encryption(name,'Wide','Calibration',0,qcal,qcw,qcb,quantized=True)
    err=err_summary(name,'Wide','Calibration',0,out,zc,True);guard=float(np.max(err)*1.25+1e-9)
    record('Guard Calibration',dataset=name,configuration='Wide',quantized=True,calibration_n=len(err),calibration_max=float(err.max()),multiplier=1.25,guard=guard)
    out=evaluate_encryption(name,'Wide','Test',1,qx,qw,qb,quantized=True)
    err_summary(name,'Wide','Test',1,out,z,True)
    decisions(name,'Wide',1,YT,out,z,guard,te,groups,True)
    err_summary(name,'Wide','Test vs original',1,out,base,True)
  pack_bench(name,XC,w,b)
  export_all()
 meta=dict(seed=SEED,python=sys.version,platform=platform.platform(),processor=platform.processor(),machine=platform.machine(),logical_cpu=os.cpu_count(),packages={'tenseal':ts.__version__,'numpy':np.__version__,'pandas':pd.__version__,'scikit-learn':sklearn.__version__,'scipy':scipy.__version__},crypto_randomness='fresh probabilistic encryption and fresh contexts; timing and last digits vary',n_threads=1,input_hashes={f.name:sha(f) for f in sorted(RAW.glob('*.zip'))},configurations=CONFIGS)
 try:
  meta['cpu_model']=next(x.split(':',1)[1].strip() for x in open('/proc/cpuinfo') if x.startswith('model name'))
  for f in ['cpu.max','memory.max']:
   p=Path('/sys/fs/cgroup')/f
   if p.exists():meta[f]=p.read_text().strip()
 except Exception:pass
 (OUT/'Run Environment.json').write_text(json.dumps(meta,indent=2))
 print('Completed',flush=True)
if __name__=='__main__':main()
