# Story Engine: architecture

One app. Upload a reel, it reads the reel's editing and its story, picks a real story from
Tal's life, writes a voiceover, finds the footage for each line, and cuts a video he can change.

## Adaptations from the two specs

| Spec | Here | Why |
|---|---|---|
| Next.js + Tailwind | One served page, plain JS | Nothing to build, starts with the API |
| PostgreSQL + pgvector | SQLite + numpy exact search, behind `store.py` and `vectors.py` | No docker, Postgres or admin on this laptop. Swapping to pgvector means replacing those two files |
| Redis + workers | `jobs` table + one worker thread | Same reason. One worker is also what the machine can take |
| S3 | Local files on `A:\CLAUDE WORK\storyengine\` | Footage is on the drive |
| Multimodal rerank model | CLIP frame sequences + computed framing, motion, colour | No vision API key. Every score is a computed number |
| LLM steps | Request files answered by Claude Code; direct API if a key appears | No Anthropic key in `system/.env`. The direct path is untested until one exists |
| Shot detection on every source | Change detection on keyframe embeddings | Decoding full 4K from a busy drive is too slow. Reference videos do get frame-accurate detection |

## Flow

```
reference -> template.json (editing + story levels)
kit index + drive listing + transcripts + book -> assets, transcripts, claims, experiences
source files -> keyframes -> CLIP -> segments with exact timestamps (on demand, resumable)

RECREATE  template scenes -> Stage A vectors -> Stage B rerank -> Hungarian assignment -> timeline -> render
STORY     template + KB -> gates -> top 3 stories -> voiceover plan -> line match + soundbites
          -> storyboard -> timeline -> render
feedback -> preferences used by ranking. Facts change only through an explicit correction.
```

## Modules (`storyengine/`)

| File | Job |
|---|---|
| `config.py` | paths, weights, thresholds |
| `store.py` | SQLite schema and all queries |
| `vectors.py` | exact cosine search |
| `media.py` | ffprobe, ffmpeg, keyframes, audio |
| `clipmodel.py` | open_clip on GPU, CPU fallback |
| `reference.py` | import, shots, per-shot analysis, audio, template JSON |
| `seed.py` | loads the kit into the database |
| `indexer.py` | keyframes to timestamped segments, incremental |
| `match.py` | Stage A, Stage B, assignment |
| `timeline.py`, `render.py` | editable timeline, ffmpeg render |
| `gates.py` | private rules, read at runtime from the gitignored kit |
| `kb.py`, `stories.py` | experiences, claims with sources and status, story ranking |
| `llm.py` | request-file bridge |
| `voiceover.py`, `tts.py` | script validation, timing, narration audio |
| `linematch.py`, `soundbite.py` | footage per line, exact real-voice ranges |
| `storyboard.py`, `feedback.py` | storyboard, stored preferences |
| `api.py`, `worker.py`, `static/` | backend, job thread, page |

## Data never in the repo

Everything personal lives in `STORYENGINE_DATA` (default `A:\CLAUDE WORK\storyengine\data`).
The code holds no story text and no private rule. The rules are read from the gitignored kit
when the app runs. Tests use made-up rules.

## Limits to keep in mind

- Speed ramps and exact effects are not recreated. Hard cuts and fades are.
- Motion from keyframes alone is rough, so motion is computed with optical flow only for
  finalists, and cached.
- Scene descriptions from CLIP labels are a retrieval hint, not ground truth.
