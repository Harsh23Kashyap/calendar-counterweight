from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
import json,hashlib
ROOT=Path(__file__).resolve().parents[1]

def validate(c):
    if len(c['schedule'])!=14 or set(c['schedule'])-{'0','1'} or c['schedule'].count('1')!=7:raise ValueError('balanced14bit schedule required')
    if type(c['lag']) is not int or c['lag'] not in (1,3):raise ValueError('lag1or3 required')
    if type(c['budget']) is not int or c['budget'] not in range(15):raise ValueError('invalid edit budget')
    obs=c['observed']
    if not obs or any(type(d)is not int or d not in range(14) for d in obs) or len(set(obs))!=len(obs):raise ValueError('invalid observed days')
    if not any(c['schedule'][d]=='1' for d in obs) or not any(c['schedule'][d]=='0' for d in obs):raise ValueError('both observed conditions required')
    if any(type(d)is not int or d not in range(14) for d in c['locked']) or len(set(c['locked']))!=len(c['locked']):raise ValueError('invalid locks')
    if len(c['bounds'])!=9 or any(F(x)<0 for x in c['bounds']):raise ValueError('nine nonnegative bounds required')

@lru_cache(None)
def metrics(z,obs,lag):
    n1=sum(int(z[d]) for d in obs);n0=len(obs)-n1
    if not n1 or not n0:raise ValueError('missing comparison condition')
    w=[F(int(z[d]),n1)-F(1-int(z[d]),n0) if d in obs else F(0) for d in range(14)]
    l=[sum(F(int(z[t]),lag) for t in range(max(0,d-lag),d)) for d in range(14)]
    c=[sum(w[d]*d for d in range(14))]+[sum(w[d] for d in range(j,14,7)) for j in range(7)]+[sum(a*b for a,b in zip(w,l))]
    return w,l,c,F(1,n1)+F(1,n0)

@lru_cache(None)
def calendars():
    result=[]
    for ones in combinations(range(14),7):
        s=['0']*14
        for d in ones:s[d]='1'
        result.append(''.join(s))
    return tuple(sorted(result))

def evaluate(z,c):
    w,l,coefs,variance=metrics(z,tuple(c['observed']),c['lag']);bounds=list(map(F,c['bounds']))
    parts=[abs(a)*b for a,b in zip(coefs,bounds)];witness=[b*((a>0)-(a<0)) for a,b in zip(coefs,bounds)]
    y=[witness[0]*d+witness[1+d%7]+witness[8]*l[d] for d in range(14)]
    bias=sum(a*b for a,b in zip(w,y));assert bias==sum(parts)
    return dict(schedule=z,changed_days=[d for d in range(14) if z[d]!=c['schedule'][d]],coefficients=list(map(str,coefs)),components=list(map(str,parts)),bound=str(sum(parts)),weights=list(map(str,w)),lag_values=list(map(str,l)),attaining_nuisance=list(map(str,witness)),attaining_outcomes=list(map(str,y)),attained_bias=str(bias),noise_variance_factor=str(variance))

def run_case(c):
    validate(c);obs=c['observed'];original=c['schedule'];n1=sum(int(original[d]) for d in obs)
    candidates=[z for z in calendars() if all(z[d]==original[d] for d in c['locked']) and sum(int(z[d]) for d in obs)==n1]
    bound=lambda z:sum(abs(a)*F(b) for a,b in zip(metrics(z,tuple(obs),c['lag'])[2],c['bounds']))
    edits=lambda z:sum(a!=b for a,b in zip(z,original))
    weekday=lambda z:sum(abs(a) for a in metrics(z,tuple(obs),c['lag'])[2][1:8])
    trend=lambda z:abs(metrics(z,tuple(obs),c['lag'])[2][0])
    limited=[z for z in candidates if edits(z)<=c['budget']]
    robust=min(limited,key=lambda z:(bound(z),edits(z),z));control=min(limited,key=lambda z:(weekday(z),trend(z),edits(z),z));oracle=min(candidates,key=lambda z:(bound(z),edits(z),z))
    rb,cb=bound(robust),bound(control)
    receipts={name:evaluate(z,c) for name,z in [('original',original),('weekday',control),('robust',robust),('oracle',oracle)]}
    return dict(id=c['id'],feasible_count=len(limited),oracle_feasible_count=len(candidates),robust_primary_ties=sum(bound(z)==rb for z in limited),weekday_primary_ties=sum(weekday(z)==weekday(control) for z in limited),oracle_primary_ties=sum(bound(z)==bound(oracle) for z in candidates),verdict='lower' if rb<cb else 'tie' if rb==cb else 'higher',receipts=receipts)

def summarize(records):
    out=dict(contexts=len(records),lower=sum(r['verdict']=='lower' for r in records),tie=sum(r['verdict']=='tie' for r in records),higher=sum(r['verdict']=='higher' for r in records))
    for name in ['original','weekday','robust','oracle']:
        vals=sorted(F(r['receipts'][name]['bound']) for r in records);out[name]=dict(zero_bound=sum(v==0 for v in vals),mean=str(sum(vals)/len(vals)),max=str(max(vals)))
    out['robust_strictly_below_original']=sum(F(r['receipts']['robust']['bound'])<F(r['receipts']['original']['bound']) for r in records)
    out['robust_above_oracle']=sum(F(r['receipts']['robust']['bound'])>F(r['receipts']['oracle']['bound']) for r in records)
    out['robust_has_larger_individual_component_than_weekday']=sum(any(F(a)>F(b) for a,b in zip(r['receipts']['robust']['components'],r['receipts']['weekday']['components'])) for r in records)
    return out

if __name__=='__main__':
    seal=json.loads((ROOT/'seal.json').read_text())
    for path,sha in seal['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==sha
    cohort=json.loads((ROOT/'inputs/cohort.json').read_text());records=[run_case(c) for c in cohort['contexts']]
    out=dict(schema='calendar-results-v1',seal=seal,records=records,summary=summarize(records))
    (ROOT/'results/study.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['summary'],indent=2))
