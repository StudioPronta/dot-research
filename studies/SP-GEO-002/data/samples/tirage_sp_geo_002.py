import json,random,pyarrow.parquet as pq
SEED=20261215
t=pq.read_table("search-arena/sa24k.parquet",columns=["primary_intent"]).to_pylist()
A=sorted(x["row"] for x in json.load(open("search-arena/candidats-v2-brouillon.json")))
rec=[i for i,r in enumerate(t) if r["primary_intent"]=="Recommendation" and i not in set(A)]
rB=random.Random(SEED); B=sorted(rB.sample(rec,300))
rC=random.Random(SEED+1); C=sorted(rC.sample(range(len(t)),1000))
json.dump({"seed":SEED,"A":A,"B":B,"C":C,"B_pool":len(rec)},open("echantillons-sp-geo-002.json","w"))
print(len(A),len(B),len(C),len(rec),"overlap A-C",len(set(A)&set(C)))
