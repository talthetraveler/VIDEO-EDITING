# system/cloud (DRAFT, 2026-12-09)

Status: **planning drafts only.** Nothing here is built, deployed or wired in. No account exists for any of it.
The reasoning, costs and phases are in `system/AUDIT-2026-12-09/cloud-plan.md`; read that first.

## What is here

| File | What it is |
|---|---|
| `Dockerfile.render.draft` | The one job container: Node 24, static ffmpeg, Chrome libraries for Remotion and HyperFrames, Python 3.12 (CPU torch, WhisperX, DPDFNet, Pillow), Claude Code CLI. No fonts, no secrets, no footage. Not built. |
| `README.md` | this file |

## What does not exist yet (and which phase writes it)

- `job-runner.mjs`: claim a job from Postgres, heartbeat, run, upload, exit, enforce `JOB_MAX_RUNTIME_MIN` (Phase 2).
- `schema.sql`, `edge/sign-url.ts`, `dispatch/`, `web/` (Phase 1 and 2).
- `paths.mjs` / `paths.py` and the `VIDEO_ROOT` replacement in 95 scripts (Phase 2).
- A frozen `requirements.txt` taken from the PC's interpreters (Phase 2).
- `fonts/` (gitignored, licence question open: cloud-plan.md section 7).

## Rules for anything added here

1. No secrets, tokens, footage, transcripts or font files in git (the repo is PUBLIC). Run the CLAUDE.md pre-push grep.
2. The container never holds the Frame.io refresh token; it asks the token function.
3. Every job has a money cap (`budget_usd`, `--max-budget-usd`) and a time cap (`JOB_MAX_RUNTIME_MIN`).
4. Footage is never kept: R2 prefix deleted after delivery, volume destroyed at exit, 7-day lifecycle as backstop.
5. Claude in the cloud uses `ANTHROPIC_API_KEY` (Console spend limit set), not a subscription token (cloud-plan.md section 2 and 7).

## When a build is eventually approved (do not run now)

1. `fly launch --no-deploy` in this folder with a `fly.toml` that has no public service and `auto_destroy`.
2. Set secrets with `fly secrets set` (values typed by Tal, never pasted into chat or files).
3. `fly deploy --remote-only` builds the image on Fly, so Docker on the laptop is not needed.
4. Run the Phase 2 golden-file test before any real job.
