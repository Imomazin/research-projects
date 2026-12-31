"""Source-located extracts of selected management forecast series in definitive merger proxies.
Do not reuse post-merger issuer revenue as target revenue. Public facts, no reproduced prose."""
import csv, pathlib, re, hashlib, os
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data'
CACHE=pathlib.Path(os.getenv('TCTL_PROXY_TEXT',str(ROOT.parent/'private_review')))
def read(n):return list(csv.DictReader((D/n).open()))
pmap={r['accession']:r for r in read('proxy_status.csv')}
# key: cursor spans in extracted text; dollar figures only; manually checked headers and labels.
S=[
('MSA','0001104659-22-036155',718877,'January_2022','2021 2022 2023 2024 2025 2026','bookings_like_revenue_non_GAAP',1412,1413,1413),
('MSA','0001104659-22-036155',718877,'January_2022','2021 2022 2023 2024 2025 2026','adjusted_EBITDA',1416,1417,1417),
('MSA','0001104659-22-036155',718877,'January_2022','2021 2022 2023 2024 2025 2026','unlevered_FCF',1440,1441,1441),
('AIR','0001193125-22-240062',1159167,'2022_original','2022 2023 2024 2025 2026 terminal_2027','revenue',1109,1110,1110),
('AIR','0001193125-22-240062',1159167,'2022_original','2022 2023 2024 2025 2026 terminal_2027','adjusted_EBITDA',1113,1114,1114),
('AIR','0001193125-22-240062',1159167,'2022_original','2022 2023 2024 2025 2026 terminal_2027','nonGAAP_operating_income',1115,1116,1116),
('AIR','0001193125-22-240062',1159167,'2022_original','2022 2023 2024 2025 2026 terminal_2027','unlevered_FCF',1125,1126,1126),
('AIR','0001193125-22-240062',1159167,'2022_updated','2022 2023 2024 2025 2026 terminal_2027','revenue',1144,1145,1145),
('AIR','0001193125-22-240062',1159167,'2022_updated','2022 2023 2024 2025 2026 terminal_2027','adjusted_EBITDA',1148,1149,1149),
('AIR','0001193125-22-240062',1159167,'2022_updated','2022 2023 2024 2025 2026 terminal_2027','nonGAAP_operating_income',1150,1151,1151),
('AIR','0001193125-22-240062',1159167,'2022_updated','2022 2023 2024 2025 2026 terminal_2027','unlevered_FCF',1160,1161,1161),
('AIR','0001193125-23-220091',1159167,'2022_accelerated_recovery','2022 2023 2024 2025','revenue',1288,1289,1289),
('AIR','0001193125-23-220091',1159167,'2023_updated','2023H2 2024 2025 2026 2027 terminal_2028','revenue',1302,1303,1303),
('AIR','0001193125-23-220091',1159167,'2023_updated','2023H2 2024 2025 2026 2027 terminal_2028','adjusted_EBITDA',1306,1307,1307),
('AIR','0001193125-23-220091',1159167,'2023_updated','2023H2 2024 2025 2026 2027 terminal_2028','nonGAAP_operating_income',1308,1309,1309),
('AIR','0001193125-23-220091',1159167,'2023_updated','2023H2 2024 2025 2026 2027 terminal_2028','unlevered_FCF',1318,1319,1319),
('AVM','0001140361-22-035833',1124610,'VMware_management','2023 2024 2025 2026 2027','revenue',1246,1248,1256),
('AVM','0001140361-22-035833',1124610,'VMware_management','2023 2024 2025 2026 2027','nonGAAP_operating_income',1257,1259,1267),
('AVM','0001140361-22-035833',1124610,'VMware_management','2023 2024 2025 2026 2027','adjusted_EBITDA',1268,1270,1278),
('AVM','0001140361-22-035833',1124610,'VMware_management','2023 2024 2025 2026 2027','unlevered_FCF',1279,1281,1289),
('AVM','0001140361-22-035833',1730168,'VMware_approved_Broadcom','2022 2023 2024 2025 2026','revenue',1325,1327,1335),
('AVM','0001140361-22-035833',1730168,'VMware_approved_Broadcom','2022 2023 2024 2025 2026','adjusted_EBITDA',1347,1349,1357),
('AVM','0001140361-22-035833',1730168,'VMware_approved_Broadcom','2022 2023 2024 2025 2026','unlevered_FCF',1358,1360,1368),
('TPC','0001140361-23-044618',1530721,'May_2023','2023 2024 2025 2026 2027 2028','revenue',1243,1245,1255),
('TPC','0001140361-23-044618',1530721,'May_2023','2023 2024 2025 2026 2027 2028','adjusted_EBITDA',1256,1258,1268),
('TPC','0001140361-23-044618',1530721,'May_2023','2023 2024 2025 2026 2027 2028','adjusted_EBIT',1269,1271,1281),
('TPC','0001140361-23-044618',1530721,'May_2023','2024 2025 2026 2027 2028','unlevered_FCF',1295,1299,1307),
('TPC','0001140361-23-044618',1530721,'August_2023','2023A 2024 2025 2026 2027 2028','revenue',1335,1337,1347),
('TPC','0001140361-23-044618',1530721,'August_2023','2023A 2024 2025 2026 2027 2028','adjusted_EBITDA',1348,1350,1360),
('TPC','0001140361-23-044618',1530721,'August_2023','2023A 2024 2025 2026 2027 2028','adjusted_EBIT',1361,1363,1373),
('TPC','0001140361-23-044618',1530721,'August_2023','2024 2025 2026 2027 2028','unlevered_FCF',1387,1391,1399),
('HPJ','0001193125-24-046175',1043604,'management','2023 2024 2025 2026 2027 2028 terminal','revenue',1205,1206,1206),
('HPJ','0001193125-24-046175',1043604,'management','2023 2024 2025 2026 2027 2028 terminal','EBITDA',1207,1208,1208),
('HPJ','0001193125-24-046175',1043604,'management','2023 2024 2025 2026 2027 2028 terminal','nonGAAP_operating_income',1209,1210,1210),
('IBH','0001140361-24-029939',1720671,'board_long_term_plan','2025 2026 2027 2028 2029','revenue',2188,2190,2198),
('IBH','0001140361-24-029939',1720671,'board_long_term_plan','2025 2026 2027 2028 2029','nonGAAP_operating_income',2199,2201,2209),
('IBH','0001140361-24-029939',1720671,'board_long_term_plan','2025 2026 2027 2028 2029','unlevered_FCF',2210,2212,2220),
('SNA','0001140361-24-020334',1013462,'management_case_1','2024 2025 2026 2027 2028 2029 2030 2031 2032 2033','revenue',1940,1942,1960),
('SNA','0001140361-24-020334',1013462,'management_case_1','2024 2025 2026 2027 2028 2029 2030 2031 2032 2033','unlevered_FCF',1961,1963,1981),
('SNA','0001140361-24-020334',1013462,'management_case_2','2024 2025 2026 2027 2028 2029 2030 2031 2032 2033','revenue',2004,2006,2024),
('SNA','0001140361-24-020334',1013462,'management_case_2','2024 2025 2026 2027 2028 2029 2030 2031 2032 2033','unlevered_FCF',2025,2027,2045),
('SNA','0001140361-24-020334',1013462,'management_case_3','2024 2025 2026 2027 2028 2029 2030 2031 2032 2033','revenue',2068,2070,2088),
('BSA','0001193125-24-283241',1364885,'Spirit_forecast','2024Q2-Q4 2025 2026 2027 2028','revenue',1465,1466,1466),
('BSA','0001193125-24-283241',1364885,'Spirit_forecast','2024Q2-Q4 2025 2026 2027 2028','adjusted_EBITDA',1467,1468,1468),
('BSA','0001193125-24-283241',1364885,'Spirit_forecast','2024Q2-Q4 2025 2026 2027 2028','adjusted_EBITDA_ex_forward_loss_reversal',1469,1470,1470),
('BSA','0001193125-24-283241',1364885,'Spirit_forecast','2024Q2-Q4 2025 2026 2027 2028','unlevered_FCF',1473,1474,1474),
('JBS','0001193125-22-242974',1498710,'Spirit_management','2022 2023 2024 2025 2026','revenue',894,895,895),
('JBS','0001193125-22-242974',1498710,'Spirit_management','2022 2023 2024 2025 2026','adjusted_EBITDAR',896,897,897),
('JBS','0001193125-22-242974',1498710,'Spirit_management','2022 2023 2024 2025 2026','adjusted_net_income',898,899,899),
('JBS','0001193125-22-242974',1498710,'Spirit_management','2022Q2-Q4 2023 2024 2025 2026','unlevered_FCF',910,911,911),
('FRS','0001193125-22-147242',1498710,'Spirit_management','2022 2023 2024 2025 2026','revenue',1431,1432,1432),
('FRS','0001193125-22-147242',1498710,'Spirit_management','2022 2023 2024 2025 2026','adjusted_EBITDAR',1433,1434,1434),
('FRS','0001193125-22-147242',1498710,'Spirit_management','2022 2023 2024 2025 2026','adjusted_net_income',1435,1436,1436),
('FRS','0001193125-22-147242',1670076,'Frontier_management','2022 2023 2024 2025 2026','revenue',1386,1387,1387),
('FRS','0001193125-22-147242',1670076,'Frontier_management','2022 2023 2024 2025 2026','adjusted_EBITDAR',1388,1389,1389),
('FRS','0001193125-22-147242',1670076,'Frontier_management','2022 2023 2024 2025 2026','adjusted_net_income',1390,1391,1391),
]
def load(a):return {int(n):v for n,v in (l.split('\t',1) for l in (CACHE/(a+'.txt')).read_text().splitlines())}
def main():
 out=[];srs=[]
 for deal,acc,cik,version,periods,metric,label,a,b in S:
  l=load(acc);vals=[]
  for i in range(a,b+1):
   t=l[i].replace('\u200b','')
   for m in re.finditer(r'(\(\s*)?\$\s*(\(\s*)?([0-9,]+(?:\.\d+)?)(?:\s*\))?',t):
    num=float(m[3].replace(',','')); vals.append((-num if m[1] or m[2] else num,i))
  periods=periods.split()
  assert len(vals)==len(periods),(acc,metric,a,b,len(vals),periods)
  id=hashlib.sha256(f'{acc}|{label}|{metric}'.encode()).hexdigest()[:16]
  srs.append(dict(series_id=id,deal_id=deal,forecast_cik=f'{cik:010d}',accession=acc,scenario=version,metric=metric,label_ordinal=label,numeric_start=a,numeric_end=b,n_observations=len(vals),publication_date=filing_dates[acc],source_url=pmap[acc]['source_url'],source_scope='standalone_issuer_forecast_not_merger_synergy',review='single_analyst_header_row_checked'))
  for j,(period,(num,loc)) in enumerate(zip(periods,vals)):
   out.append(dict(forecast_id=id+':'+str(j),series_id=id,deal_id=deal,forecast_cik=f'{cik:010d}',accession=acc,scenario=version,metric=metric,period=period,value_usd_million=num,block_ordinal=loc,block_sha256=hashlib.sha256(l[loc].encode()).hexdigest(),publication_date=filing_dates[acc],source_url=pmap[acc]['source_url'],review='single_analyst_row_checked'))
 for n,r in [('forecast_series.csv',srs),('forecast_values.csv',out)]:
  with (D/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
 print(len(srs),len(out))
filing_dates={r['accession']:r['filing_date'] for r in read('sec_filing_events.csv')}
if __name__=='__main__':main()
