"""Hand-reviewed deal-family discovery frame from official public documents.
Dates are agreement dates, closing/termination announcement as specified. Not performance."""
import csv,pathlib,datetime
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data'
SEC='https://www.sec.gov/Archives/edgar/data/'
CMA='https://www.gov.uk/cma-cases/'
# id, acquirer, CIK, target, CIK, signed, terminal, terminal kind, primary evidence (signed & terminal)
R=[
('MSA','Microsoft',789019,'Activision Blizzard',718877,'2022-01-18','2023-10-13','completed',SEC+'789019/000119312523255762/d537928d8k.htm',SEC+'789019/000119312523255762/d537928d8k.htm'),
('AIR','Amazon',1018724,'iRobot',1159167,'2022-08-04','2024-01-28','terminated',SEC+'1159167/000119312524017523/d741198dex101.htm',SEC+'1159167/000119312524017523/d741198dex101.htm'),
('AVM','Broadcom',1730168,'VMware',1124610,'2022-05-26','2023-11-22','completed',SEC+'1124610/000119312522160402/d323890d425.htm',SEC+'1730168/000114036123054354/ef20015100_ex99-1.htm'),
('ADF','Adobe',796343,'Figma',1579878,'2022-09-15','2023-12-17','terminated',SEC+'796343/000079634323000254/mutualterminationagreement.htm',SEC+'796343/000079634323000254/mutualterminationagreement.htm'),
('NVA','NVIDIA',1045810,'Arm',1973239,'2020-09-13','2022-02-08','termination_announced',SEC+'1045810/000119312520244601/d13958dex21.htm',SEC+'1045810/000104581022000008/q4fy22pr.htm'),
('KRA','Kroger',56873,'Albertsons',1646972,'2022-10-13','2024-12-11','termination_disputed_date_notice',SEC+'56873/000110465922108671/tm2227942d1_ex2-1.htm',SEC+'56873/000110465924127669/tm2427516d10_8k.htm'),
('TPC','Tapestry',1116132,'Capri',1530721,'2023-08-10','2024-11-13','terminated',SEC+'1530721/000119312524258691/d841802dex101.htm',SEC+'1530721/000119312524258691/d841802dex101.htm'),
('HPJ','HPE',1645590,'Juniper Networks',1043604,'2024-01-09','2025-07-02','completed',SEC+'1645590/000114036125034206/ef20055124_ex99-3.htm',SEC+'1645590/000114036125024519/ef20051378_ex99-1.htm'),
('ILG','Illumina',1110803,'GRAIL',1699031,'2020-09-20','2021-08-18','completed_later_spun_off',SEC+'1699031/000119312524153238/d824491dex991.htm',SEC+'1699031/000119312524153238/d824491dex991.htm'),
('JBS','JetBlue',1158463,'Spirit Airlines',1498710,'2022-07-28','2024-03-04','terminated',SEC+'1498710/000119312522204199/d368049ddefa14a.htm',SEC+'1498710/000149871024000124/a240304pressreleasefinal.htm'),
('FRS','Frontier',1670076,'Spirit Airlines',1498710,'2022-02-05','2022-07-27','terminated',SEC+'1498710/000149871023000080/save-20221231.htm',SEC+'1498710/000149871023000080/save-20221231.htm'),
('SNA','Synopsys',883241,'Ansys',1013462,'2024-01-15','2025-07-17','completed',SEC+'883241/000088324125000028/snps-20251031.htm',SEC+'883241/000114036125026139/ef20051970_ex99-1.htm'),
('IBH','IBM',51143,'HashiCorp',1720671,'2024-04-24','2025-02-27','completed',SEC+'1720671/000114036124029939/ny20028706x3_defm14a.htm',SEC+'1720671/000119312525037910/d898526dex991.htm'),
('BSA','Boeing',12927,'Spirit AeroSystems',1364885,'2024-06-30','2025-12-08','completed',SEC+'1364885/000119312524283241/d883439ddefm14a.htm',SEC+'12927/000162828025055825/a202512dec088kex991.htm'),
]
def write(n,rr):
 with (D/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
def main():
 ds=[]
 for id,a,ac,t,tc,s,e,k,su,eu in R:
  ds.append(dict(deal_id=id,acquirer=a,acquirer_cik=str(ac).zfill(10),target=t,target_cik=str(tc).zfill(10),agreement_date=s,terminal_date=e,terminal_kind=k,days_to_terminal=(datetime.date.fromisoformat(e)-datetime.date.fromisoformat(s)).days,agreement_source_url=su,terminal_source_url=eu,selection='purposive_public_evidence_rich',economic_success='not_established',as_of='2025-12-31'))
 write('deal_register.csv',ds)
 links={'MSA':['8c24fbd653ac2a86','7fa60f5bf6d07c4d'],'AIR':['9de94b41a4c3f2bd'],'AVM':['005a0dd9650169d7'],'ADF':['4a653115fa54064a'],'NVA':['113aef7afd5b7cf1'],'HPJ':['af612c214cc3e6a4'],'SNA':['ef1c12ee21c2109e'],'IBH':['015fc8f650f24c8e'],'BSA':['479728528652420f']}
 write('deal_cma_links.csv',[dict(deal_id=d,case_id=c,linkage='manual_title_match',scope='regulator_case_not_transaction') for d,cs in links.items() for c in cs])
 # Explicit proxy mapping: original vs revised versions, no duplicate transaction count.
 mp=[('MSA','0001104659-22-036155','original'),('MSA','0001104659-22-025210','draft_original'),
 ('AIR','0001193125-22-240062','original'),('AIR','0001193125-22-230185','draft_original'),('AIR','0001193125-23-220091','amended'),('AIR','0001193125-23-212334','draft_amended'),
 ('AVM','0001140361-22-035833','original'),('TPC','0001140361-23-044618','original'),('TPC','0001140361-23-043385','draft_original'),
 ('HPJ','0001193125-24-046175','original'),('HPJ','0001193125-24-026799','draft_original'),
 ('JBS','0001193125-22-242974','original'),('JBS','0001193125-22-229137','draft_original'),('FRS','0001193125-22-147242','original'),
 ('SNA','0001140361-24-020334','original'),('IBH','0001140361-24-029939','original'),('IBH','0001140361-24-028436','draft_original'),('BSA','0001193125-24-283241','original')]
 write('deal_proxy_links.csv',[dict(deal_id=d,accession=a,version=v) for d,a,v in mp])
if __name__=='__main__':main()
