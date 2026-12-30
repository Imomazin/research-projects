"""Reproducible experimental extension; see protocol.md. Public benchmark only."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import argparse, hashlib, math, json, time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np,pandas as pd
from scipy.special import expit,gammaln,logsumexp
from scipy.stats import t
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score,brier_score_loss,roc_curve
import legacy_controlled as LC
import legacy_fixed as LF
DATA=Path('inputs/taiwan.xls')
assert hashlib.sha256(DATA.read_bytes()).hexdigest()=='30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933'
RAW=pd.read_excel(DATA,sheet_name='Data',header=1)
X=RAW.drop(columns=['ID','default payment next month']).to_numpy(float)
Y=RAW['default payment next month'].to_numpy(int)
IDS=RAW.ID.to_numpy(int); LIM=RAW.LIMIT_BAL.to_numpy(float)
assert X.shape==(30000,23) and Y.sum()==6636 and len(set(IDS))==30000
XF,_,_,_=LF.load(str(DATA))
OUT=Path('revision/results'); OUT.mkdir(exist_ok=True,parents=True)
MODES=('D0','D0C','normmatched','D2')
def rng(seed,stream):return np.random.default_rng(np.random.SeedSequence([int(seed),stream]))
def make(seed,cond,design):
    if design=='original_like':
        tr,te=train_test_split(np.arange(len(Y)),test_size=.2,stratify=Y,random_state=seed)
        mu=X[tr].mean(0); sd=X[tr].std(0); sd[sd==0]=1
        xx=(X-mu)/sd
        _,edges=pd.qcut(LIM[tr],5,retbins=True,duplicates='drop')
        seg=np.searchsorted(edges[1:-1],LIM,side='left')
        aux=np.array([],int)
    else:
        tr,aux,te=LF.partitions(XF,Y,LIM,IDS,seed)
        xx=XF; seg=np.searchsorted(LF.EDGES,LIM,side='right')
    allowed=tr.copy()
    if cond=='C2':
        r=rng(seed,12)
        keep=np.ones(len(tr),bool)
        for j,cls,frac in [(0,1,.30),(1,0,.50)]:
            sel=np.where((seg[tr]==j)&(Y[tr]==cls))[0]
            if design=='original_like':
                keep[sel]=False; keep[r.choice(sel,round(frac*len(sel)),replace=False)]=True
            else:
                # per-ID keyed independent retention, stable under deletion of another record
                keep[sel]=[int.from_bytes(hashlib.sha256(f'thin:{seed}:{IDS[tr[i]]}'.encode()).digest()[:8],'big')/2**64<frac for i in sel]
        allowed=tr[keep]
    cl=[allowed[seg[allowed]==j] for j in range(5)]
    return xx,seg,tr,te,aux,cl
def train(xx,cl,seed,mode,design,clip=1.,sigma=1.5,stream=21):
    sample=rng(seed,stream); noise=rng(seed,stream+1)
    w=np.zeros(24); seen=np.zeros(len(Y),bool); n=np.array([len(c) for c in cl])
    qs=np.minimum(1,128/n) if design=='original_like' else np.full(5,.02)
    weights=n/n.sum() if design=='original_like' else np.repeat(.2,5)
    lr=1. if design=='original_like' else .3
    max_norm_resid=0.; clip_hits=total=empty=0; ratios=[]
    for rr in range(50):
        ws=[]
        for ci,ix in enumerate(cl):
            v=w.copy()
            for ss in range(8):
                ii=ix[sample.random(len(ix))<qs[ci]]
                seen[ii]=True; empty+=not len(ii)
                z=xx[ii]; e=expit(z@v[:-1]+v[-1])-Y[ii]
                g=np.c_[z*e[:,None],e]; norms=np.linalg.norm(g,axis=1)
                clip_hits+=int((norms>clip).sum());total+=len(ii)
                gc=(g*np.minimum(1.,clip/np.maximum(norms,1e-30))[:,None]).sum(0)
                gu=g.sum(0); un=np.linalg.norm(gu); cn=np.linalg.norm(gc)
                if mode=='D0':gg=gu
                elif mode=='normmatched':
                    gg=gu*(cn/un) if un>1e-30 else np.zeros_like(gu)
                    # If exact cancellation in unclipped gradient, a direction is undefined.
                    max_norm_resid=max(max_norm_resid,abs(np.linalg.norm(gg)-cn))
                else:gg=gc
                if mode=='D2':gg=gg+noise.normal(0,sigma*clip,size=24)
                if un>1e-30:ratios.append(cn/un)
                gg=gg/128;gg[:-1]+=1e-4*v[:-1];v-=lr*gg
            ws.append(v)
        w=np.average(ws,axis=0,weights=weights)
    return w,seen,dict(n_train=int(n.sum()),n_seen=int(seen.sum()),q_min=float(qs.min()),q_max=float(qs.max()),n_min=int(n.min()),n_max=int(n.max()),client_sizes=';'.join(map(str,n)),client_q=';'.join(f'{v:.12g}' for v in qs),weights=';'.join(f'{v:.12g}' for v in weights),clip_fraction=clip_hits/total,max_norm_residual=max_norm_resid,mean_clipped_unclipped_norm_ratio=np.mean(ratios),empty_steps=empty)
def score(xx,w):return (2*Y-1)*(xx@w[:-1]+w[-1])
def atk(sc,m,n):
    if min(len(m),len(n))==0:return dict(auc=np.nan,adv=np.nan,tpr_1pct=np.nan,tpr_01pct=np.nan,n_member=len(m),n_nonmember=len(n))
    y=np.r_[np.ones(len(m)),np.zeros(len(n))];s=np.r_[sc[m],sc[n]]
    a=roc_auc_score(y,s);fpr,tpr,_=roc_curve(y,s,drop_intermediate=False)
    return dict(auc=a,adv=2*a-1,tpr_1pct=max(tpr[fpr<=.01]),tpr_01pct=max(tpr[fpr<=.001]),n_member=len(m),n_nonmember=len(n))
def choose(seed,member,non,seg):
    r=rng(seed,31); groups=[]; counts=[]
    def add(name,m,n,draw=0):groups.append((name,draw,np.asarray(m,int),np.asarray(n,int)))
    add('unmatched_4000',r.choice(member,min(4000,len(member)),False),r.choice(non,min(4000,len(non)),False))
    ref,ev=train_test_split(non,test_size=.5,stratify=Y[non],random_state=seed)
    for draw in range(5):
        r=rng(seed,32+draw)
        k=min(len(member),len(ev),3000)
        add('ref_disjoint_unmatched',r.choice(member,k,False),r.choice(ev,k,False),draw)
        for typ in ('outcome','segment_outcome'):
            mm=[];nn=[]
            for j in (range(5) if typ=='segment_outcome' else [-1]):
                for cls in (0,1):
                    m=member[(Y[member]==cls)&((seg[member]==j) if j>=0 else True)]
                    n=ev[(Y[ev]==cls)&((seg[ev]==j) if j>=0 else True)]
                    cap=300 if j>=0 else round(3000*np.mean(Y[non]==cls))
                    k=min(len(m),len(n),cap)
                    counts.append(dict(draw=draw,matching=typ,segment=j,outcome=cls,pre_member=len(m),pre_nonmember=len(n),post_member=k,post_nonmember=k))
                    if k:mm.extend(r.choice(m,k,False));nn.extend(r.choice(n,k,False))
            add(typ,mm,nn,draw)
    return groups,counts,ref
def util(w,xx,te):
    p=expit(xx[te]@w[:-1]+w[-1]);y=Y[te];ece=0.
    for j in range(10):
        m=(p>=j/10)&((p<(j+1)/10) if j<9 else (p<=1))
        if m.any():ece+=m.mean()*abs(y[m].mean()-p[m].mean())
    return dict(auc=roc_auc_score(y,p),brier=brier_score_loss(y,p),ece=ece)
def fresh(task):
    seed,cond,design=task;xx,seg,tr,te,aux,cl=make(seed,cond,design)
    us=[]; aa=[];cc=[]; preds={}
    for mode in MODES:
        w,seen,d=train(xx,cl,seed,mode,design)
        us.append(dict(seed=seed,condition=cond,design=design,mode=mode,**d,**util(w,xx,te)))
        preds[mode]=(score(xx,w),seen)
    assert all(np.array_equal(v[1],preds['D2'][1]) for v in preds.values())
    if design=='original_like':
        groups,counts,ref=choose(seed,np.where(preds['D2'][1])[0],te,seg)
        cc=[dict(seed=seed,condition=cond,**c) for c in counts]
        refcl=[ref[seg[ref]==j] for j in range(5)]
        rw,rs,_=train(xx,refcl,seed,'D0C','original_like',stream=91)
        refscore=score(xx,rw)
        assert not np.intersect1d(ref,np.where(preds['D2'][1])[0]).size
        for mode,(sc,seen) in preds.items():
            for name,draw,m,n in groups:
                aa.append(dict(seed=seed,condition=cond,mode=mode,attack='loss',pool=name,draw=draw,**atk(sc,m,n)))
                if name!='unmatched_4000':
                    assert not np.intersect1d(n,ref).size
                    aa.append(dict(seed=seed,condition=cond,mode=mode,attack='reference_gap',pool=name,draw=draw,**atk(sc-refscore,m,n)))
        if cond=='C2':
            # Save score vectors to local output for LiRA, no individual records are published.
            np.savez_compressed(OUT/f'target_{seed}.npz',te=te,seen=preds['D2'][1],seg=seg,**{m:v[0] for m,v in preds.items() if m!='normmatched'})
    return us,aa,cc
def shadow(task):
    seed,mode=task;xx,seg,tr,te,aux,cl=make(seed,'C2','original_like')
    w,seen,_=train(xx,cl,seed,mode,'original_like')
    outmask=np.zeros(len(Y),bool);outmask[te]=True
    return seed,mode,score(xx,w).astype(np.float32),seen,outmask
def bridge(task):
    import legacy_main as LM
    seed,cohort=task
    # Historical main extension replay, not assumed archived main code.
    old=LM.run_one((seed,'C2','D2',1.,False))
    c,xt,yt,limits,edges=LC.base_split(X,Y,list(RAW.drop(columns=['ID','default payment next month']).columns).index('LIMIT_BAL'),seed)
    c=LC.severe(c,np.random.RandomState(seed))
    w=LC.train(c,23,'D2',np.random.RandomState(seed+1))
    mx=np.vstack([v['X'] for v in c]);my=np.concatenate([v['y'] for v in c]);ms=np.concatenate([v['seg'] for v in c]);sn=LC.loss_score(expit(xt@w[:-1]+w[-1]),yt);sm=LC.loss_score(expit(mx@w[:-1]+w[-1]),my)
    _,ev=train_test_split(np.arange(len(yt)),test_size=.5,stratify=yt,random_state=seed)
    r=np.random.RandomState(seed+2)
    mi=r.choice(len(mx),3000,False);ni=r.choice(ev,3000,False)
    adv,tp=LC.adv_and_tpr(sm[mi],sn[ni])
    r=np.random.RandomState(seed+2);m4=r.choice(len(mx),4000,False);n4=r.choice(len(yt),4000,False)
    a4,_=LC.adv_and_tpr(sm[m4],sn[n4])
    r=np.random.RandomState(seed+2);m3=r.choice(len(mx),3000,False);n3=r.choice(len(yt),3000,False)
    a3,_=LC.adv_and_tpr(sm[m3],sn[n3])
    return dict(seed=seed,cohort=cohort,main_extension_replay=old['adv_loss_observed'],main_extension_auc=old['auc'],controlled_refhalf_3000=adv,controlled_all_3000=a3,controlled_all_4000=a4,controlled_auc=roc_auc_score(yt,expit(xt@w[:-1]+w[-1])),main_min_n=old['min_client'],controlled_min_n=min(len(v['y']) for v in c))
def lira(nworkers):
    # 64 shadows per arm with independent seeds, same architecture and sampling protocol.
    tasks=[(s,m) for m in ('D0','D0C','D2') for s in range(300001,300065)]
    scores={m:[] for m in ('D0','D0C','D2')};ins={m:[] for m in scores};outs={m:[] for m in scores}
    with ProcessPoolExecutor(max_workers=nworkers) as ex:
        for i,(seed,m,sc,mi,no) in enumerate(ex.map(shadow,tasks)):
            scores[m].append(sc);ins[m].append(mi);outs[m].append(no)
            if (i+1)%32==0:print('shadow completed',i+1,flush=True)
    rows=[]; details=[]
    # Wait for the preregistered 100 target files, not a partial target cohort.
    while len(list(OUT.glob('target_*.npz')))<100:
        print('waiting for target cohort',len(list(OUT.glob('target_*.npz'))),flush=True);time.sleep(5)
    for m in scores:
        x=np.stack(scores[m]); I=np.stack(ins[m]); O=np.stack(outs[m])
        # Individual means, pooled IN and OUT variance. Masks explicitly exclude severe-dropped examples.
        def fit(mask):
            n=mask.sum(0);mu=np.divide((x*mask).sum(0),n,out=np.zeros(len(Y)),where=n>0)
            ss=((x-mu)**2*mask).sum(0);v=max(float(ss[n>=2].sum()/np.maximum(n[n>=2]-1,0).sum()),1e-8)
            return n,mu,v
        ni,mi,vi=fit(I);no,mo,vo=fit(O);eligible=(ni>=2)&(no>=2)
        details.append(dict(mode=m,shadows=64,eligible=int(eligible.sum()),total=len(Y),in_min=int(ni.min()),out_min=int(no.min()),in_mean=ni.mean(),out_mean=no.mean(),var_in=vi,var_out=vo))
        for f in sorted(OUT.glob('target_*.npz')):
            seed=int(f.stem.split('_')[1]);z=np.load(f);s=z[m]
            ll=.5*np.log(vo/vi)-.5*((s-mi)**2/vi-(s-mo)**2/vo)
            groups,_,_=choose(seed,np.where(z['seen'])[0],z['te'],z['seg'])
            for name,draw,mem,non in groups:
                me=mem[eligible[mem]];ne=non[eligible[non]]
                rows.append(dict(seed=seed,condition='C2',mode=m,attack='online_LiRA_fixed_variance',pool=name,draw=draw,excluded_member=len(mem)-len(me),excluded_nonmember=len(non)-len(ne),**atk(ll,me,ne)))
                # same eligible candidate pool for direct comparison
                rows.append(dict(seed=seed,condition='C2',mode=m,attack='loss_LiRA_eligible',pool=name,draw=draw,excluded_member=len(mem)-len(me),excluded_nonmember=len(non)-len(ne),**atk(s,me,ne)))
    pd.DataFrame(rows).to_csv(OUT/'lira.csv',index=False);pd.DataFrame(details).to_csv(OUT/'lira_shadow_audit.csv',index=False)
def rdp(q,sigma,steps,delta=1e-5):
    aa=np.arange(2,129);vals=[]
    for a in aa:
        k=np.arange(a+1)
        l=gammaln(a+1)-gammaln(k+1)-gammaln(a-k+1)+k*np.log(q)+(a-k)*np.log1p(-q)+k*(k-1)/(2*sigma*sigma)
        vals.append(steps*logsumexp(l)/(a-1))
    vals=np.array(vals);basic=vals+np.log(1/delta)/(aa-1)
    tight=vals-(np.log(delta)+np.log(aa))/(aa-1)+np.log((aa-1)/aa)
    return aa,vals,basic,tight
def account():
    d=pd.read_csv('inputs/main_archive.csv');d=d[(d.dataset=='main matrix')&(d.treatment=='D2')]
    rows=[]
    for idx,a in d.iterrows():
        q=a.q; orders,v,b,ti=rdp(q,1.5,400);i=b.argmin();j=ti.argmin()
        rows.append(dict(seed=int(a.seed),condition=a.condition,q=q,archived=a.epsilon,basic_eps=b[i],basic_order=orders[i],tight_eps=ti[j],tight_order=orders[j],delta=1e-5))
    pd.DataFrame(rows).to_csv(OUT/'historical_accountant_crosscheck.csv',index=False)
    from scipy.optimize import bisect
    rows=[]
    for q in [.02,.033916,.0532]:
        o,v,b,ti=rdp(q,1.5,400); target=b.min()
        def schedule(low):
            _,v1,_,_=rdp(q,2*low,160);_,v2,_,_=rdp(q,low,240)
            return min(v1+v2+np.log(1e5)/(o-1))
        low=bisect(lambda s:schedule(s)-target,.3,5,xtol=1e-10)
        rows.append(dict(q=q,uniform_sigma=1.5,uniform_eps=target,early_sigma=2*low,late_sigma=low,scheduled_eps=schedule(low),tolerance=1e-10,orders='all integers 2-128'))
    pd.DataFrame(rows).to_csv(OUT/'schedule_crosscheck.csv',index=False)
    e=2.41;delta=1e-5;E=np.exp(e)
    print('threshold', (E-1+2*delta)/(E+1),'ROC bound',1-(1-delta)**2/(E+1),'2AUC-1 bound',1-2*(1-delta)**2/(E+1),flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['bridge','fresh','lira','account']);p.add_argument('--workers',type=int,default=7);p.add_argument('--seeds',type=int,default=100);a=p.parse_args()
    if a.mode=='account':account();return
    if a.mode=='lira':lira(a.workers);return
    if a.mode=='bridge':
        ar=pd.read_csv('inputs/main_archive.csv');old=ar[(ar.dataset=='main matrix')&(ar.condition=='C2')&(ar.treatment=='D2')].seed.astype(int).tolist();tasks=[(s,'main_archive') for s in old[:a.seeds]]+[(s,'controlled_archive') for s in range(17286,17286+a.seeds)]
        rows=[]
        with ProcessPoolExecutor(max_workers=a.workers) as ex:
            for i,r in enumerate(ex.map(bridge,tasks)):
                rows.append(r)
                if (i+1)%10==0:print('bridge completed',i+1,flush=True);pd.DataFrame(rows).to_csv(OUT/'bridge.csv',index=False)
        pd.DataFrame(rows).to_csv(OUT/'bridge.csv',index=False)
    else:
        tasks=[(s,c,d) for d in ('original_like','fixed_public') for c in ('C1','C2') for s in range(200001,200001+a.seeds)]
        us=[];aa=[];cc=[]
        with ProcessPoolExecutor(max_workers=a.workers) as ex:
            for i,(u,at,ct) in enumerate(ex.map(fresh,tasks)):
                us.extend(u);aa.extend(at);cc.extend(ct)
                if (i+1)%10==0:
                    print('fresh completed',i+1,'/',len(tasks),flush=True)
                    for name,rows in [('utility',us),('attacks',aa),('matching_counts',cc)]:pd.DataFrame(rows).to_csv(OUT/(name+'.csv'),index=False)
        for name,rows in [('utility',us),('attacks',aa),('matching_counts',cc)]:pd.DataFrame(rows).to_csv(OUT/(name+'.csv'),index=False)
if __name__=='__main__':main()
