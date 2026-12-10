"""Compare baseline and current synthetic class distributions using total variation distance and Jensen-Shannon divergence."""
import argparse, json, math, re
from pathlib import Path

def require(ok):
    if not ok: raise ValueError('Invalid input schema or value')

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high)
    return x

def label(x):
    require(isinstance(x,str) and 0 < len(x) <= 200 and x.strip()==x and all(c.isprintable() for c in x))
    return x

def rows(x, maximum=10000):
    require(isinstance(x,list) and len(x)<=maximum)
    return x

def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()))
    return x

def analyze(p):
    fields(p,'baseline current');a,b=p['baseline'],p['current'];require(isinstance(a,dict) and isinstance(b,dict) and len(a)+len(b)<=20000)
    for d in (a,b):
        for k,v in d.items():label(k);integer(v)
    sa,sb=sum(a.values()),sum(b.values());require(sa>0 and sb>0);tv=js=0.0
    for k in sorted(set(a)|set(b)):
        x,y=a.get(k,0)/sa,b.get(k,0)/sb;m=(x+y)/2
        tv+=abs(x-y)/2
        if x:js+=x*math.log2(x/m)/2
        if y:js+=y*math.log2(y/m)/2
    return {'total_variation':tv,'js_divergence_bits':js,'baseline_total':sa,'current_total':sb}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file())
        with args.input.open('rb') as f: data=f.read(4_000_001)
        require(len(data)<=4_000_000)
        result=analyze(json.loads(data))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')
if __name__=='__main__': main()
