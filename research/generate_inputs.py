from pathlib import Path
from itertools import product
import json
ROOT=Path(__file__).resolve().parents[1]

def generate():
    anchors=[('alternating','10101010101010'),('phase','11111110000000'),('dairy-example','10101010110100')]
    masks=[('complete',list(range(14))),('weekdays',[d for d in range(14) if d%7<5]),('first-ten',list(range(10))),('three-missing',[d for d in range(14) if d not in [2,7,11]])]
    profiles=[('no-carry',1,'0'),('one-day',1,'1/2'),('three-day',3,'1/2')]
    contexts=[]
    for (anchor,z),(mask,obs),(profile,lag,carry),budget in product(anchors,masks,profiles,[0,2,4]):
        contexts.append(dict(id=len(contexts)+1,anchor=anchor,schedule=z,mask=mask,observed=obs,profile=profile,lag=lag,bounds=['1/10']+['1/2']*7+[carry],budget=budget,locked=[0,13]))
    return dict(schema='calendar-input-v1',days=14,contexts=contexts)

if __name__=='__main__':
    (ROOT/'inputs/cohort.json').write_text(json.dumps(generate(),indent=2)+'\n')
    print('Generated108 inputs; no scores computed.')
