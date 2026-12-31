"""Validate schema, keys, dates, provenance and joins; does not validate theory."""
import pathlib,csv,collections,hashlib,datetime,json,gzip
R=pathlib.Path(__file__).resolve().parents[1];D=R/'data'
def read(name):
    p=D/(name+'.csv')
    f=p.open(encoding='utf-8',newline='') if p.exists() else gzip.open(str(p)+'.gz','rt',encoding='utf-8',newline='')
    with f:return list(csv.DictReader(f))
def unique(rows, cols):
    keys=[tuple(r[x] for x in cols) for r in rows];assert len(keys)==len(set(keys)),cols
def require(rows,key,allowed):
    assert all(r[key] in allowed for r in rows),key
def main():
    reg=read('cma_case_register'); fr=read('cma_analysis_frame'); docs=read('cma_document_manifest'); up=read('cma_update_events'); en=read('cma_enrichment_status')
    iss=read('sec_issuer_discovery'); filings=read('sec_filing_manifest'); ss=read('sec_proxy_screen_status'); sc=read('sec_proxy_review_candidates'); pc=read('pilot_reviewed_claims'); pe=read('pilot_reviewed_events'); links=read('pilot_case_deal_links')
    tests=[]
    for rows,cols in [(reg,['case_id']),(fr,['case_id']),(docs,['case_id','document_id']),(up,['update_id']),(en,['case_id']),(iss,['cik']),(filings,['cik','accession']),(ss,['accession']),(sc,['candidate_id']),(pc,['claim_id']),(pe,['event_id']),(links,['deal_id','case_id'])]:unique(rows,cols);tests.append('unique:'+','.join(cols))
    keys={x['case_id'] for x in reg}
    for x in [fr,docs,up,en,links]:require(x,'case_id',keys)
    require(filings,'cik',{x['cik'] for x in iss})
    acc={r['accession'] for r in filings}
    for x in [ss,sc,pc]:require(x,'accession',acc)
    require(sc,'accession',{x['accession'] for x in ss if x['fetch_status']=='ok'})
    assert all('2010-01-01'<=x['opened_date']<='2025-12-31' for x in fr)
    assert set(x['case_id'] for x in fr)=={x['case_id'] for x in reg if '2010-01-01'<=x['opened_date']<='2025-12-31'}
    assert all('2020-01-01'<=x['filing_date']<='2025-12-31' for x in filings)
    assert all(len(x['block_sha256'])==64 for x in sc+pc)
    assert all(x['source_url'].startswith('https://') for x in reg+pc+pe)
    tests+=['all foreign key joins','date windows','analysis frame exact filter','source locators','fingerprint format']
    bad_dates=[r['case_id'] for r in reg if r['opened_date'] and r['closed_date'] and r['closed_date']<r['opened_date']]
    report={'checks_passed':len(tests),'tests':tests,'counts':{k:len(v) for k,v in [('cma_cases',reg),('analysis_frame',fr),('cma_documents',docs),('cma_updates',up),('enrichment_attempts',en),('sec_issuers',iss),('sec_filings',filings),('proxy_documents',ss),('screened_blocks',sc),('reviewed_claims',pc),('reviewed_events',pe),('case_links',links)]},'source_quality':{'cma_missing_open_date':sum(not x['opened_date'] for x in reg),'cma_missing_outcome_in_frame':sum(not x['outcome'] for x in fr),'cma_inverted_date_pairs':bad_dates,'proxy_fetch_failures':sum(x['fetch_status']!='ok' for x in ss),'sec_issuers_zero_eligible_filings':[x['requested_name'] for x in iss if int(x['records'])==0]},'scope':'Integrity tests only; no independent coding reliability, causal identification or validation of epistemic irreversibility.'}
    print(json.dumps(report,indent=2));(R/'validation'/'integrity.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
