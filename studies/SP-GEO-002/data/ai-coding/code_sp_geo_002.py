# SP-GEO-002 coding run. Coders: qwen3:8b (local, Ollama, open weights) and Mistral (API, version pinned at run start).
# Usage: python code_sp_geo_002.py <coder> [limit]   coder in {qwen, mistral}
import json, os, sys, time, urllib.request, pyarrow.parquet as pq
ROOT = os.path.dirname(os.path.abspath(__file__))
CODER = sys.argv[1]; LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else None
OUT = os.path.join(ROOT, f"coding/sp-geo-002-{CODER}.jsonl")
os.makedirs(os.path.join(ROOT, "coding"), exist_ok=True)
MISTRAL_MODEL = os.environ.get("MISTRAL_MODEL", "mistral-medium-latest")

SYSTEM = """You are a research coder applying a fixed codebook. Read the USER turns of one conversation with an AI assistant.
Step 1 eligibility, one label:
LOCAL = the user asks the assistant to find, recommend, compare or locate a physical business or service provider the user could visit or call in a specific place (named, or implied "near me").
NOT_LOCAL = anything else (online products, recipes, general health advice, business plans, fiction, translation, or a question about one already-chosen business such as its address or hours only).
UNSURE = you cannot decide.
Step 2, only if LOCAL:
sector: FOOD_SERVICE | HEALTH | FOOD_RETAIL | OTHER
other_sector: free text if OTHER, else ""
wording: KEYWORD (short query, no full sentence, no stated condition) | CONVERSATIONAL (a sentence or more, or at least one stated condition)
conditions: list from PRICE, DISTANCE_OR_AREA, OPENING_HOURS, ACCESSIBILITY, LANGUAGE_SPOKEN, GROUP_OR_CHILDREN, DIET_OR_ALLERGY, REVIEWS_OR_RATING, AMBIENCE, SPECIALTY_OR_SERVICE, BOOKING_OR_AVAILABILITY, OTHER
language: ISO 639-1 code of the request
quote: at most 15 words copied from the request that justify the codes
Answer with JSON only: {"eligibility":"...","sector":"","other_sector":"","wording":"","conditions":[],"language":"","quote":""}
If NOT_LOCAL or UNSURE, leave the step-2 fields empty."""

def keys():
    env = {}
    p = os.path.join(ROOT, "../Research DOT/Phil-Round-1/keys.env")
    for line in open(p):
        if "=" in line and not line.startswith("#"):
            k, v = line.strip().split("=", 1); env[k] = v.strip().strip('"')
    return env

def post(url, body, headers):
    r = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **headers})
    return json.load(urllib.request.urlopen(r, timeout=300))

def ask(text, K):
    msg = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": "USER TURNS:\n" + text[:6000]}]
    if CODER == "qwen":
        r = post("http://localhost:11434/api/chat", {"model": "qwen3:8b", "messages": msg, "stream": False, "think": False,
                 "format": "json", "options": {"temperature": 0, "seed": 20261215}}, {})
        return r["message"]["content"], "qwen3:8b", {}
    r = post("https://api.mistral.ai/v1/chat/completions", {"model": MISTRAL_MODEL, "messages": msg, "temperature": 0,
             "random_seed": 20261215, "response_format": {"type": "json_object"}}, {"Authorization": "Bearer " + K["MISTRAL_API_KEY"]})
    return r["choices"][0]["message"]["content"], r.get("model", MISTRAL_MODEL), r.get("usage", {})

def main():
    K = keys() if CODER == "mistral" else {}
    S = json.load(open(os.path.join(ROOT, "echantillons-sp-geo-002.json")))
    rows = sorted(set(S["A"]) | set(S["B"]) | set(S["C"]))
    if LIMIT: rows = rows[:LIMIT]
    done = set()
    if os.path.exists(OUT):
        done = {json.loads(l)["row"] for l in open(OUT)}
    t = pq.read_table(os.path.join(ROOT, "search-arena/sa24k.parquet"), columns=["messages_a"]).to_pylist()
    with open(OUT, "a") as f:
        for i in rows:
            if i in done: continue
            text = "\n---\n".join(m["content"] or "" for m in t[i]["messages_a"] if m["role"] == "user")
            rec = {"row": i, "coder": CODER, "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}
            for attempt in range(3):
                try:
                    raw, model, usage = ask(text, K)
                    rec.update(model=model, usage=usage, raw=raw)
                    try: rec["code"] = json.loads(raw)
                    except Exception: rec["code"] = {"eligibility": "PARSE_ERROR"}
                    break
                except Exception as e:
                    rec["error"] = str(e)[:200]; time.sleep(5 * (attempt + 1))
            f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()

if __name__ == "__main__":
    main()
