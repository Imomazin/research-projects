"""Analytic synthetic benchmark only. No empirical parameter estimates or pseudo-observations."""
import csv,math,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]; D=ROOT/'model'
def H(p):return 0 if p<=0 or p>=1 else -p*math.log2(p)-(1-p)*math.log2(1-p)
def mutual(a,b):return H((a+b)/2)-(H(a)+H(b))/2
def success(q,r):return q+(1-q)*r
def calc(qh,ql,rh,rl,c,deploy):
 a,b=success(qh,rh),success(ql,rl)
 nh=a-c*(1-qh)*rh;nl=b-c*(1-ql)*rl
 dh,dl=success(qh,deploy),success(ql,deploy)
 chosen='high' if a>b+1e-12 else ('low' if b>a+1e-12 else 'tie')
 deploy_net_h=dh-c*(1-qh)*deploy;deploy_net_l=dl-c*(1-ql)*deploy
 deploy_regret= max(deploy_net_h,deploy_net_l) - (deploy_net_h if chosen=='high' else deploy_net_l if chosen=='low' else (deploy_net_h+deploy_net_l)/2)
 return dict(data_class='THEORETICAL_NOT_EMPIRICAL',q_high=qh,q_low=ql,train_recovery_high=rh,train_recovery_low=rl,per_rescue_cost=c,deploy_recovery=deploy,train_success_high=a,train_success_low=b,mean_train_success=(a+b)/2,train_gross_success_gap=a-b,terminal_information_bits=max(0,mutual(a,b)),pre_intervention_information_bits=mutual(qh,ql),train_net_value_high=nh,train_net_value_low=nl,terminal_rank_reversal=int(b>a+1e-12),terminal_rule_choice=chosen,deploy_success_high=dh,deploy_success_low=dl,deploy_net_value_high=deploy_net_h,deploy_net_value_low=deploy_net_l,deploy_regret_terminal_rule=deploy_regret)
def main():
 rows=[]
 for qh,ql in [(.8,.2),(.7,.4),(.9,.6)]:
  for i in range(11):
   for j in range(11):
    for c in [0,.1,.5,1.0]:
     for deploy in [0,.25,.5,.75,1.0]: rows.append(calc(qh,ql,i/10,j/10,c,deploy))
 with (D/'analytic_parameter_grid.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 equal=[calc(.8,.2,r/100,r/100,0,0) for r in range(101)]
 with (D/'equal_recovery_curve.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(equal[0]));w.writeheader();w.writerows(equal)
 assert all(x['terminal_information_bits']>=y['terminal_information_bits']-1e-12 for x,y in zip(equal,equal[1:]))
 assert equal[0]['terminal_information_bits']>0 and equal[-1]['terminal_information_bits']==0
 assert calc(.8,.2,0,1,0,0)['terminal_rank_reversal']==1
 assert calc(.8,.2,0,1,0,0)['deploy_regret_terminal_rule']>.59
 print('analytic_grid',len(rows),'curve',len(equal))
if __name__=='__main__':main()
