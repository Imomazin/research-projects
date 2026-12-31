"""Operation-bound, three-valued assurance model for a deliberately narrow profile.
Not a cryptographic proof, packet parser, or production security mechanism.
"""
from pathlib import Path
import csv, json, hashlib, itertools
ROOT=Path(__file__).resolve().parents[1]
PASS='allow'; FAIL='deny'; UNKNOWN='review'
def conjunction(*states):
 if FAIL in states:return FAIL
 if UNKNOWN in states:return UNKNOWN
 if all(s==PASS for s in states):return PASS
 raise ValueError(states)
def digest(descriptor):
 return hashlib.sha256(json.dumps(descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def policy(c):
 if c['profile']=='OpenPGP RFC 9580' and c['algorithm']=='ElGamal':
  if c['operation'] in ('new key','encrypt'):return FAIL
  if c['operation']=='legacy decrypt':
   # Explicit conservative LOCAL policy: RFC 9580 recommends a warning.
   return {'yes':PASS,'no':FAIL,'unknown':UNKNOWN}[c['warning']]
  return UNKNOWN
 if c['profile']=='RFC 7748' and c['algorithm']=='X25519' and c['operation']=='key exchange':return PASS
 return UNKNOWN
def local(c):
 return {'pass':PASS,'fail':FAIL,'unknown':UNKNOWN}[c['native_result']]
def composition(c):
 if c['operation']=='new key':return PASS
 if 'unknown' in (c['origin_configuration'],c['recipient_configuration']):return UNKNOWN
 return PASS if c['origin_configuration']==c['recipient_configuration'] else FAIL
def evidence(c):
 descriptor={k:c[k] for k in ('profile','algorithm','operation','origin_configuration','recipient_configuration','warning','case_id')}
 expected=digest(descriptor)
 mode=c['evidence_condition']
 # Model a trusted acquisition layer; a digest alone does NOT authenticate its issuer.
 actual=None if mode=='missing' else digest(dict(descriptor,case_id='other-operation')) if mode=='wrong operation' else expected
 if actual is None or mode in ('stale','untrusted'):return UNKNOWN
 return PASS if actual==expected else FAIL
def run():
 fixtures=list(csv.DictReader((ROOT/'Data'/'Contract Fixtures.csv').open(encoding='utf-8')))
 rows=[]
 for c in fixtures:
  l,p,m,e=local(c),policy(c),composition(c),evidence(c)
  row=dict(c,local_gate=l,policy_gate=p,composition_gate=m,evidence_gate=e,local_only=l,policy_only=p,local_and_policy=conjunction(l,p),all_contracts=conjunction(l,p,m,e))
  rows.append(row)
 with (ROOT/'Results'/'Contract Decisions.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 assert all(r['all_contracts']==r['expected'] for r in rows)
 truth=[]
 for gates in itertools.product((PASS,FAIL,UNKNOWN),repeat=4):
  result=conjunction(*gates)
  assert (result==PASS)==all(x==PASS for x in gates)
  assert (result==FAIL)==any(x==FAIL for x in gates)
  assert (result==UNKNOWN)==(FAIL not in gates and UNKNOWN in gates)
  truth.append(dict(local=gates[0],policy=gates[1],composition=gates[2],evidence=gates[3],decision=result))
 with (ROOT/'Results'/'Contract Truth Table.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(truth[0]));w.writeheader();w.writerows(truth)
 print('fixtures',len(rows),'truth table',len(truth),'complete contract matches',sum(r['all_contracts']==r['expected'] for r in rows))
if __name__=='__main__':run()
