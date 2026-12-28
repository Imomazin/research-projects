"""Rebuild the administrative extracts from pinned OMB files. No credentials required."""
import hashlib, io, sys
from pathlib import Path
from urllib.request import urlopen
import pandas as pd

out = Path(__file__).resolve().parents[1] / "Study Three"
sources = [["Earlier.csv","https://github.com/ombegov/2024-Federal-AI-Use-Case-Inventory/blob/4a29d132291261d4829b187acd8af618e7295294/data/2024_consolidated_ai_inventory_raw.csv","745532f678d32d09de6257c20a8f2ca98473a61f"],["Inventory.xlsx","https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory/blob/06c7ebeef5b376524211042bd9673b2a7fefd3e3/Data/2025_individually_reported_AI_use_cases.xlsx","7858d38f823c8dc60ff452c8af70857c301088f4"],["Products.xlsx","https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory/blob/06c7ebeef5b376524211042bd9673b2a7fefd3e3/Data/2025_consolidated_COTS_AI_use_cases.xlsx","b68b1901a4214272cf9edff3cf0f678493991462"]]
def read(item):
    name, url, expected = item
    if len(sys.argv)>1:
        body = (Path(sys.argv[1])/name).read_bytes()
    else:
        body = urlopen(url.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/"),timeout=90).read()
    assert hashlib.sha1(b"blob "+str(len(body)).encode()+b"\0"+body).hexdigest()==expected,name
    return io.BytesIO(body)

def save(df,name):
    df.to_csv(out/(name+".csv"),index=False,lineterminator="\n")

e = pd.read_csv(read(sources[0]))
d = pd.read_excel(read(sources[1]),header=1)
p = pd.read_excel(read(sources[2]))
assert [e.shape,d.shape,p.shape]==[(1757,62),(3611,36),(900,5)]
e.columns=range(62)
d.columns=range(36)
d.index+=1
def keys(df,a,n):
 return df[a].str.strip().str.upper().str.cat(df[n].str.casefold().str.replace(r'[^a-z0-9]+',' ',regex=True).str.strip(),sep='|')
k=keys(d,0,3);l=keys(e,2,0)
m=pd.DataFrame(dict(k=k,row=d.index+2)).dropna().drop_duplicates('k',keep=False).merge(pd.DataFrame(dict(k=l,prior=e.index+2)).dropna().drop_duplicates('k',keep=False))

# Earlier-year marker avoids conditioning the technology screen on continued use.
pattern=r'(?i)\b(?:generative ai|genai|generative artificial intelligence|llms?|large language models?|chatgpt|gpt[- ]?[34]\w*)\b'
marker=e[[0,7,8]].fillna('').agg(' '.join,axis=1).str.contains(pattern)
def compact(series):
    return series.str.split(':').str[0].fillna('Unknown')
a=pd.DataFrame({'Sheet row':d.index+2,'Agency':d[0],'Stage':d[7].str[0],'Impact':d[8].str[0],
                'Class':compact(d[11]),'Disclosure':d[6].str[0],'Testing':d[27],'Assessment':d[28],
                'Independent review':d[30],'Monitoring':d[31],'Training':d[32],'Fail safe':d[33],'Appeal':d[34]})
# Preserve row positions only for explicitly restricted lines.
a.loc[a.Disclosure.isin(['b','c','d']),[c for c in a if c not in ['Sheet row','Disclosure']]]=pd.NA
save(a,'Current inventory')
save(pd.DataFrame({'CSV record':e.index+2,'Agency':e[2],'Stage':e[9],'Baseline marker':marker,
                   'Oversight':e[50].str[:120],'Appeal':e[58].str[:80]}),'Earlier inventory')
save(p.iloc[:,[0,1,2,4]],'Commercial reporting')
m['Agency']=d.loc[m.row-2,0].values
m['Baseline']=e.loc[m.prior-2,9].values
m['Earlier marker']=marker.loc[m.prior-2].values
m['Stage']=d.loc[m.row-2,7].str[0].values
m['Class']=compact(d.loc[m.row-2,11]).values
m['Explicit release']=d.loc[m.row-2,6].eq('a) No').values
m['Restricted']=d.loc[m.row-2,6].str[0].isin(['b','c','d']).values
m['Exact name']=(e.loc[m.prior-2,0].values==d.loc[m.row-2,3].values)
assert len(m)==860 and m.row.is_unique and m.prior.is_unique
assert m.k.str.split('|',regex=False).str[1].ne('').all()
save(m.loc[~m.Restricted].drop(columns=['k','Restricted']),'Candidate links')
z=m[m.Baseline=='Operation and Maintenance']
results=[]
for label,t in [('Full',z),('Unrestricted',z[~z.Restricted]),('Explicit release',z[z['Explicit release']]),('Exact name',z[z['Exact name']]),('Class known',z[z.Class!='Unknown']),('Earlier marker',z[z['Earlier marker']]),('Later GenAI',z[z.Class=='Generative AI'])]+[('Omit '+s,z[z.Agency!=s]) for s in sorted(z.Agency.unique())]:
    results.append([label,len(t),t.Stage.eq('c').sum(),t.Stage.eq('d').sum(),(t.Stage.eq('d') & t.Class.eq('Unknown')).sum(),t.Stage.isna().sum(),t.Stage.isin(['a','b']).sum()])
r=pd.DataFrame(results,columns=['Screen','N','Deployed','Retired','Retired without class','Stage missing','Pilot or earlier'])
save(r,'Sensitivity')
print(r.head(7).to_string(index=False))
print('Linked baseline markers',m['Earlier marker'].sum(),'of',marker.sum())
assert r.iloc[0].tolist()[1:]==[352,250,58,57,30,14]
g=d[d[11].str.startswith('Generative AI:',na=False)]
assert len(g)==858
sub=g[(g[7].str[0]=='c')&(g[8].str[0]=='a')]
assert len(sub)==15
s=[]
for label,t in [('All reported GenAI',sub),('Without DOJ',sub[sub[0]!='DOJ']),('Explicit release',sub[sub[6]=='a) No'])]:
    for col in [33,34]:
        for val,count in t[col].fillna('Unreported').value_counts().items():
            s.append([label,len(t),{33:'Fail safe',34:'Appeal'}[col],val,count])
save(pd.DataFrame(s,columns=['Screen','N','Field','Response','Count']),'Safeguards')
print('Explicit release links',m['Explicit release'].sum())
print('Commercial responses',p.iloc[:,2].value_counts(dropna=False).to_dict())
print('Agency count',p.iloc[:,0].nunique(),p.iloc[:,1].nunique())

# Read the 24 baseline hits in context. Exclude explicit negations, future use and a classification-only use.
hits=z[z['Earlier marker']].copy()
assert len(hits)==24
hits['Reading']=hits.prior.map({1002:'Explicit negation',1004:'Explicit negation',1005:'Explicit negation',1613:'Future revision',690:'Classification only'}).fillna('Candidate generative application')
hits['Earlier title']=e.loc[hits.prior-2,0].values
save(hits.drop(columns=['k','Restricted']),'Baseline audit')
assert hits.Reading.eq('Candidate generative application').sum()==19
assert p.iloc[[126,131],2].eq('Y').all()
assert all(d.loc[[2011,2012,2013],7].str.startswith('d)'))
# Row locators and exact output descriptions for the purposively selected organisational records.
rows=[568,618,843,852,978,1283,1504,1537,1778,3211,3255,3264,3337]
v=d.loc[[i-2 for i in rows],[0,3,7,14]].copy()
assert d.loc[v.index,6].eq('a) No').all()
v.columns=['Agency','Case','Stage','Reported output']
v.insert(0,'Sheet row',rows)
save(v,'Agency evidence')
