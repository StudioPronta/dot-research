# Comptage gratuit, sans IA : messages utilisateur de Search Arena qui passent la règle intention ET secteur.
import json,re,collections,pyarrow.parquet as pq
L=json.load(open("MOTS-DECLENCHEURS-v2-BROUILLON.json"))
ex=[e.lower() for e in L["exclusions_connues_du_passage_1"]]
def rx(words,zh):
    if zh: return re.compile("|".join(map(re.escape,words)))
    return re.compile(r"(?<![\w])("+"|".join(map(re.escape,sorted(words,key=len,reverse=True)))+r")(?![\w])",re.I)
langs=["en","fr","de","es","bg","zh"]
I={l:rx(L["intention"][l],l=="zh") for l in langs}
S={(s,l):rx(L["secteur"][s][l],l=="zh") for s in L["secteur"] for l in langs}
t=pq.read_table("search-arena/sa24k.parquet",columns=["messages_a","languages","primary_intent","system_a_metadata"]).to_pylist()
tot=collections.Counter(); hit=collections.Counter(); sec=collections.Counter(); intents=collections.Counter(); ctry=collections.Counter()
hits=[]
for i,r in enumerate(t):
    txt=" \n ".join(m["content"] or "" for m in r["messages_a"] if m["role"]=="user")
    lo=txt.lower(); lg=",".join(r["languages"] or []) or "?"
    tot[lg]+=1
    c=(r["system_a_metadata"] or {}).get("client_country") or "?"; ctry[c]+=1
    intents[r["primary_intent"]]+=1
    if any(e in lo for e in ex): continue
    for l in langs:
        if I[l].search(txt):
            ss=[s for s in L["secteur"] if S[(s,l)].search(txt)]
            if ss:
                hit[lg]+=1; [sec[s] for s in ss]
                for s in ss: sec[s]+=1
                hits.append({"row":i,"lang":lg,"pays":c,"secteurs":ss,"intent":r["primary_intent"]}); break
json.dump(hits,open("search-arena/candidats-v2-brouillon.json","w"),ensure_ascii=False)
print("total",len(t),"candidats",len(hits))
print("langues (total / candidats):",[(k,tot[k],hit[k]) for k,_ in tot.most_common(15)])
print("bulgare total:",sum(v for k,v in tot.items() if "Bulgarian" in k or "bg" in k.split(",")),"| pays BG:",ctry.get("BG",0),ctry.get("Bulgaria",0))
print("secteurs:",dict(sec)); print("intentions:",intents.most_common(12)); print("pays top:",ctry.most_common(10))
