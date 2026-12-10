# NAZARETH - "Did you know?" (v3 script) - V1 build notes, 2026-12-10

**Brief (Tal):** "Use eleven labs for my voice" + Drive folder (Train, AKOO) + his v3 script, "Review nas daily style".
Format: `formats/nas-explainer.md` (CURRENT RECIPE + the Christians v4 box).

## Sources
- Drive folder 1id1COzft1Lj2cAUWqSMfyGs7wBRhqPwB: Train C0474 (hook, 2nd take 8.56-14.30), C0476 ("And now Christmas
  is coming up, so something incredible..." 10.32-14.00, the take matching the script), C0478 (close 11.86-18.30, kept
  through "So follow for more untold stories and see you soon": cutting after "Israel" would clip it, "So" overlaps).
  AKOO C0345 Paul (54.50-58.55 + 61.10-67.35; the garbled "we are always Jewish" between is cut), C0331 church,
  C0338 market sign, C0348 Ramhal synagogue, C0366 Al-Jazzar mosque.
- **Sony = S-Log3 / S-Gamut3.Cine** (XML sidecar). No LUT on disk, so `lut/slog3cine-709.cube` is built from Sony's
  published curve + matrix with a soft filmic shoulder: a CONVERSION to natural colour, not a grade.
- Voiceover: TAL VOICE (ElevenLabs professional clone), preset take-e, 10 lines, consent-voice.json quotes Tal.
  Pause caps applied in the builder; breaths widened before Christians/Muslims/Jews and "Same ..." so each beat >= 1.2 s.
- B-roll: Tal's links (YouTube), 1080p spans only (`naz_build.py fetch`). The two 360 VR videos (grotto nDx7RTUrYJ4,
  basilica tour u1mAq5whexw) are equirectangular and unusable; the grotto shot comes from kDQkeHE7Tqg. TTcIV1PWk8Y
  (Haifa) would not fetch at 1080p: 360p preview used. -XNc12uRD88 never downloaded.
- Music: "Young Folks" instrumental (his viral-songs folder). **Not cleared.**

## Facts (plan.json ledger)
- Fireworks: only a 2012 video exists -> line changed to "and the whole city lights up" (his script's own fallback).
- Jerusalem free trees: an annual municipal practice ~25 years (JPost/JNS); newest coverage Dec 2024 + APT video Dec
  2025; 2026 not confirmed. Line kept as a general statement - **cut it if he wants 2026-only claims**.
- 35 m tree: Jerusalem Post travel piece (2026 season); LSNTV video 2026-12-03 shows the lighting.
- 1xIbUosZXY0 (menorah + tree) is in **Jaffa**, not Nazareth; it plays under "right in the middle of Hanukkah".
- Footage rights: every YouTube clip is third-party (news agencies APT/AP/All Israel News, vloggers). Not cleared.

## Build
`tools/naz_build.py plan|fetch|render` -> NAZARETH_V1_RAW.mp4, then stamp-logo (logo top right + 1 s outro).
