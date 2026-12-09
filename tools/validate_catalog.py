"""Validate public catalog data; never place private supplier feeds in this repository."""
import argparse, csv, json, pathlib, re
from datetime import date
FIELDS = {'id','sku','brand','name','type','category','priceCents','currency','sizeMl','scentFamily','inventoryStatus','verifiedAt','featured','approved'}
CATEGORIES = {'men','women','unisex','gift'}
def validate(rows):
    if not isinstance(rows,list): raise ValueError('Expected an array')
    seen_id, seen_sku = set(),set()
    output=[]
    for n,row in enumerate(rows,1):
        def require(ok,msg):
            if not ok: raise ValueError(f'Row {n}: {msg}')
        require(isinstance(row,dict) and not (set(row)-FIELDS),'Unknown fields or invalid record')
        for key in ('id','sku','brand','name','type','verifiedAt'):
            require(isinstance(row.get(key),str) and 0<len(row[key].strip())<=180,f'Invalid {key}')
        require(re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,63}',row['id']) is not None and row['id'] not in ('constructor','prototype','__proto__'),'Invalid id')
        require(row.get('approved') is True,'Explicit publication approval required')
        require(row['category'] in CATEGORIES,'Invalid category')
        require(row.get('currency')=='USD','Only USD supported')
        require(type(row.get('priceCents')) is int and 0<row['priceCents']<=10000000,'Invalid retail price')
        require(type(row.get('sizeMl')) is int and 0<row['sizeMl']<=5000,'Invalid bottle size')
        require(row.get('scentFamily') is None or isinstance(row['scentFamily'],str),'Invalid scent family')
        require(row.get('inventoryStatus') == 'in_stock','Only verified in-stock items may be published')
        require(type(row.get('featured',False)) is bool,'Invalid featured flag')
        require(date.fromisoformat(row['verifiedAt'])<=date.today(),'Future verification date')
        for key,seen in [('id',seen_id),('sku',seen_sku)]:
            value=row[key].strip().casefold()
            require(value not in seen,f'Duplicate {key}')
            seen.add(value)
        output.append({**{k:v for k,v in row.items() if k!='approved'},'price':row['priceCents']/100,'priceStatus':'verified','variants':[]})
    return output
def main():
    p=argparse.ArgumentParser()
    p.add_argument('source',type=pathlib.Path)
    p.add_argument('output',type=pathlib.Path)
    a=p.parse_args()
    if a.source.suffix.lower()=='.csv':
        with a.source.open(newline='',encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
        for row in rows:
            for key in ('priceCents','sizeMl'): row[key]=int(row[key])
            row['approved']= {'true':True,'false':False,'':False}[row.get('approved','').lower()]
            row['featured']= {'true':True,'false':False,'':False}[row.get('featured','').lower()]
            row['scentFamily']=row.get('scentFamily') or None
    else: rows=json.loads(a.source.read_text(encoding='utf-8'))
    result=validate(rows)
    a.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f'Validated {len(result)} public product records')
if __name__=='__main__': main()
