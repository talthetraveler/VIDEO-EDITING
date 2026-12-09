# talk-skardu-landing
Reference: DO00zKpDoOA (Eli Snyder, Maldives, 51.8 s, G4). Builder: build.py (live sound). Preview 540x960 only.
Thesis pill: "landing in Skardu / with no hotel booked" (y~0.15). ~41 s, 7 beats.
Honest pacing note: face share is ~75%, above the reference's 50-60%, because the footage has no separate B-roll of the setup (agencies, hotels). The cutaway-like shots are the clips' own window views.

## Beats (all `A:/COPY 12/a pakistan/gopro 1 vlog/`, 4K selfie, 2025-08-02)
1. DJI_20250802141601_0038_D 0.0-5.5: "This is by far the most beautiful flight I've ever been on. Look at where I'm landing." (hook)
2. DJI_20250802141824_0039_D 6.72-12.95: "And instead of booking a hotel, what I have to do is reach out to businesses to create content for them." (whisper wrote "great content", fixed)
3. same 13.0-18.32 (zoom 1.2 punch-in): "I just reached out to every single tour agency and hotel in Northern Pakistan."
4. same 18.4-22.1: "And one person just responded telling me that they can pick me up from the airport."
5. DJI_20250802142009_0042_D 4.88-12.7: "I'm flying over mountains. Look how close we are. Look at this. We're literally flying in between mountains right now." His camera is on the window there: the wow view.
6. DJI_20250802143838_0044_D 2.28-8.95: "Welcome to Skardu, Pakistan. The most beautiful airport and the most dangerous airport in the world." (payoff on the tarmac)
7. DJI_20250802144122_0046_D 12.48-16.25: "Right now using my skateboard to get around Pakistan, traveling with no plan."

## Facts and sources
All his own on-camera words; lines in `sources/transcripts/Pakistan.md` (clips 0038, 0039, 0042, 0044, 0046).

## Caveats
- "World's most dangerous airport" and "zero dollars" are his claims, kept as his speech; the pill avoids both (the 0039 sentence with "zero dollars" is cut out).
- Plane engine noise is loud: denoise "auto" is chosen by the builder. Speech edges come from whisper times (energy gating fails in noise), so verify cuts and captions on the render.
- Captions were hand-written from the Groq words (autocap truncated phrase ends).
- Alternate not used: 0042 "I've never been in a flight with this type of view. Look at where we are."
- coordinator: captions over 34 chars split into two timed cues (build.py asserted 'We're literally flying in between mountains right now' too wide).
