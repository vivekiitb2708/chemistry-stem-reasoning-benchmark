"""Score supplied numerical answers, not hidden reasoning or live AI behavior."""
import argparse,json,math
from pathlib import Path
from collections import Counter,defaultdict
ROOT=Path(__file__).parent

def score(case,response):
    if response is None: return 'missing_response'
    if not isinstance(response,dict): return 'invalid_response'
    value=response.get('value')
    if type(value) not in (int,float): return 'invalid_number'
    try:
        if not math.isfinite(value): return 'invalid_number'
    except OverflowError: return 'invalid_number'
    if response.get('unit')!=case['unit']: return 'wrong_unit'
    if not math.isclose(value,case['expected'],rel_tol=case['rtol'],abs_tol=case['atol']): return 'wrong_value'
    return 'pass'

def evaluate(cases,responses):
    if not isinstance(responses,dict): raise ValueError('Responses must be an object keyed by ID')
    ids={c['id'] for c in cases}
    if len(ids)!=len(cases): raise ValueError('Duplicate case IDs')
    if set(responses)-ids: raise ValueError('Unknown response IDs')
    rows=[dict(id=c['id'],category=c['category'],result=score(c,responses.get(c['id']))) for c in cases]
    def summarize(items):
        counts=Counter(r['result'] for r in items); n=len(items)
        return dict(total=n,passed=counts['pass'],accuracy=counts['pass']/n if n else 0,outcomes=dict(sorted(counts.items())))
    groups=defaultdict(list)
    for row in rows: groups[row['category']].append(row)
    return dict(overall=summarize(rows),by_category={k:summarize(v) for k,v in sorted(groups.items())},cases=rows)

def demo(cases):
    r={c['id']:dict(value=c['expected'],unit=c['unit']) for c in cases}
    r[cases[0]['id']]['value']*=2
    r[cases[1]['id']]['unit']='invalid'
    r[cases[2]['id']]['value']='not numeric'
    del r[cases[3]['id']]
    return r

def main():
    p=argparse.ArgumentParser(description=__doc__); g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--demo',action='store_true'); g.add_argument('--responses',type=Path)
    p.add_argument('--output',type=Path,default=ROOT/'report.json'); a=p.parse_args()
    cases=json.loads((ROOT/'data/benchmark.json').read_text()); responses=demo(cases) if a.demo else json.loads(a.responses.read_text())
    report=evaluate(cases,responses); report['source']='oracle-derived synthetic demo' if a.demo else 'supplied responses; provenance unverified'
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n'); print(json.dumps(report['overall'],indent=2))
if __name__=='__main__': main()
