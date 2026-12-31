"""Cross-retailer continuity measurement with prospective time blocks.
Python 3.11+, see Requirements.txt. Run from project directory.
Supply the public source files in raw/ (see README). No microdata are exported.
All policy metrics describe observed purchases, not causal treatment response.
"""
from pathlib import Path
import json, math, hashlib, argparse, warnings
import numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, average_precision_score, log_loss, brier_score_loss
from scipy.special import logit
from sklearn import __version__ as skversion
warnings.filterwarnings('ignore', category=RuntimeWarning)
R=Path(__file__).resolve().parent
RAW=R/'raw';OUT=R/'outputs';OUT.mkdir(exist_ok=True)
START={'Synerise':pd.Timestamp('2022-06-24'),'UCI':pd.Timestamp('2009-12-02')}
END={'Synerise':pd.Timestamp('2022-12-08'),'UCI':pd.Timestamp('2011-12-09')}
SEED=20261231
BASE=['recency','log_freq','log_sku','log_sku_days']
SPAN=BASE+['span']
CADENCE=SPAN+['log_gap','regularity','overdue','has_three']
def export(d,name):
    d=pd.DataFrame(d) if not isinstance(d,pd.DataFrame) else d
    d.to_csv(OUT/name,index=False,float_format='%.8f')
def prepare():
    p=pd.read_parquet(RAW/'product_buy.parquet')
    m=pd.read_parquet(RAW/'product_properties.parquet',columns=['sku','category','price'])
    p['day']=pd.to_datetime(p.timestamp).dt.normalize()
    cat=p[['sku']].drop_duplicates().merge(m,on='sku',how='left',validate='1:1')
    s=p[['client_id','day','sku']].rename(columns={'client_id':'id'}).drop_duplicates()
    s['sku']=s.sku.astype(str)
    if not (RAW/'UCI Raw.parquet').exists():
        from zipfile import ZipFile
        import io
        z=ZipFile(RAW/'Online Retail Two.zip')
        x=pd.ExcelFile(io.BytesIO(z.read('online_retail_II.xlsx')))
        u=pd.concat([pd.read_excel(x,sheet_name=n) for n in x.sheet_names],ignore_index=True)
        u['Invoice']=u['Invoice'].astype('string');u['StockCode']=u['StockCode'].astype('string');u['Description']=u['Description'].astype('string')
        u.to_parquet(RAW/'UCI Raw.parquet',index=False)
    else:u=pd.read_parquet(RAW/'UCI Raw.parquet')
    uq=u.copy();u['day']=pd.to_datetime(u.InvoiceDate).dt.normalize()
    ok=u['Customer ID'].notna() & u.StockCode.notna() & u.day.notna() & (u.Quantity>0) & (u.Price>0) & ~u.Invoice.astype(str).str.upper().str.startswith('C')
    u=u.loc[ok].copy();u['gross']=u.Quantity*u.Price
    u['id']=u['Customer ID'].astype('int64')
    u['sku']=u.StockCode.astype(str)
    u_day=u[['id','day','sku','gross']].groupby(['id','day','sku'],as_index=False,sort=False).gross.sum()
    audit=[dict(dataset='Synerise',raw_rows=len(p),raw_customers=p.client_id.nunique(),clean_rows=len(s),clean_customers=s.id.nunique(),distinct_raw_event_duplicates=int(p.duplicated(['client_id','timestamp','sku']).sum()),first=str(p.timestamp.min()),last=str(p.timestamp.max()),sku=p.sku.nunique(),categories=cat.category.nunique(),price_buckets=m.price.nunique(),unmatched_sku=int(cat.category.isna().sum())),
           dict(dataset='UCI',raw_rows=len(uq),raw_customers=uq['Customer ID'].nunique(),valid_positive_line_rows=len(u),clean_rows=len(u_day),clean_customers=u_day.id.nunique(),first=str(uq.InvoiceDate.min()),last=str(uq.InvoiceDate.max()),sku=u_day.sku.nunique(),missing_customer_rows=int(uq['Customer ID'].isna().sum()),excluded_rows=int(len(uq)-len(u)))]
    export(audit,'Source Audit.csv')
    del p,m,uq,u,cat
    return {'Synerise':s,'UCI':u_day}
def frame(d,a,b,c,block):
    past=d[(d.day>=a)&(d.day<b)].copy()
    future=d[(d.day>=b)&(d.day<c)].copy()
    day=past[['id','day']].drop_duplicates().sort_values(['id','day'])
    day['gap']=day.groupby('id',sort=False).day.diff().dt.days
    gp=day.groupby('id',sort=False)
    f=gp.day.agg(['min','max','count']).rename(columns={'min':'first','max':'last','count':'freq'})
    g=gp.gap.agg(['mean','median','std'])
    f=f.join(g);f['span']=(f['last']-f['first']).dt.days
    f['recency']=(b-f['last']).dt.days
    f['has_three']=(f.freq>=3).astype(int)
    f['regularity']=np.where(f.freq>=3,1-np.minimum(f['std'].fillna(0)/f['mean'].fillna(1)/3,1),0)
    f['log_gap']=np.log1p(f['median'].fillna(0))
    f['overdue']=np.where(f.freq>=2,np.minimum(f.recency/f['median'].fillna(1),30),0)
    q=past.groupby('id',sort=False).sku.agg(['nunique','size']).rename(columns={'nunique':'skus','size':'sku_days'})
    f=f.join(q)
    f['log_freq']=np.log1p(f.freq);f['log_sku']=np.log1p(f.skus);f['log_sku_days']=np.log1p(f.sku_days)
    f['future_days']=future[['id','day']].drop_duplicates().groupby('id').size().reindex(f.index,fill_value=0)
    f['future_skus']=future.groupby('id').sku.nunique().reindex(f.index,fill_value=0)
    f['returned']=(f.future_days>0).astype(int)
    if 'gross' in past:
        f['gross']=past.groupby('id').gross.sum().reindex(f.index,fill_value=0)
        f['future_gross']=future.groupby('id').gross.sum().reindex(f.index,fill_value=0)
        f['log_gross']=np.log1p(f.gross)
    f['block']=block;f['start']=str(a.date());f['cutoff']=str(b.date());f['end']=str(c.date())
    return f.reset_index()
def build_blocks(name,d,base,horizon):
    out=[]
    a=START[name]; i=1
    while a+pd.Timedelta(days=base+horizon)<=END[name]:
        b=a+pd.Timedelta(days=base);c=b+pd.Timedelta(days=horizon)
        f=frame(d,a,b,c,i);out.append(f)
        print(name,base,horizon,i,len(f),round(f.returned.mean(),4),flush=True)
        a=c;i+=1
    return pd.concat(out,ignore_index=True)
def fit(d,cols,model):
    if model=='HGB':
        m=HistGradientBoostingClassifier(max_iter=120,max_leaf_nodes=15,learning_rate=.08,l2_regularization=1.0,min_samples_leaf=60,early_stopping=False,random_state=SEED)
    else:m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500,C=1,random_state=SEED))
    m.fit(d[cols],d.returned);return m
def score(y,p):
    p=np.clip(p,1e-7,1-1e-7)
    return dict(auc=roc_auc_score(y,p),ap=average_precision_score(y,p),brier=brier_score_loss(y,p),logloss=log_loss(y,p),mean_probability=np.mean(p))
def screen(y,p,q=.10):
    # Stable tie-breaking by row order; counts equal within each comparison.
    n=max(1,math.ceil(len(y)*q));ix=np.argsort(-np.asarray(p),kind='stable')[:n]
    yr=np.asarray(y);k=yr[ix].sum()
    return set(ix.tolist()),dict(selected=n,returns=int(k),precision=k/n,recall=k/yr.sum() if yr.sum() else np.nan)
def ci_brier(g,p,q):
    y=g.returned.to_numpy();delta=(y-p)**2-(y-q)**2
    mu=delta.mean();res=pd.DataFrame({'id':g.id,'v':delta-mu}).groupby('id').v.sum()
    G=len(res);se=np.sqrt(G/(G-1)*np.sum(res**2))/len(delta) if G>1 else np.nan
    return mu,mu-1.96*se,mu+1.96*se,G
def evaluate(blocks,setup='Primary'):
    rows=[];contrasts=[];policies=[];policy_window=[];groups=[];predict_cache={}
    for name,d in blocks.items():
        nblock=d.block.max();split=1 if name=='Synerise' else nblock//2
        train=d[d.block<=split].copy();test=d[d.block>split].copy().reset_index(drop=True)
        for alg in ('HGB','Logistic') if setup=='Primary' else ('HGB',):
            specs={'Activity':BASE,'Span':SPAN,'Cadence':CADENCE}
            if name=='UCI' and setup=='Primary':specs.update({'RFM activity':BASE+['log_gross'],'RFM cadence':CADENCE+['log_gross']})
            predictions={}
            for key,cols in specs.items():
                model=fit(train,cols,alg)
                prob=model.predict_proba(test[cols])[:,1]
                predictions[key]=prob
                if alg=='HGB' and key in ('Activity','Cadence'):predict_cache[(name,key)]=model
                for population,mask in [('All',np.ones(len(test),bool)),('Repeat',test.freq.ge(2).to_numpy()),('At least three',test.freq.ge(3).to_numpy())]:
                    if mask.sum() and test.loc[mask,'returned'].nunique()==2:
                        rows.append(dict(setup=setup,dataset=name,algorithm=alg,model=key,population=population,n_train=len(train),n_test=int(mask.sum()),prevalence=test.loc[mask,'returned'].mean(),**score(test.loc[mask,'returned'],prob[mask])))
                if alg=='HGB':
                    for b,g in test.groupby('block'):
                        ix=g.index
                        if g.returned.nunique()>1:groups.append(dict(setup=setup,dataset=name,block=b,model=key,n=len(g),prevalence=g.returned.mean(),**score(g.returned,prob[ix])))
            for b,c in [('Activity','Span'),('Span','Cadence'),('Activity','Cadence'),('RFM activity','RFM cadence')]:
                if b not in predictions or c not in predictions:continue
                for population,mask in [('All',np.ones(len(test),bool)),('Repeat',test.freq.ge(2).to_numpy()),('At least three',test.freq.ge(3).to_numpy())]:
                    g=test.loc[mask]
                    if g.returned.nunique()!=2:continue
                    bp,cp=predictions[b][mask],predictions[c][mask]
                    delta,low,high,G=ci_brier(g,bp,cp)
                    contrasts.append(dict(setup=setup,dataset=name,algorithm=alg,population=population,from_model=b,to_model=c,n=len(g),customers=G,auc_gain=roc_auc_score(g.returned,cp)-roc_auc_score(g.returned,bp),brier_reduction=delta,low=low,high=high,logloss_reduction=log_loss(g.returned,bp)-log_loss(g.returned,cp)))
                if alg=='HGB' and (b,c) in [('Activity','Cadence'),('RFM activity','RFM cadence')]:
                    for q in (.05,.10,.20):
                        ii,x=screen(test.returned,predictions[b],q);jj,z=screen(test.returned,predictions[c],q)
                        policies.append(dict(setup=setup,dataset=name,from_model=b,to_model=c,coverage=q,n=len(test),selected=x['selected'],base_returns=x['returns'],cadence_returns=z['returns'],base_precision=x['precision'],cadence_precision=z['precision'],base_recall=x['recall'],cadence_recall=z['recall'],common_selected=len(ii&jj),changed_selected=len(ii-jj)))
                        # Capacity is imposed separately at every future landmark, not pooled through time.
                        for block,g in test.groupby('block',sort=True):
                            i=g.index.to_numpy();yi=g.returned.to_numpy()
                            vi,xx=screen(yi,predictions[b][i],q);vj,zz=screen(yi,predictions[c][i],q)
                            rec=dict(setup=setup,dataset=name,block=block,from_model=b,to_model=c,coverage=q,n=len(g),selected=xx['selected'],base_returns=xx['returns'],cadence_returns=zz['returns'],base_precision=xx['precision'],cadence_precision=zz['precision'],base_recall=xx['recall'],cadence_recall=zz['recall'],common_selected=len(vi&vj),changed_selected=len(vi-vj))
                            if 'future_gross' in g:
                                rec.update(base_future_gross=float(g.future_gross.iloc[sorted(vi)].sum()),cadence_future_gross=float(g.future_gross.iloc[sorted(vj)].sum()))
                            policy_window.append(rec)
    return rows,contrasts,policies,policy_window,groups,predict_cache
def main():
    data=prepare()
    # Original split, reconstructed without interpreting price buckets as money.
    s=data['Synerise'];a=pd.Timestamp('2022-06-23');b=pd.Timestamp('2022-10-13');c=pd.Timestamp('2022-12-09')
    h=frame(s,a,b,c,0)
    scale=lambda x:(x-x.min())/(x.max()-x.min()) if x.max()>x.min() else x*0
    h['sii']=(scale(h.freq)+scale(h.span)+h.regularity)/3
    summary={'baseline_customers':len(h),'return_share':h.returned.mean(),'one_day_share':h.freq.eq(1).mean(),'sii_mean':h.sii.mean(),'sii_median':h.sii.median(),'sii_upper_quartile':h.sii.quantile(.75),'sii_above_03':h.sii.gt(.3).mean(),'sii_return_spearman':h[['sii','returned']].corr(method='spearman').iloc[0,1],'sii_future_sku_spearman':h[['sii','future_skus']].corr(method='spearman').iloc[0,1]}
    export([summary],'Original Split Audit.csv')
    export(h.groupby(pd.cut(h.sii,[-1,0,.1,.3,.6,1],include_lowest=True),observed=True).agg(customers=('id','size'),return_share=('returned','mean'),mean_future_days=('future_days','mean'),mean_future_skus=('future_skus','mean')).reset_index().rename(columns={'sii':'sii_band'}),'Original Index Bands.csv')
    primary={name:build_blocks(name,d,56,21) for name,d in data.items()}
    windows=[]
    for name,d in primary.items():
        for block,g in d.groupby('block'):
            windows.append(dict(dataset=name,block=block,split='Train' if block<=(1 if name=='Synerise' else int(d.block.max())//2) else 'Test',start=g.start.iloc[0],cutoff=g.cutoff.iloc[0],end_exclusive=g.end.iloc[0],customers=len(g),repeat_share=g.freq.ge(2).mean(),three_share=g.freq.ge(3).mean(),prevalence=g.returned.mean(),avg_freq=g.freq.mean(),avg_skus=g.skus.mean()))
    export(windows,'Window Register.csv')
    rows,contrasts,policies,pw,groups,models=evaluate(primary)
    sensitivity={name:build_blocks(name,d,42,21) for name,d in data.items()}
    srows,sc,sp,sw,sg,_=evaluate(sensitivity,'Six-week baseline')
    export(rows+srows,'Model Performance.csv');export(contrasts+sc,'Model Contrasts.csv');export(policies+sp,'Screening Policies.csv');export(pw+sw,'Window Screening.csv');export(groups+sg,'Block Performance.csv')
    transfers=[]
    for src,dst in [('Synerise','UCI'),('UCI','Synerise')]:
        d=primary[dst];test=d[d.block>(1 if dst=='Synerise' else int(d.block.max())//2)].reset_index(drop=True)
        for key,cols in [('Activity',BASE),('Cadence',CADENCE)]:
            p=models[(src,key)].predict_proba(test[cols])[:,1]
            transfers.append(dict(train_site=src,test_site=dst,model=key,n=len(test),prevalence=test.returned.mean(),**score(test.returned,p)))
    export(transfers,'Cross Retailer Transfer.csv')
    # Behavioural regularity within frequency and elapsed-time strata; not causal.
    bands=[]
    for name,d in primary.items():
        g=d[(d.block>(1 if name=='Synerise' else int(d.block.max())//2)) & (d.freq>=3)].copy()
        g['freq_band']=pd.cut(g.freq,[2,3,5,10,np.inf],labels=['3','4-5','6-10','11+'])
        g['recency_band']=pd.cut(g.recency,[0,7,14,28,56],labels=['1-7','8-14','15-28','29-56'])
        g['cadence_band']=np.where(g.regularity>=.85,'Higher regularity','Lower regularity')
        res=g.groupby(['freq_band','recency_band','cadence_band'],observed=True).agg(n=('id','size'),returns=('returned','sum'),return_share=('returned','mean'),future_days=('future_days','mean')).reset_index()
        res.insert(0,'dataset',name);bands.append(res)
    matched=pd.concat(bands,ignore_index=True)
    export(matched,'Matched Descriptives.csv')
    agg=[]
    for name,z in matched.groupby('dataset'):
        w=z.pivot(index=['freq_band','recency_band'],columns='cadence_band',values=['n','return_share']).dropna()
        w=w[(w['n']['Higher regularity']>=30)&(w['n']['Lower regularity']>=30)]
        weights=w['n'].min(axis=1)
        diff=w['return_share']['Higher regularity']-w['return_share']['Lower regularity']
        agg.append(dict(dataset=name,strata=len(w),weighted_overlap_n=weights.sum(),weighted_return_difference=(diff*weights).sum()/weights.sum() if weights.sum() else np.nan,positive_strata=int((diff>0).sum()),negative_strata=int((diff<0).sum())))
    export(agg,'Matched Summary.csv')
    summaries=[]
    for name,d in primary.items():
        g=d[d.block>(1 if name=='Synerise' else int(d.block.max())//2)].copy()
        g['freq_band']=pd.cut(g.freq,[0,1,2,5,np.inf],labels=['1','2','3-5','6+'])
        cols={'customers':('id','size'),'return_share':('returned','mean'),'future_days':('future_days','mean'),'future_skus':('future_skus','mean')}
        if name=='UCI':cols.update(gross=('gross','mean'),future_gross=('future_gross','mean'))
        q=g.groupby('freq_band',observed=True).agg(**cols).reset_index();q.insert(0,'dataset',name);summaries.append(q)
    export(pd.concat(summaries,ignore_index=True),'Frequency Segments.csv')
    man={'seed':SEED,'versions':{'pandas':pd.__version__,'numpy':np.__version__,'scikit-learn':skversion},'primary_days':[56,21],'sensitivity_days':[42,21],'input_sha256':{}}
    for n in ['product_buy.parquet','product_properties.parquet','Online Retail Two.zip']:
        man['input_sha256'][n]=hashlib.sha256((RAW/n).read_bytes()).hexdigest()
    (OUT/'Run Summary.json').write_text(json.dumps(man,indent=2)+'\n')
if __name__=='__main__':main()
