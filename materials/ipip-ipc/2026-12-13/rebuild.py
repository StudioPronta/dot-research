"""Rebuild or verify the public DOT simulator snapshot. Python 3.9+, standard library."""
from pathlib import Path
import json,csv,hashlib,io,sys,re
base=Path(__file__).resolve().parent
def read(name):return json.loads((base/name).read_text(encoding="utf-8"))
def build():
    styles=read('styles.json')
    data=read('templates.json')
    assert len(styles)==8 and len(data['languages'])==7
    assert sorted(n for p in styles for n in p['items'])==list(range(1,33))
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['language','sector','city','question_number','condition','first_turn','followup_0','followup_1','followup_2','followup_3','followup_4','no_reply_note_5'])
    for lang,p in sorted(data['languages'].items()):
        assert len(p['questions'])==60 and len(p['cities'])==16
        for idx,(q,r) in enumerate(p['questions']):
            sector=data['sectors'][idx//10]
            for city,(name,dish) in (sorted(p['cities'].items()) if sector=='food' else [('',('',''))]):
                def render(t):
                    if sector!='food':return t
                    if lang=='it' and name.startswith('A'):t=re.sub(r'\b([Aa]) @',r'\1d @',t)
                    return re.sub(r' ([?!])',lambda m: ('\u202f' if lang=='fr' else ' ')+m[1],t.replace('@',name).replace('#',dish))
                reply=render(r)
                b=p['branches']
                for style in [None]+styles:
                    code='T00'
                    prefix=''
                    if style:
                        code=style['code']
                        cue=style['prefix'][lang]
                        assert len(cue['text'])==cue['unicode_codepoints']
                        prefix=cue['text']+' '
                    ask=render(prefix+q)
                    assert ask==render(prefix)+render(q)
                    w.writerow([lang,sector,city,idx%10+1,code,ask,reply,b[0],reply+' '+b[1],*b[2:]])
    rows=out.getvalue()
    assert len(list(csv.reader(io.StringIO(rows))))==13231
    return rows.encode('utf-8')
if __name__=='__main__':
    data=build()
    if sys.argv[1:]==['--stdout']:
        sys.stdout.buffer.write(data)
    else:
        assert data==(base/'questions.csv').read_bytes()
        for line in (base/'SHA256SUMS').read_text().splitlines():
            digest,name=line.split('  ')
            assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest,name
        print('Verified 13,230 rows and all listed SHA-256 digests.')
