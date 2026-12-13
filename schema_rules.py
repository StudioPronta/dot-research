"""Generate exchange study constraints from the actual catalogue and protocol registry."""
import json,csv
from pathlib import Path
from itertools import product
def read(name):return json.loads(Path(name).read_text(encoding='utf8'))
def arms(key):
    code=key.split('_')[0]
    if code in ('29','29b','31','32'):
        return ['r'+i for i in {'29':'10','29b':'16','31':'23','32':'45'}[code]]
    if code in ('42','43'):
        return ['c'+a+b+c for a,b,c in product('01','01','01' if code=='42' else '0')]
    if code in ('41','44'):
        return ['p'+i+s for i in '01' for s in (['10','11','n'] if code=='41' else ['00','01','10','11'])]
    raise ValueError(key)
def build():
    s=read('schemas/exchange.base.json')
    props=s['properties']
    reg=read('manifest.json')
    cat=read(reg['research_register'])
    assert reg['catalogue_version']==read('research/catalogue-history.json')['version']
    ids={x['id']:x['version'] for x in reg['protocols']}
    ids.update({x['id']:reg['catalogue_version'] for x in cat})
    props['target']['enum']=sorted(ids)
    keys={k:x['id'] for x in cat for k in x['contrasts']}
    assert len(keys)==sum(len(x['contrasts']) for x in cat)
    props['contrast']['enum']=sorted(keys)
    with open('research/data/recognition.csv',encoding='utf8') as f:
        blocks=sorted({int(x['block']) for x in csv.DictReader(f)})
    props['block']={'type':'integer','enum':blocks}
    def rule(field,value,then):
        s['allOf'].append({'if':{'required':[field],'properties':{field:{'enum':value}}},'then':then})
    history=read('research/catalogue-history.json')['revisions']
    assert sorted(x['version'] for x in history)==list(range(1,reg['catalogue_version']+1))
    assert set(history[-1]['targets'])=={x['id'] for x in cat}
    versions={}
    for k,v in ids.items():
        valid=tuple(x['version'] for x in history if k in x['targets']) if k.startswith('SP-') else tuple(range(1,v+1))
        versions.setdefault(valid,[]).append(k)
    for valid,targets in sorted(versions.items()):
        rule('target',sorted(targets),{'properties':{'target_version':{'enum':list(valid)}}})
    for k,target in keys.items():
        rule('contrast',[k],{'required':['target'],'properties':{'target':{'const':target},'case':{'maximum':119},'arm':{'enum':arms(k)}}})
    for x in cat:
        if x['contrasts']:
            rule('target',[x['id']],{'properties':{'case':{'maximum':119},'arm':{'enum':sorted({a for k in x['contrasts'] for a in arms(k)})}}})
    rule('target',['SP-27','SP-28'],{'properties':{'case':False,'arm':False}})
    rule('target',sorted(set(ids)-{'SP-27','SP-28'}),{'properties':{'block':False}})
    return s
if __name__=='__main__':
    Path('schemas/exchange.schema.json').write_text(json.dumps(build(),indent=2,ensure_ascii=False)+'\n',encoding='utf8')
