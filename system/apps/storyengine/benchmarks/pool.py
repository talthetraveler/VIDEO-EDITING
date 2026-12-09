"""Pools the top 10 of every model for each query into sheets a person labels by looking.

queries.json (gitignored): [{"id": "t1", "text": "..."}, {"id": "i1", "ref": "<ref id>", "scene": 3}]
Writes results/pool.json and results/<query>.jpg with rows numbered for labels.json.
"""
import json
from pathlib import Path

from storyengine import clipmodel, config, match, reference, strips

HERE = Path(__file__).parent
OUT = HERE / "results"


def query_vec(q, model):
    if q.get("text"):
        return clipmodel.get(model).embed_text([q["text"]])[0]
    sc = reference.template(q["ref"])["scenes"][q["scene"]]
    return reference.scene_vectors(q["ref"], sc, model)[1]


def run():
    OUT.mkdir(exist_ok=True)
    queries = json.load(open(HERE / "queries.json", encoding="utf-8"))
    pool = {}
    for q in queries:
        items, seen = [], {}
        for m in config.MODELS:
            for c in match.stage_a(query_vec(q, m), m, 2.0, k=10):
                key = f'{c["asset_id"]}:{c["shot"]}'
                if key not in seen:
                    seen[key] = len(items)
                    items.append({"key": key, "path": c["path"], "source_start": c["source_start"],
                                  "source_end": c["source_end"], "label": f'{len(items)} {c["name"]}'})
        pool[q["id"]] = items
        strips.sheet(items, OUT / f'{q["id"]}.jpg', n=4, width=120, title=q.get("text") or f'scene {q["scene"]}')
        print(q["id"], len(items), flush=True)
    json.dump(pool, open(OUT / "pool.json", "w", encoding="utf-8"))


if __name__ == "__main__":
    run()
