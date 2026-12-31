"""Export observed evidence graph and descriptive proxy audit. No causal edges."""
import csv,json,pathlib,collections
R=pathlib.Path(__file__).resolve().parents[1];D=R/'data'
def rows(name):
    with (D/(name+'.csv')).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def main():
    p=rows('pilot_reviewed_claims');e=rows('pilot_reviewed_events');l=rows('pilot_case_deal_links')
    nodes={};edges=[]
    def node(i,typ,**attrs):nodes[i]={'id':i,'type':typ,**attrs}
    def edge(a,b,t):edges.append({'source':a,'target':b,'relationship':t})
    for x in p:
        d=x['deal_id'];c=x['claim_id'];a=x['accession'];node(d,'deal_family');node(c,'reviewed_disclosure',date=x['filing_date'],claim_type=x['claim_type']);node(a,'filing');edge(d,c,'has_disclosure');edge(c,a,'sourced_from')
    for x in e:
        d=x['deal_id'];i='pilot:'+x['event_id'];node(d,'deal_family');node(i,'reviewed_event',date=x['event_date'],event_type=x['event_type'],actor=x['actor']);edge(d,i,'has_event')
    for x in l:
        d=x['deal_id'];c=x['case_id'];node(d,'deal_family');node(c,'regulatory_case');edge(d,c,'linked_regulatory_case')
    graph={'nodes':list(nodes.values()),'edges':edges,'warning':'Edges denote provenance and membership, not causal relations.'}
    (D/'pilot_evidence_graph.json').write_text(json.dumps(graph,indent=2)+'\n')
    print('graph',len(nodes),'nodes',len(edges),'edges')
    assert all(x['source'] in nodes and x['target'] in nodes for x in edges)
if __name__=='__main__':main()
