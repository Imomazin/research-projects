"""Deduplicate XBRL annual facts and build explicit comparability / missingness ledger.
No forced comparisons across accounting measures, combined entities or partial periods."""
import csv,pathlib,datetime,collections
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data'
def read(n):return list(csv.DictReader((D/n).open()))
def write(n,r):
 with (D/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
def day(d):return datetime.date.fromisoformat(d)
facts=read('sec_companyfacts.csv');deals={r['deal_id']:r for r in read('deal_register.csv')}
# as-first-reported for each comparable issuer-tag-duration; distinct tags remain distinct.
annual={}
for r in facts:
 if r['form'] not in ('10-K','20-F') or not r['start'] or r['unit']!='USD':continue
 days=(day(r['end'])-day(r['start'])).days
 if not 350<=days<=380:continue
 key=(r['cik'],r['namespace'],r['tag'],r['start'],r['end'])
 if key not in annual or (r['filed'],r['accession'],r['fact_id'])<(annual[key]['filed'],annual[key]['accession'],annual[key]['fact_id']):annual[key]=r
aa=[dict(**r,selection='earliest_filed_full_year_tag',duration_days=(day(r['end'])-day(r['start'])).days) for r in sorted(annual.values(),key=lambda r:(r['cik'],r['tag'],r['end']))]
write('annual_facts_first_reported.csv',aa)
# match candidate revenue representations only. Forecast labels do not guarantee exact GAAP basis.
revtags=['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','SalesRevenueNet','RevenueFromContractWithCustomerIncludingAssessedTax']
FYEND={'0001124610':(1,31),'0001720671':(1,31),'0001530721':(3,31),'0001730168':(10,31)}
matches=[]
for f in read('forecast_values.csv'):
 d=deals[f['deal_id']];cik=f['forecast_cik'];period=f['period']; m=dict(**f,actual_fact_id='',actual_value_usd_million='',actual_period_end='',actual_accession='',actual_filed='',actual_tag='',forecast_minus_actual_usd_million='',error_pct_of_forecast='',match_status='',comparison_limit='')
 if f['metric']!='revenue':
  m.update(match_status='excluded_measure_basis',comparison_limit='Non-GAAP/funding or different metric; do not compare to reported GAAP revenue')
 elif not period.isdigit():
  m.update(match_status='excluded_nonfull_year_or_terminal',comparison_limit='Partial-period, historical actual or terminal value')
 else:
  year=int(period);mm,dd=FYEND.get(cik,(12,31));anchor=datetime.date(year,mm,dd)
  if year>2025:m.update(match_status='right_censored',comparison_limit='Outside observation window')
  elif anchor<=day(f['publication_date']):m.update(match_status='excluded_horizon_ended_by_proxy_publication',comparison_limit='Forecast was retrospectively disclosed after fiscal endpoint; no ex ante evaluation without preparation timestamp')
  elif cik=='0001498710' and year>=2025:m.update(match_status='excluded_reporting_scope_change',comparison_limit='Spirit Airlines restructuring and successor accounting; not comparable without manual bridge')
  elif d['terminal_kind'].startswith('completed') and anchor+datetime.timedelta(days=15)>=day(d['terminal_date']):m.update(match_status='excluded_combined_or_transition_period',comparison_limit='Post-close fiscal period cannot be mapped automatically to original standalone scope')
  else:
   cand=[r for r in aa if r['cik']==cik and r['tag'] in revtags and abs((day(r['end'])-anchor).days)<=15]
   if not cand:m.update(match_status='no_eligible_annual_fact',comparison_limit='Missing or no compatible annual XBRL fact; not zero')
   else:
    x=min(cand,key=lambda r:(abs((day(r['end'])-anchor).days),revtags.index(r['tag']),r['filed'],r['fact_id']))
    # If equivalent-date allowed revenue tags disagree, flag rather than choose.
    other=[r for r in cand if r['start']==x['start'] and r['end']==x['end']]
    vals={float(r['value']) for r in other}
    if len(vals)>1:m.update(match_status='ambiguous_revenue_tags',comparison_limit='Multiple reported revenue tag values; review issuer statement')
    else:
     a=float(x['value'])/1e6;v=float(f['value_usd_million']);m.update(actual_fact_id=x['fact_id'],actual_value_usd_million=a,actual_period_end=x['end'],actual_accession=x['accession'],actual_filed=x['filed'],actual_tag=x['tag'],forecast_minus_actual_usd_million=round(v-a,6),error_pct_of_forecast=round(100*(v-a)/abs(v),6) if v else '',match_status='candidate_comparison_requires_scope_review',comparison_limit='Nominal standalone revenue alignment; management forecast basis and fiscal duration need independent confirmation; not acquisition value or causal evidence')
 matches.append(m)
write('forecast_actual_comparison.csv',matches)
# only same issuer metric year, compare selected known chronological forecast versions. Scenario ranges remain separate.
f=[r for r in read('forecast_values.csv') if r['period'].isdigit()]
pairs=[('AIR','2022_original','2022_updated'),('AIR','2022_updated','2023_updated'),('TPC','May_2023','August_2023')]
rev=[]
for deal,b,a in pairs:
 before={(r['forecast_cik'],r['metric'],r['period']):r for r in f if r['deal_id']==deal and r['scenario']==b}
 after={(r['forecast_cik'],r['metric'],r['period']):r for r in f if r['deal_id']==deal and r['scenario']==a}
 for k in sorted(before.keys() & after.keys()):
  x,y=before[k],after[k];v=float(x['value_usd_million']);w=float(y['value_usd_million'])
  rev.append(dict(deal_id=deal,forecast_cik=k[0],metric=k[1],period=k[2],before_id=x['forecast_id'],after_id=y['forecast_id'],before_scenario=b,after_scenario=a,before_usd_million=v,after_usd_million=w,change_usd_million=round(w-v,6),change_pct_of_before=round(100*(w-v)/abs(v),6) if v else '',interpretation='reported_forecast_revision_not_causal_evidence'))
write('forecast_revision_pairs.csv',rev)
# Full deal-event exposure panel: year level facts, no duplicates treated as independent.
panel=[]
for d in deals.values():
 for role in ('acquirer','target'):
  for a in aa:
   if a['cik']!=d[role+'_cik']:continue
   end=day(a['end']);start=day(a['start']);sg=day(d['agreement_date']);te=day(d['terminal_date'])
   if end<sg:phase='pre_agreement'
   elif start<=sg<=end:phase='agreement_overlap'
   elif end<te:phase='active_deal'
   elif start<=te<=end:phase='terminal_overlap'
   else:phase='post_terminal'
   panel.append(dict(deal_id=d['deal_id'],role=role,phase=phase,fact_id=a['fact_id'],cik=a['cik'],tag=a['tag'],start=a['start'],end=a['end'],value=a['value'],unit=a['unit'],accession=a['accession'],filed=a['filed'],scope='issuer_level_not_deal_attributed'))
write('deal_annual_context.csv',panel)
print('annual',len(aa),'comparison',collections.Counter(x['match_status'] for x in matches),'revision',len(rev),'panel',len(panel))
