"""Recall@5 and Recall@10 per model against hand labels.

labels.json (gitignored): {"t1": [row numbers on that query's sheet that truly match]}
Prints numbers only from what was retrieved and labelled. Run stage B with --rerank.
"""
import json
import sys
from pathlib import Path

from pool import HERE, OUT, query_vec

from storyengine import config, match, reference


def ranked(q, model, rerank):
    v = query_vec(q, model)
    cands = match.stage_a(v, model, 2.0, k=config.STAGE_A_K if rerank else 10)
    if not rerank:
        keys = [f'{c["asset_id"]}:{c["shot"]}' for c in cands]
    else:
        if q.get("text"):
            scene, keyvecs, tv = {"id": q["id"]}, v.reshape(1, -1), v
        else:
            scene = reference.template(q["ref"])["scenes"][q["scene"]]
            keyvecs, v = reference.scene_vectors(q["ref"], scene, model)
            tv = None
        got = match.stage_b(scene, v, keyvecs, cands, model, 2.0, text_vec=tv)
        keys = [f'{c["source_asset_id"]}:{c["shot"]}' for c in got]
    out = []
    for k in keys:
        if k not in out:
            out.append(k)
    return out


def run(rerank=False):
    queries = {q["id"]: q for q in json.load(open(HERE / "queries.json", encoding="utf-8"))}
    pool = json.load(open(OUT / "pool.json", encoding="utf-8"))
    labels = json.load(open(HERE / "labels.json", encoding="utf-8"))
    table = {}
    for m in config.MODELS:
        r5, r10, hit5, mrr, n = 0, 0, 0, 0, 0
        for qid, good in labels.items():
            rel = {pool[qid][i]["key"] for i in good}
            if not rel:
                continue
            n += 1
            order = ranked(queries[qid], m, rerank)
            r5 += len(rel & set(order[:5])) / len(rel)
            r10 += len(rel & set(order[:10])) / len(rel)
            hit5 += bool(rel & set(order[:5]))
            mrr += next((1 / (i + 1) for i, k in enumerate(order) if k in rel), 0)
        table[m] = {"queries": n, "recall@5": round(r5 / n, 3), "recall@10": round(r10 / n, 3),
                    "hit@5": round(hit5 / n, 3), "mrr": round(mrr / n, 3)}
    print(json.dumps({"rerank": rerank, **table}, indent=1))
    return table


if __name__ == "__main__":
    run("--rerank" in sys.argv)
