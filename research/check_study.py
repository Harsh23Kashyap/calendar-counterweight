"""Independent integer calendar enumeration and direct response-box checks."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
import json,hashlib
ROOT=Path(__file__).resolve().parents[1]

@lru_cache(None)
def arrays():
    return tuple(format(i,'014b') for i in range(16384) if i.bit_count()==7)

@lru_cache(None)
def integer_design(z,observed,lag):
    n=sum(z[d]=='1' for d in observed);m=len(observed)-n
    assert n>0 and m>0
    q=n*m;v=[m if z[d]=='1' else -n if d in observed else 0 for d in range(14)]
    # Set both assignments to zero when the outcome is unobserved.
    v=[v[d] if d in observed else 0 for d in range(14)]
    history=[sum(z[j]=='1' for j in range(14) if 0<d-j<=lag) for d in range(14)]
    t=sum(v[d]*d for d in range(14));week=[sum(v[d] for d in range(14) if d%7==j) for j in range(7)];h=sum(v[d]*history[d] for d in range(14))
    return q,v,history,t,week,h

def integer_score(z,c):
    q,v,hist,t,week,h=integer_design(z,tuple(c['observed']),c['lag']);lag=c['lag']
    return abs(t)*lag+sum(abs(x) for x in week)*5*lag+(5*abs(h) if Q(c['bounds'][8]) else 0)

def reference(c):
    original=c['schedule'];obs=c['observed'];n=sum(original[d]=='1' for d in obs);lag=c['lag']
    full=[z for z in arrays() if not any(z[d]!=original[d] for d in c['locked']) and sum(z[d]=='1' for d in obs)==n]
    changed=lambda z:sum(z[d]!=original[d] for d in range(14))
    allowed=[z for z in full if changed(z)<=c['budget']]
    weekday=lambda z:sum(abs(x) for x in integer_design(z,tuple(obs),lag)[4])
    time=lambda z:abs(integer_design(z,tuple(obs),lag)[3])
    score=lambda z:integer_score(z,c)
    selected={'original':original,'weekday':min(allowed,key=lambda z:(weekday(z),time(z),changed(z),z)),'robust':min(allowed,key=lambda z:(score(z),changed(z),z)),'oracle':min(full,key=lambda z:(score(z),changed(z),z))}
    rb,wb=score(selected['robust']),score(selected['weekday'])
    result=dict(id=c['id'],feasible_count=len(allowed),oracle_feasible_count=len(full),robust_primary_ties=sum(score(z)==rb for z in allowed),weekday_primary_ties=sum(weekday(z)==weekday(selected['weekday']) for z in allowed),oracle_primary_ties=sum(score(z)==score(selected['oracle']) for z in full),verdict='lower' if rb<wb else 'tie' if rb==wb else 'higher')
    return result,selected

def check_receipt(got,z,c,corner_check=True):
    assert got['schedule']==z
    q,v,hist,t,week,h=integer_design(z,tuple(c['observed']),c['lag']);lag=c['lag'];coefs=[Q(t,q)]+[Q(x,q) for x in week]+[Q(h,q*lag)]
    bound=Q(integer_score(z,c),10*q*lag);witness=[Q(c['bounds'][i])*((x>0)-(x<0)) for i,x in enumerate(coefs)]
    outcomes=[witness[0]*d+witness[1+d%7]+witness[8]*Q(hist[d],lag) for d in range(14)]
    expected=dict(schedule=z,changed_days=[d for d in range(14) if z[d]!=c['schedule'][d]],coefficients=list(map(str,coefs)),components=[str(abs(x)*Q(b)) for x,b in zip(coefs,c['bounds'])],bound=str(bound),weights=[str(Q(x,q)) for x in v],lag_values=[str(Q(x,lag)) for x in hist],attaining_nuisance=list(map(str,witness)),attaining_outcomes=list(map(str,outcomes)),attained_bias=str(sum(Q(v[d],q)*outcomes[d] for d in range(14))),noise_variance_factor=str(Q(len(c['observed']),q)))
    assert got==expected,[(k,got.get(k),val) for k,val in expected.items() if got.get(k)!=val]
    assert Q(expected['attained_bias'])==bound
    if corner_check:
        carry=bool(Q(c['bounds'][8]));lo=hi=None
        # Directly build daily response vectors at every box corner, not dot-product norm.
        for signs in product((-1,1),repeat=9):
            response=[signs[0]*d*lag+signs[1+d%7]*5*lag+(signs[8]*5*hist[d] if carry else 0) for d in range(14)]
            numerator=sum(v[d]*response[d] for d in range(14))
            lo=numerator if lo is None else min(lo,numerator);hi=numerator if hi is None else max(hi,numerator)
        assert Q(hi,10*q*lag)==bound and Q(lo,10*q*lag)==-bound
    return bound

def verify_all(inputs,data):
    assert len(inputs['contexts'])==len(data['records'])==108
    bounds={name:[] for name in ['original','weekday','robust','oracle']};counts=dict(lower=0,tie=0,higher=0);below=gap=tradeoff=0
    for c,got in zip(inputs['contexts'],data['records']):
        expected,selected=reference(c)
        for k,v in expected.items():assert got[k]==v,(c['id'],k,got[k],v)
        counts[expected['verdict']]+=1
        for name,z in selected.items():bounds[name].append(check_receipt(got['receipts'][name],z,c))
        below+=bounds['robust'][-1]<bounds['original'][-1];gap+=bounds['robust'][-1]>bounds['oracle'][-1]
        tradeoff+=any(Q(a)>Q(b) for a,b in zip(got['receipts']['robust']['components'],got['receipts']['weekday']['components']))
    summary=dict(contexts=108,**counts)
    for name,vs in bounds.items():summary[name]=dict(zero_bound=sum(v==0 for v in vs),mean=str(sum(vs)/108),max=str(max(vs)))
    summary.update(robust_strictly_below_original=below,robust_above_oracle=gap,robust_has_larger_individual_component_than_weekday=tradeoff)
    assert data['summary']==summary
    return dict(contexts=108,selected_receipts=432,all_policy_optima_ties_constraints_and_saved_fields_checked=True,corner_response_evaluations=108*4*512,summary_exact_match=True,method='independent integer bitmask enumeration and direct daily response simulation of all512 box corners per receipt')

if __name__=='__main__':
    cohort=json.loads((ROOT/'inputs/cohort.json').read_text());data=json.loads((ROOT/'results/study.json').read_text());out=verify_all(cohort,data)
    for path,sha in data['seal']['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==sha
    (ROOT/'results/independent-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
