"""Command line. Each skill runs one of these: python -m storyengine <command>."""
import argparse
import json
import sys

from . import config, store


def main(argv=None):
    p = argparse.ArgumentParser(prog="storyengine")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("seed")
    a.add_argument("--no-drive", action="store_true", help="skip the slow read of new transcripts")
    a = sub.add_parser("index")
    a.add_argument("--top", action="append", default=[])
    a.add_argument("--limit", type=int, default=0)
    a.add_argument("--min-dur", type=float, default=0)
    a.add_argument("--max-dur", type=float, default=1e9)
    a.add_argument("--ids", default="")
    a.add_argument("--models", default=config.ACTIVE_MODEL)
    a = sub.add_parser("analyze")
    a.add_argument("source")
    a.add_argument("--no-transcript", action="store_true")
    a = sub.add_parser("match")
    a.add_argument("ref")
    a.add_argument("--model", default=None)
    a = sub.add_parser("search")
    a.add_argument("text")
    a.add_argument("--model", default=None)
    a.add_argument("-k", type=int, default=5)
    sub.add_parser("status")
    a = sub.add_parser("serve")
    a.add_argument("--port", type=int, default=8765)
    args, rest = p.parse_known_args(argv)

    if args.cmd == "seed":
        from . import seed
        print("assets", seed.seed_assets(), "transcripts", seed.seed_transcripts(not args.no_drive))
    elif args.cmd == "index":
        from . import indexer
        where = "excluded=0 AND path IS NOT NULL AND dup_of IS NULL"
        qs = ",".join("?" * len(args.top))
        rows = store.q(f"SELECT id FROM assets WHERE {where} AND top IN ({qs}) AND COALESCE(dur,1e9)>=? AND COALESCE(dur,0)<=? "
                       "ORDER BY COALESCE(star,0) DESC, cinematic_ok DESC, id", (*args.top, args.min_dur, args.max_dur))
        ids = [r["id"] for r in rows]
        if args.ids:
            ids = args.ids.split(",")
        if args.limit:
            ids = ids[:args.limit]
        ms = args.models.split(",")

        def prog(i, n, r):
            if i % 10 == 0 or i == n:
                print(f"{i}/{n} {r['status']}", flush=True)
        print(json.dumps(indexer.index_many(ids, ms, prog)))
    elif args.cmd == "analyze":
        from . import reference
        rid = reference.import_url(args.source) if "://" in args.source else reference.import_file(args.source)
        t = reference.analyze(rid, with_transcript=not args.no_transcript)
        print(json.dumps({"ref_id": rid, "editing": t["editing"], "speech": t.get("speech")}, indent=1))
    elif args.cmd == "match":
        from . import match, reference
        r = match.match_template(reference.template(args.ref), args.model)
        for x in r:
            c = x["chosen"]
            print(x["scene"]["id"], x["status"], c and (c["name"], c["source_start"], c["source_end"],
                                                        c["similarity_score"], c["reason"]))
    elif args.cmd == "search":
        from . import clipmodel, match
        m = args.model or config.ACTIVE_MODEL
        v = clipmodel.get(m).embed_text([args.text])[0]
        for c in match.stage_a(v, m, 2.0, k=args.k):
            print(round(c["cos"], 3), c["name"], c["source_start"], c["source_end"], c["top"])
    elif args.cmd == "status":
        from . import vectors
        print(json.dumps({"assets": store.one("SELECT count(*) n FROM assets")["n"],
                          "with_path": store.one("SELECT count(*) n FROM assets WHERE path IS NOT NULL")["n"],
                          "transcripts": store.one("SELECT count(*) n FROM transcripts")["n"],
                          "segments": store.one("SELECT count(*) n FROM segments")["n"],
                          "vectors": {m: vectors.size(m) for m in config.MODELS}}, indent=1))
    elif args.cmd == "serve":
        import uvicorn
        uvicorn.run("storyengine.api:app", host="127.0.0.1", port=args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
