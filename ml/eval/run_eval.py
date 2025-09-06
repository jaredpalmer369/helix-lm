import json, sys, time, statistics

def load_jsonl(path):
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]

def dummy_score(ref, pred):
    return float(ref.strip().lower() == pred.strip().lower())

def evaluate(baseline_fn, candidate_fn, eval_items):
    lat_b, lat_c, scores = [], [], []
    for ex in eval_items:
        t0 = time.time(); _ = baseline_fn(ex["input"]); lat_b.append((time.time()-t0)*1000)
        t0 = time.time(); c = candidate_fn(ex["input"]); lat_c.append((time.time()-t0)*1000)
        scores.append(dummy_score(ex.get("output",""), c))
    def p95(xs): 
        xs = sorted(xs); 
        return xs[int(0.95*(len(xs)-1))] if xs else 0
    return {
        "cand": sum(scores)/max(1,len(scores)),
        "b_p50": statistics.median(lat_b) if lat_b else 0,
        "b_p95": p95(lat_b),
        "c_p50": statistics.median(lat_c) if lat_c else 0,
        "c_p95": p95(lat_c),
        "n": len(scores)
    }

# TODO: replace with real calls
def baseline_fn(prompt:str)->str:
    return ""
def candidate_fn(prompt:str)->str:
    return "placeholder"

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv)>1 else "ml/data/eval/v0/dev.jsonl"
    items = load_jsonl(path)
    res = evaluate(baseline_fn, candidate_fn, items)
    print("| suite | baseline | helix-lm | Δ | p50(ms) | p95(ms) | n |")
    print(f"| v0    |    -     | {res['cand']:.2f} |  - | {res['c_p50']:.0f} | {res['c_p95']:.0f} | {res['n']} |")
