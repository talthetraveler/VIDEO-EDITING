# DELIVERY — finished cut → Frame.io. Built and tested 2026-09-21.

## The gate (2026-12-09) — no video reaches Frame.io unless that exact file passed QA

```bash
node system/scripts/qa-gate.mjs <render.mp4> [--slug s] [--edit EDIT.json] [--expect-logo] [--mode economy|professional|premium]
```

- Writes `<render>.qa.json` (sha256, size, every check with value / threshold /
  `hard|soft`, `pass`, `needs_human_look`) and `<render>.qa.jpg` (12-frame
  sheet). Exit 0 only when every **hard** check passes.
- Hard by default: 1080x1920, 30 fps CFR, h264+aac, yuv420p, `tv` range,
  length 5-125 s, black frames (blackcheck.sh), flash cuts < 1.2 s on cut
  edits (min-shot), **-14 LUFS ±2**, true peak **< -1 dBTP**, clipping,
  silence > 2 s, duplicate adjacent shots, the logo when expected
  (`--expect-logo`, `edit.logo: true`, or the project's `logo-*.log`),
  glitchcheck on AI stories. Soft (reported, never blocking): caption sync
  (caption-sync.py; hard only in `--mode premium` - it failed both real
  captioned cuts it was tried on), freezes, framescan, cutscan, audioscan,
  qa-final's title-card heuristic.
- **deliver()** (`lib/frameio-deliver.mjs`) and the legacy `uploadToFolder()`
  refuse any `.mp4 .mov .m4v` without a passing `.qa.json` whose sha256
  matches the file. Every uploader inherits it: finish.mjs, the CLI, Studio,
  deliver.sh, `_povfinal.sh`, upload-variations, auto-deliver.
- `frameio-deliver.mjs` runs the gate itself when the record is missing or
  stale, so Studio and the shell uploaders need no change. A FAILED record is
  not re-run: fix the video.
- **Override** (Tal looked and accepts the defect):
  `TAL_QA_OVERRIDE="<the reason>" node system/scripts/...` — 10+ characters,
  printed in a `!!!` banner and appended to
  `system/projects/_frameio/qa-overrides.jsonl` (time, file, sha256, state,
  reason, command). `--force-deliver` no longer gets past it.
- Raw-footage uploaders (icloud-ingest, `_upload-*`, frameio-archive) pass
  `{ ingest: true }` and skip it; an ingest upload into FINAL VIDEOS is refused.
- `auto-deliver.mjs` no longer scans projects: explicit file list only, each
  through the gate. `renderq2.sh` names a blackcheck/glitchcheck failure
  `<name> V1 FAILED-QA.mp4` and logs it to `_renderfailed.log`.
- **It does not judge** story, hook, style, facts or caption wording. Those are
  `needs_human_look`: LOOK at the sheet before sending.

## Studio review loop (2026-12-09) — review rounds on Frame.io, notes come back by themselves

Tal, 2026-12-09: *"There should be a button: uploaded to Frame.io for review, or
for Montana to review on Frame.io"* and *"Once I get notes, the system should
automatically apply the notes."*

- Tal Studio has two buttons under the video, next to Approve: **Send to
  Frame.io for review** -> `SHOT IN ISRAEL / FINAL VIDEOS / TO REVIEW`, and
  **Send to Montana to review** -> `SHOT IN ISRAEL / FINAL VIDEOS / FOR MONTANA
  TO REVIEW`. Same path as Approve: full-quality render -> `qa-gate.mjs` ->
  `frameio-deliver.mjs` (verified upload) -> the local final is deleted; the
  edit spec stays.
- Every round is a **new file**, `<Title> - <VERSION> - R<n>.mp4`. An earlier
  round is never deleted from the Studio (removing an old version of our own
  reel after its replacement is up stays Tal's call). The Studio records
  `frameio {url, folder, fileId, at}`, `reviewRound` and the list of rounds in
  its state.json.
- **Notes come back automatically.** Every 10 minutes while the Studio runs (and
  on "Check notes now") it reads the comments on each review round with the
  existing Frame.io client (`lib/frameio-deliver.mjs` makeClient). A new comment
  lands in the project thread (`thread.jsonl`, `from: "frameio"`, author,
  timestamp in the video, text); all new comments on one file become ONE
  revise job: "Frame.io notes from <author>: [0:12] text; ... Apply every note;
  keep everything else." Per project, `autoApplyNotes` (default on) can hold
  them for an "Apply these notes" button instead.
- When the revision's new review passes the editor's QA, the next round goes
  up by itself only if `settings.json` `autoReuploadReview` is true (default
  false); otherwise the Studio shows "Send round N for review". A thread
  message says which.
- **Approved finals go to `APPROVED FOR TRIALS`** (the Approve button), as
  before.
- This **supersedes "uploading a review version is a defect"** (SKILL.md, LESSONS
  2026-10-03) **for these two folders only**, because Tal asked for it on
  2026-12-09. Everywhere else a review render stays in the project folder; the
  QA gate applies to review rounds exactly as to finals.

---

Tal reviews on Frame.io and comments there. A render sitting on this disk is
not delivered.

```
select footage → edit → render MP4 → QA gate → deliver() → verify → mark complete
```

One command does the last four:

```bash
node system/scripts/finish.mjs <slug>                      # QA, then upload
node system/scripts/finish.mjs <slug> --name "JAMAICA HELP.mp4"
node system/scripts/finish.mjs <slug> --force-deliver      # ONLY for a flag I looked at
```

Upload alone (since 2026-12-09 the CLI runs the gate first; deliver() refuses without a pass):

```bash
node system/scripts/frameio-deliver.mjs <file.mp4> [--name "Display.mp4"]
node system/scripts/frameio-deliver.mjs --resolve          # prove the folder resolves
```

---

## WHERE IT GOES

`SOCIAL ACCORDS / SHOT IN ISRAEL / FINAL VIDEOS / EDITED BY CLAUDE`
(`da1be559-d19b-4b41-8fb9-cdff73c1eacd`)

The id is **resolved from the live folder tree every time**, never hardcoded —
a stale id could put a render inside a source folder. `--folder` is refused
unless `--allow-any-folder` is also passed.

## THE V4 UPLOAD FLOW — verified live, not from docs

1. `files.createLocalUpload(account, folder, { data: { name, file_size } })`
   → a File record plus `upload_urls: [{ url, size }, …]`
2. `PUT` each presigned url with **exactly** that part's `size` bytes:
   - `x-amz-acl: private`
   - `Content-Type: video/mp4`
   Both headers are inside the presigned signature. Either one wrong is a 403
   `SignatureDoesNotMatch`, with no useful message.
3. Poll `files.show` until Frame.io reports `transcoded`.

**The SDK (frameio@4.2.6) does steps 1 and 3 but has no helper that moves
bytes.** Step 2 is a plain `fetch` PUT. That is the documented flow, not a
workaround — do not go looking for the missing SDK method again.

### Facts that cost time to find

- **`media_type` in the create body is a 422** — *"Unexpected field"*. The body
  takes `name` and `file_size` only. Frame.io derives the type from the
  filename extension, so the extension must be right.
- **Multipart starts above 10 MB, and the parts are NOT equal.**
  Measured: 20 MB → 2 × 10485760 · 120 MB → 7 parts of 17975589 (last 17975586)
  · 600 MB → 32 × 19660800. **Every real video is multipart.** Splitting the
  file evenly across N urls — what the old hand-written client did — uploads
  the wrong bytes to every part after the first. Always use the `size` the API
  returned, and refuse to upload if the parts do not sum to the file size.
- `media_links.efficient` is **only 640×360** here, same as the 180p proxy.
  It is not a quality tier. Full quality means the original (4K) — see
  `scripts/fetch-hq.mjs`.

## VERIFICATION IS PART OF DELIVERY

Successful PUTs are not proof. `deliver()` does not return until the file
exists, sits in the folder that was targeted, carries the expected name, and
Frame.io reports it accepted the media. Both test uploads came back
`transcoded` with byte counts matching the local file exactly.

## ON FAILURE

Nothing is marked delivered, the local MP4 is kept, and the output names the
stage:

```
RENDER COMPLETE
FRAME.IO UPLOAD FAILED
Local file: projects/…/X.mp4  (kept — nothing was deleted)
Stage: upload part 2/4
Error: HTTP 403 …
```

Transient failures (429, 5xx, network) retry with backoff. A 403 does **not**
retry — the signature is wrong and retrying only burns the upload window.

## SOURCE FOOTAGE STAYS READ-ONLY

`scripts/lib/frameio-deliver.mjs` exposes no delete, rename, move or overwrite.
It can only create a new file in the delivery folder.

## MANY CUTS WAITING — THE APPROVE PAGE (2026-10-03)

Tal: *"show me everything so I can just decide what to move to the frame io."*
One video goes into the chat. When several sessions have left dozens waiting,
open the page instead:

```bash
node system/scripts/approve-server.mjs        # http://localhost:4300 (.claude/launch.json: approve-page)
```

It scans `system/projects/` on every load and shows the NEWEST render of each
project, marks what is already on Frame.io (`delivered.json`, plus the batch
manifests for uploads made under a display name), and has one tick box per
video. His ticks land in `system/projects/_frameio/approve-picks.json`. **A
tick is the approval; the page uploads nothing.** After he says "send my
picks": read that file, render each pick full quality, deliver with
`frameio-deliver.mjs`, verify.

A project with a `blur-rules.json` never shows an unblurred render: `X_BLUR.mp4`
wins where it exists (eden-story), `_PREBLUR` / `_noblur` files are never
listed, and a render older than the rules file is hidden.

## 2026-10-04 — "EDITED BY CLAUDE" NO LONGER EXISTS ON FRAME.IO

`frameio-deliver.mjs` with no `--folder` now fails ("Could not resolve folder
path"). FINAL VIDEOS holds: FOR TAL TO REVIEW, FOR MONTANA TO REVIEW, TO
REVIEW, APPROVED FOR TRIALS, FINAL VIDEOS TO POST, TO POST ON OTHER PLATFORMS,
POSTED (Posted to trials / main / TikTok). Tal names the folder when he
approves; pass it explicitly:

```bash
node system/scripts/frameio-deliver.mjs <file> --name "TITLE.mp4" \
  --folder "SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS" --allow-any-folder
```

"Move it to Frame final videos … trial reels" (EDEN V12) went to APPROVED FOR
TRIALS. "Approved, upload" with no folder named (Myron x rabbi V3, 2026-12-05) went
to APPROVED FOR TRIALS too, following the Hummus and Save a Child's Heart cuts. A project with a face blur uploads its `_BLUR` file by path — never
through `finish.mjs`, which reads `edit.json`'s `out`, the UNBLURRED build.

## Moving a file between Frame.io folders (measured 2026-10-04)

`client.files.move(accountId, fileId, { data: { parent_id: <folderId> } })`.
`{ body: { parent_id } }` is a **422 "Unexpected field: body"** and moves
nothing. Verify with `files.show(...).parent_id` afterwards. Tal asked for the
finished balloon video to be moved from `TAL STUDIOS / FINAL VIDEOS!` into the
shoot's own folder, `TAL STUDIOS / STRANGER HELI BALLOON`: a finished cut may
live next to its footage when he says so. Adding a file there is fine; the
source clips in that folder are still never renamed, moved or deleted.


## Premiere Pro package for an outside editor (2026-12-21)

```bash
node system/scripts/probe-originals.mjs <slug>                    # originals' fps/size/rotation, no download
PYTHONUTF8=1 python system/scripts/export-premiere-xml.py <slug>  # V1 shots + A1/A2 sound + caption PNGs (the preview's own)
python system/scripts/music-bed.py <film-audio.wav> "<song>" x --start S --env "$(cat music-env.txt)" --bed-out premiere/media/<NAME>_MUSIC.wav
PYTHONUTF8=1 python system/scripts/premiere-extras.py <slug>      # premiere.json: outro, logo, music; markers for moves
python system/scripts/premiere-xml-check.py <slug>
LOCS=<locs.json> node system/scripts/_premiere-to-frameio.mjs "SHOT IN ISRAEL/FINAL VIDEOS/TO REVIEW" <slug>
```
Folder on Frame.io: `FINAL VIDEOS / TO REVIEW / <NAME> - PREMIERE` (xml, srt, HOW TO OPEN.txt, `<NAME>_REFERENCE.mp4`, media/).
The originals stay where they are; HOW TO OPEN lists each one with its folder. The reference MP4 needs a passing qa-gate.
