"""Construct traceable, analyst-reviewed pilot claims from three public merger proxies.
Review status is single reviewer (not independent validation). No private data.
"""
import csv, pathlib, hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/'data'
F={r['accession']:r for r in csv.DictReader((D/'sec_filing_manifest.csv').open())}
C={r['case_path']:r for r in csv.DictReader((D/'cma_case_register.csv').open())}
P={r['candidate_id']:r for r in csv.DictReader((D/'sec_proxy_review_candidates.csv').open())}
# Explicitly scoped paraphrases of the cited blocks, not reconstructed interviews.
claims=[
('D-MSA','0001104659-22-036155',1113,'2021-11-22','information_access','Microsoft reported prior commercial knowledge but requested long-range financial information; target management conditioned provision on an indicative proposal.','information access conditional; not impaired recall'),
('D-MSA','0001104659-22-036155',1122,'2021-12-03','alternative_expression','Another gaming company expressed interest without specifying terms.','interest not a viable alternative'),
('D-MSA','0001104659-22-036155',1135,'','alternative_exclusion','The target board instructed management not to engage with Individual B absent further instruction, after discussing credibility and disruption.','rational screening remains a rival explanation'),
('D-MSA','0001104659-22-036155',1260,'','alternative_evaluation','The target board considered remaining independent and judged the merger more favorable for shareholders.','disclosed board judgment; not proof of optimality'),
('D-MSA','0001104659-22-036155',1288,'','conditional_contestability','The agreement restricts active solicitation but permits specified responses and termination for a superior proposal subject to conditions and fee.','formal opportunity; not observed use'),
('D-MSA','0001104659-22-036155',1318,'','anticipatory_risk','The proxy explicitly identifies regulatory objections, delay and potentially adverse remedies, and describes limits on required concessions.','recognition of general regulatory risk; not recognition of every specific remedy'),
('D-AVM','0001140361-22-035833',646,'','conditional_contestability','After the no-shop deadline, qualifying unsolicited superior proposals can permit discussions and provision of nonpublic information.','formal opportunity; not observed use'),
('D-AVM','0001140361-22-035833',1039,'2022-05-13','initial_proposal','Broadcom submitted an unsolicited acquisition proposal and it was promptly shared with the full VMware board.','disclosed account of proposal'),
('D-AVM','0001140361-22-035833',1156,'','time_bounded_contestability','The board weighed solicitation risks against benefits; a go-shop period and conditional later consideration of unsolicited proposals remained available.','contingent option openness; not proof of effective contestation'),
('D-AIR','0001193125-22-240062',906,'2022-05-16','initial_proposal','Amazon expressed acquisition interest; iRobot did not commit to next steps during the call and briefed certain directors.','disclosed account of initial contact'),
('D-AIR','0001193125-22-240062',1002,'','alternative_evaluation','The proxy records consideration of third-party alternatives alongside financial capacity, leakage, regulatory and execution considerations.','risk and alternative assessment not proof of completeness'),
('D-AIR','0001193125-22-240062',1056,'','restricted_solicitation','One strategic party was approached in a pre-signing market check; the agreement did not permit a post-signing go-shop.','restricted solicitation does not mean all alternative remedies legally impossible'),
('D-AIR','0001193125-22-240062',1198,'','scope_limited_expert_opinion','The fairness opinion was conditioned on contemporaneous information and lacked an obligation to update; it did not assess comparative strategic alternatives.','scope limitation rather than knowledge loss')
]
def write(name,rows):
    with (D/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def build():
    rows=[]
    for deal,acc,b,date,typ,claim,limit in claims:
        r=F[acc];candidate=P.get(acc+':'+str(b))
        # Some reviewed blocks may not match machine screening; recover fingerprint from local evidence if available.
        fingerprint=candidate['block_sha256'] if candidate else {'0001104659-22-036155:1113': '4c17da3f7d2033a3084987d57df4aa001c7eb19f3a429a479199d52efb31737e', '0001104659-22-036155:1122': '8c686e37fbe01a6041e2b78cce76f45843e165bac4bed96ec466919525e73f97', '0001104659-22-036155:1135': 'd26704ea4eee20342e97fb813e13155260e7d88eeb6f55695b565180e1f5e3ca', '0001104659-22-036155:1260': 'fcb4f85a64b94d073492c03d96b15303264ed1ed55d34146f66895f0bab858c9', '0001104659-22-036155:1288': 'a7c3957c780ce34c434fa5763f4ed019c967f6abe392c396fa09939d51230dad', '0001104659-22-036155:1318': '422c581f0402000e40ca23f59a3b3ac3efe9f39d0f94fde01793f569cc5264e1', '0001140361-22-035833:646': 'ae98131eb7a43443dc84d4ae84e2f91f5ddfb1cde1d10449170a52926215c4ca', '0001140361-22-035833:1039': '42369f5cf2788cbec260de2ba17da4436647e2c153c055f51d43579da239900e', '0001140361-22-035833:1156': 'dab2dad452588c446f0947d46b67c72f87ca5a455fd59475e2f4f7ec5b47ba08', '0001193125-22-240062:906': '6e0ad48209888ad1311f9a7205132904a0c60af01c625605198a0bbee38bfdb0', '0001193125-22-240062:1002': '03b55ea9c7bb21418fde4e23b3269b20ef30e145e2bb703896a39065e086da28', '0001193125-22-240062:1056': 'ef51709558c9f0639237afcead026e86b8a318b07a5d04f154fb9afddae6a429', '0001193125-22-240062:1198': '6818b9a6a7b0ba4a6675fc3c3b0716f7ccc5bde7c636bb6c91760b06b083241f'}.get(acc+':'+str(b),'')
        rows.append({'claim_id':deal+'-'+str(b),'deal_id':deal,'accession':acc,'filing_date':r['filing_date'],'reported_event_date':date,'block_ordinal':b,'block_sha256':fingerprint,'claim_type':typ,'analyst_paraphrase':claim,'source_url':r['document_url'],'status':'single_review_public_disclosure','inference_limit':limit})
    write('pilot_reviewed_claims.csv',rows)
    case_rows=[
    ('D-MSA','microsoft-slash-activision-blizzard-merger-inquiry','original UK reference'),
    ('D-MSA','microsoft-slash-activision-blizzard-ex-cloud-streaming-rights-merger-inquiry','restructured and separately reviewed UK proposal'),
    ('D-AVM','broadcom-slash-vmware-merger-inquiry','UK reference'),
    ('D-AIR','amazon-slash-irobot-merger-inquiry','UK reference'),
    ('D-AFG','adobe-slash-figma-merger-inquiry','UK reference')]
    write('pilot_case_deal_links.csv',[{'deal_id':d,'case_id':C['/cma-cases/'+p]['case_id'],'relationship':rel,'source_url':'https://www.gov.uk/cma-cases/'+p,'status':'manual_name_scope_match'} for d,p,rel in case_rows])
    event_specs=[
    ('D-MSA','2023-02-08','regulator_provisional_concerns','microsoft-slash-activision-blizzard-merger-inquiry','provisional-findings','UK competition concerns provisionally identified'),
    ('D-MSA','2023-03-24','regulator_reassessment','microsoft-slash-activision-blizzard-merger-inquiry','addendum-provisional-findings','CMA revised its provisional assessment of harm in console gaming'),
    ('D-MSA','2023-08-22','regulatory_order','microsoft-slash-activision-blizzard-merger-inquiry','final-order','CMA made the order concluding the original reference'),
    ('D-MSA','2023-10-13','restructured_clearance','microsoft-slash-activision-blizzard-ex-cloud-streaming-rights-merger-inquiry','undertakings-in-lieu-of-reference-accepted','CMA accepted undertakings on a proposal excluding non-EEA cloud-streaming rights'),
    ('D-AVM','2023-03-29','phase_2_referral','broadcom-slash-vmware-merger-inquiry','reference-decision','CMA referred the deal for an in-depth inquiry'),
    ('D-AVM','2023-07-19','provisional_clearance','broadcom-slash-vmware-merger-inquiry','provisional-findings','CMA provisionally cleared the acquisition'),
    ('D-AIR','2023-06-16','regulator_clearance','amazon-slash-irobot-merger-inquiry','cma-clearance-decision','CMA cleared the proposed acquisition'),
    ('D-AFG','2023-07-13','phase_2_referral','adobe-slash-figma-merger-inquiry','reference-decision','CMA referred the proposed acquisition'),
    ('D-AFG','2023-11-28','regulator_provisional_concerns','adobe-slash-figma-merger-inquiry','provisional-findings','CMA provisionally identified competition concerns'),
    ('D-AFG','2023-12-18','regulator_cancellation','adobe-slash-figma-merger-inquiry','merger-abandoned','CMA cancelled its inquiry')]
    events=[{'event_id':'E'+str(i+1).zfill(3),'deal_id':deal,'event_date':date,'event_type':typ,'actor':'CMA','description':desc,'source_url':'https://www.gov.uk/cma-cases/'+p+'#'+anchor,'interpretation_limit':'regulatory action; not internal managerial cognition'} for i,(deal,date,typ,p,anchor,desc) in enumerate(event_specs)]
    for deal,date,typ,actor,desc,url in [
    ('D-MSA','2023-10-13','deal_completed','Microsoft','Microsoft confirmed acquisition completion','https://news.microsoft.com/wp-content/uploads/prod/sites/653/2023/10/Phil-Spencer-email-to-Microsoft-employees.pdf'),
    ('D-AVM','2023-11-22','deal_completed','Broadcom','Broadcom confirmed acquisition completion in its Form 8-K','https://investors.broadcom.com/static-files/04a52c18-a0c2-45bd-8153-87ff65e6b01e'),
    ('D-AIR','2024-01-28','termination_agreement','Amazon and iRobot','Signed mutual termination agreement (public announcement January 29)','https://www.sec.gov/Archives/edgar/data/1159167/000119312524017523/d741198dex101.htm')]:
        events.append({'event_id':'E'+str(len(events)+1).zfill(3),'deal_id':deal,'event_date':date,'event_type':typ,'actor':actor,'description':desc,'source_url':url,'interpretation_limit':'disclosed transaction outcome; not learning or financial success'})
    write('pilot_reviewed_events.csv',events)
if __name__=='__main__':build()
