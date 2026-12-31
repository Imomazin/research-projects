"""Reproduce manuscript-ready summary tables from the frozen data and observed logs."""
from pathlib import Path
import csv, collections, statistics, json, platform, sys
ROOT=Path(__file__).resolve().parent
def read(p):return list(csv.DictReader((ROOT/p).open(encoding='utf-8-sig')))
def write(p, rows):
 with (ROOT/p).open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def med(seq):return statistics.median([float(x) for x in seq]) if seq else ''
d=read('Data/Evidence Records.csv')
cohorts=['ElGamal direct','OpenPGP context','Diffie-Hellman context','Additional ECC comparator']
summary=[]
for group in cohorts:
 s=[r for r in d if r['cohort']==group]; scores=[r['cvss_base_score'] for r in s if r['cvss_base_score']]; epss=[r['epss'] for r in s if r['epss_date']]
 summary.append(dict(cohort=group,n=len(s),cvss_v3_available=len(scores),cvss_v3_median=med(scores),epss_available=len(epss),epss_median=med(epss),kev_listed=sum(int(r['kev_listed']) for r in s)))
write('Results/Cohort Summary.csv',summary)
n=read('Results/Native ElGamal Observations.csv'); nsummary=[]
for b in sorted({int(r['bits']) for r in n}):
 s=[r for r in n if int(r['bits'])==b]; k={r['key_trial']:float(r['key_generation_ms']) for r in s}
 nsummary.append(dict(bits=b,independent_key_trials=len(k),message_roundtrips=len(s),matches=sum(int(r['roundtrip_match']) for r in s),keygen_median_ms=med(list(k.values())),keygen_min_ms=min(k.values()),keygen_max_ms=max(k.values()),encryption_median_ms=med([r['encrypt_ms'] for r in s]),decryption_median_ms=med([r['decrypt_ms'] for r in s])))
write('Results/Native Summary.csv',nsummary)
x=read('Results/Curve Interoperability Observations.csv');xsum=[]
for f,i in sorted({(r['case_family'],r['interface']) for r in x}):
 s=[r for r in x if (r['case_family'],r['interface'])==(f,i)]
 xsum.append(dict(case_family=f,interface=i,n=len(s),expected_outcome_match=sum(r['expected']==r['observed'] for r in s),agreement_count=sum(r['agreement']=='1' for r in s),end_to_end_median_ms=med([r['elapsed_ms'] for r in s])))
write('Results/Curve Summary.csv',xsum)
c=read('Results/Contract Decisions.csv'); cs=[]
for label in ['local_only','policy_only','local_and_policy','all_contracts']:
 cs.append(dict(method=label,n=len(c),exact_matches=sum(r[label]==r['expected'] for r in c),total_admit=sum(r[label]=='allow' for r in c),admitted_known_denial=sum(r[label]=='allow' and r['expected']=='deny' for r in c),admitted_review=sum(r[label]=='allow' and r['expected']=='review' for r in c),admitted_not_allowed=sum(r[label]=='allow' and r['expected']!='allow' for r in c),missed_allowed=sum(r[label]!='allow' and r['expected']=='allow' for r in c)))
write('Results/Contract Summary.csv',cs)
direct=read('Data/Direct Mechanism Coding.csv'); assert {r['cve_id'] for r in direct}=={r['cve_id'] for r in d if r['cohort']=='ElGamal direct'}
direct_counts=collections.Counter(r['mechanism'] for r in direct)
years=collections.Counter((r['publication_date'][:4],r['cohort']) for r in d)
yr=[dict(year=y,**{g:years[y,g] for g in cohorts}) for y in map(str,range(2010,2027))]
write('Results/Publication Year Summary.csv',yr)
summary_json={'records':len(d),'unique_keyword_records':len({r['cve_id'] for r in read('Data/Query Hits.csv')}),'query_hits':len(read('Data/Query Hits.csv')),'exclusions':len(read('Data/Excluded Records.csv')),'weakness_assignments':len(read('Data/Weakness Assignments.csv')),'cvss_v3_available':sum(bool(r['cvss_base_score']) for r in d),'epss_available':sum(bool(r['epss_date']) for r in d),'kev_count':sum(int(r['kev_listed']) for r in d),'direct_unique_families':len(set(r['case_family'] for r in direct)),'direct_mechanisms':dict(direct_counts),'native_observations':len(n),'total_curve_observations':len(x),'contract_fixtures':len(c),'contract_truth_states':len(read('Results/Contract Truth Table.csv')),'expected_contract_decisions':dict(collections.Counter(r['expected'] for r in c)),'cohorts':summary,'native':nsummary,'curve':xsum,'contract':cs}
(ROOT/'Results'/'Summary.json').write_text(json.dumps(summary_json,indent=2))
print(json.dumps(summary_json,indent=2))
