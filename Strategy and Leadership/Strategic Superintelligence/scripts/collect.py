import csv,json,time,urllib.request,pathlib,hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'datasets'/'raw'
OUT.mkdir(parents=True,exist_ok=True)
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'SSI academic research contact research repository Imomazin/research-projects'})
    with urllib.request.urlopen(req,timeout=90) as r: return r.read()
log=[]
def save(name,url):
    try:
        b=get(url); (OUT/name).write_bytes(b)
        log.append(dict(file=name,url=url,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),status='downloaded'))
        return b
    except Exception as e:
        log.append(dict(file=name,url=url,status='failed',error=str(e)))
for i,s in enumerate(json.loads((ROOT/'sources.json').read_text())):
    if s['type']=='sec': continue # SEC requires a compliant contact identity; configure separately
    save(str(i)+'_'+s['type']+('.json' if s['type']=='world_bank' else '.csv'),s['url'])
for term in ['strategic superintelligence','artificial intelligence strategic decision making','organizational intelligence','algorithmic management','strategic cognition','AI competitive advantage','human AI collaboration','strategic failure','organizational learning','AI governance','collective intelligence','decision intelligence']:
    from urllib.parse import urlencode
    cursor='*'
    for page in range(10):
        url='https://api.openalex.org/works?'+urlencode({'search':term,'per_page':100,'cursor':cursor,'select':'id,doi,title,publication_year,cited_by_count,primary_location','filter':'from_publication_date:2000-01-01,to_publication_date:2026-12-06'})
        b=save('openalex_'+term.replace(' ','_')+'_'+str(page)+'.json',url)
        if not b: break
        cursor=json.loads(b).get('meta',{}).get('next_cursor')
        if not cursor: break
        time.sleep(1)
(ROOT/'datasets'/'download_log.json').write_text(json.dumps(log,indent=2))
