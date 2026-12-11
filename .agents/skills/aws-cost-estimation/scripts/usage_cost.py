"""Linear pricing only. Input JSON: {currency, items:[{name,environment,quantity,price_per_unit,billing_unit_size,unit,source}]}"""
import argparse, json
from decimal import Decimal, InvalidOperation
from pathlib import Path

def number(x):
    d=Decimal(str(x))
    if not d.is_finite() or d<0: raise ValueError('Expected finite nonnegative number')
    return d

def calculate(data):
    if not data.get('currency'): raise ValueError('currency required')
    rows=[]; totals={}
    for item in data['items']:
        for key in ('name','environment','unit','source'):
            if not item.get(key): raise ValueError(f'{key} required')
        q,p,b=(number(item[k]) for k in ('quantity','price_per_unit','billing_unit_size'))
        if b==0: raise ValueError('billing_unit_size must be positive')
        cost=q*p/b; env=item['environment'];totals[env]=totals.get(env,Decimal(0))+cost
        rows.append({**item,'cost':str(cost)})
    return {'currency':data['currency'],'items':rows,'environment_totals':{k:str(v) for k,v in totals.items()},'total':str(sum(totals.values(),Decimal(0)))}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('input',type=Path);args=parser.parse_args()
    try: print(json.dumps(calculate(json.loads(args.input.read_text(encoding='utf-8'))),indent=2))
    except (ValueError,KeyError,TypeError,InvalidOperation,OSError) as e: parser.error(str(e))
