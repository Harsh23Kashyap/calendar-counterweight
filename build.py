from pathlib import Path
import json,hashlib,shutil
ROOT=Path(__file__).resolve().parent

def build():
    out=ROOT/'website';out.mkdir(exist_ok=True)
    inputs=json.loads((ROOT/'inputs/cohort.json').read_text());results=json.loads((ROOT/'results/study.json').read_text());seal=json.loads((ROOT/'seal.json').read_text())
    for path,sha in seal['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==sha
    data=dict(schema='calendar-site-v1',cases=[dict(config=c,result=r) for c,r in zip(inputs['contexts'],results['records'])],summary=results['summary'],seal=seal,raw_study_sha256=hashlib.sha256((ROOT/'results/study.json').read_bytes()).hexdigest(),sources=dict(paper='https://doi.org/10.1145/3772318.3791551',author_pdf='https://people.cs.umass.edu/~rkarkar/pubs/conf-chi26-CASEbot.pdf'))
    payload=json.dumps(data,separators=(',',':'),ensure_ascii=False).encode();(out/'data.json').write_bytes(payload);sha=hashlib.sha256(payload).hexdigest()
    js=(ROOT/'src/app.js').read_bytes();app='app.'+hashlib.sha256(js).hexdigest()[:16]+'.js'
    for old in out.glob('app.*.js'):old.unlink()
    (out/app).write_bytes(js);shutil.copy2(ROOT/'src/style.css',out/'style.css');(out/'index.html').write_text((ROOT/'src/index.html').read_text().replace('PAYLOAD_SHA',sha).replace('APP_FILE',app))
    (out/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Calendar not found</title><h1>This calendar page does not exist.</h1><p><a href="/calendar-counterweight/">Return to Calendar Counterweight</a></p></html>')
    print(json.dumps(dict(app=app,payload_bytes=len(payload),payload_sha256=sha)))
if __name__=='__main__':build()
