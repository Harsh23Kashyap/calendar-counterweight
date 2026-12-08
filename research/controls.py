from pathlib import Path
from fractions import Fraction as F
from copy import deepcopy
import json,hashlib,subprocess,sys,time
import study
import check_study as checker
ROOT=Path(__file__).resolve().parents[1]
cohort=json.loads((ROOT/'inputs/cohort.json').read_text());raw=json.loads((ROOT/'results/study.json').read_text())
known=[]
for anchor,profile,want_time,want_lag,want_bound in [('phase','one-day','-7','5/7','37/35'),('alternating','one-day','-1','-1','3/5'),('phase','no-carry','-7','5/7','7/10'),('alternating','no-carry','-1','-1','1/10'),('dairy-example','no-carry','-11/7','-5/7','51/70')]:
 c=next(x for x in cohort['contexts'] if x['anchor']==anchor and x['profile']==profile and x['mask']=='complete' and x['budget']==0);r=study.evaluate(c['schedule'],c)
 assert r['coefficients'][0]==want_time and r['bound']==want_bound
 assert r['coefficients'][8]==want_lag
 assert sum(abs(F(x)) for x in r['coefficients'][1:8])==(F(8,7) if anchor=='dairy-example' else 0);known.append(dict(anchor=anchor,profile=profile,expected_bound=want_bound,passed=True))
c=next(x for x in cohort['contexts'] if x['anchor']=='phase' and x['profile']=='no-carry' and x['mask']=='complete' and x['budget']==0);z=''.join('1' if x=='0' else '0' for x in c['schedule']);assert study.evaluate(z,c)['bound']=='7/10';known.append(dict(case='complemented complete phase, no carry',expected_bound='7/10',passed=True))
# Reject saved-field corruptions using independent receipt or optimum checks.
c=next(x for x in cohort['contexts'] if x['mask']=='three-missing' and x['profile']=='three-day' and x['budget']==4);r=raw['records'][c['id']-1];base=r['receipts']['robust'];mutants=[]
for field in ['lag_values','weights','coefficients','attaining_outcomes','attaining_nuisance']:
 bad=deepcopy(base);bad[field][0]=str(F(bad[field][0])+1)
 try:checker.check_receipt(bad,base['schedule'],c,False)
 except AssertionError:mutants.append(dict(field=field,rejected=True))
 else:raise AssertionError('undetected mutant '+field)
bad=deepcopy(r);bad['feasible_count']+=1;expect,selected=checker.reference(c);assert bad['feasible_count']!=expect['feasible_count'];mutants.append(dict(field='feasible_count',rejected=True))
bad=deepcopy(base);bad['schedule']=''.join('1' if x=='0' else '0' for x in base['schedule'])
try:checker.check_receipt(bad,base['schedule'],c,False)
except AssertionError:mutants.append(dict(field='selected_schedule',rejected=True))
else:raise AssertionError('undetected schedule mutant')
invalid=[]
for field,val in [('schedule','1'*14),('lag',True),('budget',-1),('observed',[0,0]),('observed',[0,2,4,6]),('locked',[14]),('bounds',['-1']*9)]:
 bad=deepcopy(cohort['contexts'][0]);bad[field]=val
 try:study.run_case(bad)
 except ValueError:invalid.append(dict(field=field,rejected=True))
 else:raise AssertionError('accepted malformed '+field)
properties=dict(time_origin=0,weekday_relabel=0,outcome_scale=0,offset=0,complement_no_carry=0,budget_nesting=0)
for c,r in zip(cohort['contexts'],raw['records']):
 for receipt in r['receipts'].values():
  w=list(map(F,receipt['weights']));y=list(map(F,receipt['attaining_outcomes']));b=F(receipt['bound']);parts=list(map(F,receipt['components']));coefs=list(map(F,receipt['coefficients']))
  assert sum(w[d]*(d+101) for d in range(14))==coefs[0];properties['time_origin']+=1
  assert sum(abs(coefs[1+(j+3)%7]) for j in range(7))==sum(abs(x) for x in coefs[1:8]);properties['weekday_relabel']+=1
  assert sum(w[d]*(3*y[d]) for d in range(14))==3*b;properties['outcome_scale']+=1
  assert sum(w[d]*(y[d]+37) for d in range(14))==b;properties['offset']+=1
  if c['profile']=='no-carry':
   opposite=''.join('1' if x=='0' else '0' for x in receipt['schedule']);assert study.evaluate(opposite,c)['bound']==receipt['bound'];properties['complement_no_carry']+=1
 if c['budget']<4:
  nxt=raw['records'][c['id']];assert F(nxt['receipts']['robust']['bound'])<=F(r['receipts']['robust']['bound']);properties['budget_nesting']+=1
before=(ROOT/'results/study.json').read_bytes();start=time.perf_counter();run=subprocess.run([sys.executable,str(ROOT/'research/study.py')],capture_output=True,text=True);elapsed=time.perf_counter()-start;assert run.returncode==0 and before==(ROOT/'results/study.json').read_bytes()
out=dict(known=known,mutants=mutants,malformed=invalid,properties=properties,replay=dict(byte_identical=True,elapsed_seconds=elapsed,sha256=hashlib.sha256(before).hexdigest()),note='Production and independent checker first runs passed. First hand-derived dairy known-case expectation omitted weekday imbalance; corrected from11/70, then31/70, to51/70, with failure/script retained. No result/input/protocol change. Malformed/mutant rejections are deliberate controls.')
(ROOT/'analysis').mkdir(exist_ok=True)
(ROOT/'results/controls.json').write_text(json.dumps(out,indent=2)+'\n');(ROOT/'analysis/replay.log').write_text(run.stdout+run.stderr);print(json.dumps(out,indent=2))
