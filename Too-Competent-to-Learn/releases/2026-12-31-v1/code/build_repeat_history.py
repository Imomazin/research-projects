"""Purposive documented acquisition histories and transfer-test eligibility, not a complete acquirer census."""
import csv,pathlib,datetime
from build_deals import SEC
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data'
def read(n):return list(csv.DictReader((D/n).open()))
def write(n,r):
 with (D/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
# focal deal, history target, completion date, raw disclosed value, basis, domain, source
H=[
('MSA','GitHub','2018-10-25',7500,'stock_transaction_including_some_cash','developer_tools',SEC+'789019/000156459019001392/msft-10q_20181231.htm'),
('MSA','ZeniMax','2021-03-09',8100,'purchase_price','video_games',SEC+'789019/000156459021039151/msft-10k_20210630.htm'),
('MSA','Nuance','2022-03-04',18800,'purchase_price','healthcare_enterprise_AI',SEC+'789019/000156459022026876/msft-10k_20220630.htm'),
('AIR','MGM','2022-03-17',6100,'cash_net_of_acquired_cash','digital_media',SEC+'1018724/000101872425000004/amzn-20241231.htm'),
('AIR','One Medical','2023-02-22',3500,'cash_net_of_acquired_cash','healthcare',SEC+'1018724/000101872425000004/amzn-20241231.htm'),
('AVM','CA Technologies','2018-11-05',18800,'total_consideration','enterprise_software',SEC+'1730168/000173016820000226/avgo-20201101.htm'),
('AVM','Symantec Enterprise Security business','2019-11-04',10700,'total_consideration','cybersecurity',SEC+'1730168/000173016820000226/avgo-20201101.htm'),
('ADF','Marketo','2018-10-31',4740,'cash_consideration','marketing_cloud',SEC+'796343/000079634319000019/adbe10kfy18unofficialpdf.pdf#page=70'),
('ADF','Frame.io','2021-10-07',1240,'purchase_price','collaborative_video',SEC+'796343/000079634323000007/adbe10kfy22unofficialpdfa.pdf#page=68'),
('NVA','Mellanox','2020-04-27',7130,'purchase_consideration','networking_data_center',SEC+'1045810/000104581021000064/nvda-20210502.htm'),
('KRA','Home Chef','2018-06-22',197,'net_of_acquired_cash_excludes_contingent_earnout','meal_kits',SEC+'56873/000155837020003501/kr-20200201x10k.htm'),
('HPJ','Cray','2019-09-25',1400,'transaction_value_net_of_cash','high_performance_computing',SEC+'1645590/000141057819001424/tv529979_ex99-1.htm'),
('HPJ','Silver Peak','2020-09-21','','not_transcribed','networking',SEC+'1645590/000164559020000056/hpe-20201031.htm'),
('IBH','Red Hat','2019-07-09',34000,'equity_value','hybrid_cloud_open_source',SEC+'51143/000155837020001334/ibm-20191231xex13907c3.htm'),
('IBH','Apptio','2023-08-10','','not_transcribed','IT_management_financial_optimization',SEC+'51143/000005114325000015/ibm-20241231_d2.htm'),
('IBH','StreamSets and webMethods','2024-07-01',2300,'cash_consideration','data_integration_platform',SEC+'51143/000005114325000015/ibm-20241231_d2.htm'),
('BSA','KLX','2018-10-09','','not_transcribed','aerospace_distribution',SEC+'1617898/000110465918061104/a18-36406_38k.htm'),
]
domains={'MSA':'video_games','AIR':'consumer_robotics','AVM':'infrastructure_software','ADF':'collaborative_design','NVA':'semiconductor_IP','KRA':'grocery_retail','TPC':'luxury_retail','HPJ':'networking','ILG':'cancer_diagnostics','JBS':'airlines','FRS':'airlines','SNA':'simulation_and_EDA_software','IBH':'hybrid_cloud_automation','BSA':'aerospace_manufacturing'}
deals={r['deal_id']:r for r in read('deal_register.csv')}
hist=[];pairs=[]
for d in deals.values():
 hist.append(dict(history_id=d['deal_id'],focal_deal_id=d['deal_id'],acquirer_cik=d['acquirer_cik'],target=d['target'],event_date=d['terminal_date'],event_type=d['terminal_kind'],reported_value_usd_million='',value_basis='see_reviewed_evidence',domain=domains[d['deal_id']],source_url=d['terminal_source_url'],scope='focal_deal',success='not_established'))
for k,(f,target,date,v,basis,domain,url) in enumerate(H,1):
 d=deals[f];id=f'H{k:02d}';eligible=date<d['agreement_date']
 hist.append(dict(history_id=id,focal_deal_id=f,acquirer_cik=d['acquirer_cik'],target=target,event_date=date,event_type='completed',reported_value_usd_million=v,value_basis=basis,domain=domain,source_url=url,scope='purposive_additional_history',success='not_established'))
 pairs.append(dict(prior_history_id=id,focal_deal_id=f,acquirer_cik=d['acquirer_cik'],earlier_completion=date,focal_agreement_date=d['agreement_date'],days_before_signing=(datetime.date.fromisoformat(d['agreement_date'])-datetime.date.fromisoformat(date)).days,timing_eligible='yes' if eligible else 'no_overlap_or_after_signing',earlier_domain=domain,focal_domain=domains[f],domain_match='same_label' if domain==domains[f] else 'different_label_not_validated_distance',prior_success='unknown',prior_recovery_capability='unknown',later_capability_availability='unknown',strategic_transfer_observed='unknown',test_status='candidate_pair_not_causal_transfer_evidence'))
write('repeat_acquisition_history.csv',hist);write('capability_transfer_candidates.csv',pairs)
print('history',len(hist),'pairs',len(pairs),'prior eligible',sum(x['timing_eligible']=='yes' for x in pairs))
