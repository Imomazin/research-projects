"""Factorial, stress x noise and independent attack extension. See deep_protocol.md."""
from run import *
from itertools import product, combinations
from scipy.stats import ttest_1samp
from sklearn.metrics import average_precision_score
import sys
O=Path('revision/deep_results');O.mkdir(exist_ok=True)
FACTOR_SEEDS=range(410001,410025); STRESS_SEEDS=range(420001,420021)
SHADOW_SEEDS=range(430001,430129); TARGET_SEEDS=range(440001,440041)
FACTORS=('zscale','adaptive_q','size_weight','high_lr')
SIGMAS=(0.,.75,1.,1.5,2.,3.)
STRESSES=((1.,1.),(.65,.75),(.30,.50),(.10,.25))
def fit_config(xx,cl,seed,mode,q,weight,lr,sigma=0.,stream=21):
    sample=rng(seed,stream); noise=rng(seed,stream+1)
    w=np.zeros(24);seen=np.zeros(len(Y),bool);maxres=0.;hits=steps=0;empty=0
    for _ in range(50):
        ws=[]
        for ci,ix in enumerate(cl):
            v=w.copy()
            for __ in range(8):
                ii=ix[sample.random(len(ix))<q[ci]]
                seen[ii]=1;empty+=int(not len(ii));z=xx[ii]
                e=expit(z@v[:-1]+v[-1])-Y[ii]
                g=np.concatenate((z*e[:,None],e[:,None]),axis=1)
                norms=np.sqrt(np.einsum('ij,ij->i',g,g))
                f=np.minimum(1.,1/np.maximum(norms,1e-30))
                gc=np.einsum('ij,i->j',g,f)
                hits+=int((norms>1).sum());steps+=len(ii)
                if mode=='normmatched':
                    gu=g.sum(axis=0);un=np.linalg.norm(gu);cn=np.linalg.norm(gc)
                    gg=gu*(cn/un) if un>1e-30 else np.zeros_like(gu)
                    maxres=max(maxres,abs(np.linalg.norm(gg)-cn))
                else:gg=gc
                if sigma>0:gg=gg+sigma*noise.normal(size=24)
                gg/=128;gg[:-1]+=1e-4*v[:-1];v-=lr*gg
            ws.append(v)
        w=np.average(ws,axis=0,weights=weight)
    assert np.isfinite(w).all() and maxres<1e-10
    return w,seen,dict(n_seen=int(seen.sum()),n_train=sum(map(len,cl)),n_min=min(map(len,cl)),clip_fraction=hits/steps,max_norm_residual=maxres,empty_steps=empty)
def factors(task):
    seed,bits=task
    xx,seg,tr,te,aux,cl=make(seed,'C1','fixed_public');n=np.array(list(map(len,cl)))
    if bits[0]:
        mu=X[tr].mean(0);sd=X[tr].std(0);sd[sd==0]=1.;xx=(X-mu)/sd
    q=np.minimum(1,128/n) if bits[1] else np.full(5,.02)
    weights=n/n.sum() if bits[2] else np.repeat(.2,5)
    lr=1. if bits[3] else .3
    rows=[];seen=[]
    for mode in ('D0C','normmatched'):
        w,s,d=fit_config(xx,cl,seed,mode,q,weights,lr)
        seen.append(s);rows.append(dict(seed=seed,**dict(zip(FACTORS,bits)),mode=mode,**d,**util(w,xx,te)))
    assert np.array_equal(*seen)
    return rows
def stress(task):
    seed,level=task;xx,seg,tr,te,aux,_=make(seed,'C1','fixed_public')
    probs=STRESSES[level];v=np.array([int.from_bytes(hashlib.sha256(f'thin:{seed}:{IDS[i]}'.encode()).digest()[:8],'big')/2**64 for i in tr])
    keep=np.ones(len(tr),bool)
    for j,cls,frac in ((0,1,probs[0]),(1,0,probs[1])):
        sel=(seg[tr]==j)&(Y[tr]==cls);keep[sel]=v[sel]<frac
    ar=tr[keep];cl=[ar[seg[ar]==j] for j in range(5)]
    rows=[];att=[];sub=[];seen0=None
    for sigma in SIGMAS:
        w,seen,d=fit_config(xx,cl,seed,'D0C',np.full(5,.02),np.repeat(.2,5),.3,sigma)
        if seen0 is not None:assert np.array_equal(seen,seen0)
        else:seen0=seen.copy()
        sc=score(xx,w);p=expit(xx[te]@w[:-1]+w[-1]); a=util(w,xx,te)
        rows.append(dict(seed=seed,stress=level,ret_pos_C0=probs[0],ret_neg_C1=probs[1],sigma=sigma,prevalence=float(Y[ar].mean()),ap=average_precision_score(Y[te],p),**d,**a))
        for j in range(5):
            ii=te[seg[te]==j]; m=Y[ii]
            sub.append(dict(seed=seed,stress=level,sigma=sigma,client=j,n_test=len(ii),positives=int(m.sum()),**util(w,xx,ii)))
        groups,_,_=choose(seed,np.where(seen)[0],te,seg)
        for name,draw,m,n in groups:
            att.append(dict(seed=seed,stress=level,sigma=sigma,pool=name,draw=draw,**atk(sc,m,n)))
    return rows,att,sub
def simulate(kind,workers):
    if kind=='factor':tasks=list(product(FACTOR_SEEDS,product((0,1),repeat=4)));func=factors
    elif kind=='stress':tasks=list(product(STRESS_SEEDS,range(4)));func=stress
    else:raise ValueError(kind)
    a=[];b=[];c=[]
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for i,x in enumerate(ex.map(func,tasks)):
            if kind=='factor':a.extend(x)
            else:
                a.extend(x[0]); b.extend(x[1]);c.extend(x[2])
            if (i+1)%8==0 or i+1==len(tasks):
                print(kind, i+1,'/',len(tasks),flush=True)
                pd.DataFrame(a).to_csv(O/f'{kind}_raw.csv',index=False)
                if b:pd.DataFrame(b).to_csv(O/'stress_attacks.csv',index=False);pd.DataFrame(c).to_csv(O/'stress_clients.csv',index=False)
def newtarget(s):
    xx,seg,tr,te,aux,cl=make(s,'C2','original_like');w,seen,_=train(xx,cl,s,'D2','original_like');return s,score(xx,w),seen,te,seg
def newshadow(s):return shadow((s,'D2'))
def calibr(sc,cal,ev,m):
    # ceiling and strict > ensure empirical calibration FPR <= 1%; evaluate independent set
    k=int(np.floor(.01*len(cal)));thr=np.sort(sc[cal])[-(k+1)]
    return dict(cal_n=len(cal),eval_n=len(ev),mem_n=len(m),cal_fpr=float((sc[cal]>thr).mean()),eval_fpr=float((sc[ev]>thr).mean()),eval_tpr=float((sc[m]>thr).mean()))
def stats_fit(x,mask):
    n=mask.sum(0);mu=np.divide((x*mask).sum(0),n,out=np.zeros(len(Y)),where=n>0)
    ss=((x-mu)**2*mask).sum(0);df=np.maximum(n-1,0)
    pooled=max(float(ss[n>=2].sum()/df[n>=2].sum()),1e-8);shr=np.maximum((ss+8*pooled)/(df+8),1e-8)
    return n,mu,pooled,shr
def attack_experiment(workers):
    shadows=[];targets=[]
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for i,r in enumerate(ex.map(newshadow,SHADOW_SEEDS)):
            shadows.append(r)
            if (i+1)%16==0:print('shadows',i+1,'/128',flush=True)
        for i,r in enumerate(ex.map(newtarget,TARGET_SEEDS)):
            targets.append((*r,'fresh40'))
            if (i+1)%10==0:print('fresh attack targets',i+1,'/40',flush=True)
    for f in sorted(OUT.glob('target_*.npz')):
        seed=int(f.stem.split('_')[-1]);z=np.load(f);targets.append((seed,z['D2'],z['seen'],z['te'],z['seg'],'prior100'))
    assert len(targets)==140
    x=np.stack([r[2] for r in shadows]).astype(float);I=np.stack([r[3] for r in shadows]);N=np.stack([r[4] for r in shadows]);assert not (I&N).any()
    rows=[];aud=[];calrows=[];diag=[];sub=[];neg=[]
    for bank,sl in [('A',slice(0,64)),('B',slice(64,128)),('AB',slice(None))]:
        xx=x[sl];ii=I[sl];nn=N[sl]
        ni,mi,vi,si=stats_fit(xx,ii);no,mo,vo,so=stats_fit(xx,nn)
        valid=(ni>=2)&(no>=2)
        aud.append(dict(bank=bank,n_shadows=len(xx),eligible=int(valid.sum()),min_in=int(ni.min()),min_out=int(no.min()),mean_in=ni.mean(),mean_out=no.mean(),pool_var_in=vi,pool_var_out=vo))
        for idx,(seed,s,seen,te,seg,cohort) in enumerate(targets):
            m0=np.flatnonzero(seen);groups,_,ref=choose(seed,m0,te,seg)
            scs={'direct':s,'lira_fixed':.5*np.log(vo/vi)-.5*((s-mi)**2/vi-(s-mo)**2/vo),
                'lira_shrink':.5*np.log(so/si)-.5*((s-mi)**2/si-(s-mo)**2/so),
                'out_z':(s-mo)/np.sqrt(so),
                'out_rank':-np.log((1+((xx>=s)&nn).sum(0))/(no+1))}
            for name,draw,m,n in groups:
                me=m[valid[m]];ne=n[valid[n]]
                for attack,sc in scs.items():
                    rows.append(dict(seed=seed,cohort=cohort,bank=bank,attack=attack,pool=name,draw=draw,eligible_member=len(me),eligible_nonmember=len(ne),excluded_member=len(m)-len(me),excluded_nonmember=len(n)-len(ne),**atk(sc,me,ne)))
                if bank=='AB' and name=='ref_disjoint_unmatched' and draw==0:
                    ca=ref[valid[ref]]
                    for attack,sc in scs.items():calrows.append(dict(seed=seed,cohort=cohort,attack=attack,**calibr(sc,ca,ne,me)))
                if bank=='AB' and name=='segment_outcome':
                    for j,cls in product(range(5),(0,1)):
                        a=me[(seg[me]==j)&(Y[me]==cls)];b=ne[(seg[ne]==j)&(Y[ne]==cls)]
                        assert len(a)==len(b) or not valid.all()
                        for attack in ('direct','lira_shrink'):sub.append(dict(seed=seed,cohort=cohort,draw=draw,client=j,outcome=cls,attack=attack,**atk(scs[attack],a,b)))
                    u=np.r_[me,ne];v=rng(seed,900+draw).permutation(u)
                    neg.append(dict(seed=seed,cohort=cohort,draw=draw,**atk(s,v[:len(me)],v[len(me):])))
                if bank=='AB' and name=='unmatched_4000':
                    u=np.r_[me,ne];k=len(me);r=rng(seed,901);perm=[]
                    for rep in range(20):
                        aa=[];bb=[]
                        for j,cl in product(range(5),(0,1)):
                            sel=(seg[u]==j)&(Y[u]==cl);v=r.permutation(u[sel]);kk=int(sel[:k].sum())
                            aa.extend(v[:kk]);bb.extend(v[kk:])
                        perm.append(atk(s,np.asarray(aa,int),np.asarray(bb,int))['adv'])
                    observed=atk(s,me,ne)['adv']
                    diag.append(dict(seed=seed,cohort=cohort,observed=observed,perm_mean=float(np.mean(perm)),perm_sd=float(np.std(perm,ddof=1)),residual=observed-np.mean(perm),n_permutations=20,n_member=len(me),n_nonmember=len(ne)))
            if (idx+1)%20==0:print('attack',bank,idx+1,'/140',flush=True)
    for name,dat in [('independent_attacks',rows),('shadow_banks',aud),('calibrated_attacks',calrows),('composition_null',diag),('within_stratum',sub),('permutation_negative_control',neg)]:pd.DataFrame(dat).to_csv(O/(name+'.csv'),index=False)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['factor','stress','attack']);p.add_argument('--workers',type=int,default=8);a=p.parse_args()
    if a.mode=='attack':attack_experiment(a.workers)
    else:simulate(a.mode,a.workers)
if __name__=='__main__':main()
