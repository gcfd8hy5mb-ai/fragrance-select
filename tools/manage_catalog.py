"""Offline owner catalog manager. Keep input and output working files outside public Git.
Only the reviewed public export may be committed to the storefront.
"""
import argparse, json, pathlib
from decimal import Decimal
from validate_catalog import validate, FIELDS

def review(rows):
    if not isinstance(rows,list): raise ValueError("Expected a list of products")
    results=[]
    for row in rows:
        cost=row.get("wholesaleCostCents")
        price=row.get("priceCents")
        if type(cost) is not int or cost<0 or type(price) is not int or price<=0:
            raise ValueError("Invalid cost or retail price for "+str(row.get("id")))
        results.append({"id":row.get("id"),"name":row.get("name"),"retailCents":price,
                        "grossProfitCents":price-cost,
                        "grossMarginPercent":str((Decimal(price-cost)*100/Decimal(price)).quantize(Decimal("0.01"))),
                        "approved":row.get("approved") is True,
                        "inventoryStatus":row.get("inventoryStatus","unverified")})
    return results

def export_approved(rows):
    selected=[]
    for row in rows:
        if row.get("approved") is not True: continue
        if row.get("inventoryStatus")!="in_stock": continue
        public={key:row[key] for key in FIELDS if key in row}
        selected.append(public)
    validate(selected)
    return selected

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=["review","export"])
    p.add_argument("private_file",type=pathlib.Path)
    p.add_argument("--output",type=pathlib.Path)
    a=p.parse_args()
    rows=json.loads(a.private_file.read_text(encoding="utf-8"))
    if a.action=="review":
        print(json.dumps(review(rows),indent=2))
    else:
        if not a.output: p.error("--output required for export")
        if a.output.resolve()==a.private_file.resolve(): p.error("Output must differ from private input")
        result=export_approved(rows)
        a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
        print(f"Exported {len(result)} explicitly approved, in-stock products. Review before committing.")
if __name__=="__main__": main()
