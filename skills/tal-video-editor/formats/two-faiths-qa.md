# Two faiths, one bench - Q&A with a question card (Muslim + Jew side by side)

Tal, 2026-12-19: *"I liked how [the Chef Tova video] started with one person, zoomed in on her, and then the camera moved
to the other person ... I have something similar ... a religious Muslim and a religious Jew sitting next to each other ...
then I ask them questions. So maybe you'll put like on the top, like in a card or something, like the question."*
Footage arrived 2026-12-26: `Religious_Jew_and_Muslim_V1` (IMG_3070) and `Muslim_From_Jaffa_V1` (IMG_9268-9276), both in A:/CLAUDE WORK/The_Social_Accords.

## What he liked (measured on `system/projects/ai-story-zar-tova/v4/zar-tova V4.mp4`, 6 fps sheet)
- 0.0-0.8 s: TIGHT SINGLE on person A, a 2x crop of the wide two-shot (`crop=540:960:67:300` on 1080x1920), saying
  their identity line ("I'm a Muslim"), big Anton caption.
- 0.8-0.85 s: WHIP PAN sideways (horizontal motion blur ~0.25 s, a whoosh) to a tight single on person B ("I'm a Jew").
- 1.6 s: cut to the WIDE two-shot for the shared line ("We make content together").
- Same move closes the film ("A Muslim. A Jew." on each single, then the wide).
- It came from his Sheikh Musa reel: `assets/references/sheikh-musa-2026-11-24/ANALYSIS.md` (whip between singles,
  question on the asker's single, answer on the answerer, reaction punches, light-leak flashes, a soft bed, whooshes).

## The cut
1. **Hook (0-2 s):** tight on A + identity line -> whip -> tight on B + identity line -> wide. If they never say it on
   camera, their first answer that names their faith does the job; never a narrator.
2. **Question card ON TOP** for every question Tal asks: a white rounded card, dark bold sentence-case text, top of frame
   ABOVE their heads (measure the face boxes per shot; the card never touches a face - captions-never-cover-face). It
   lands with the question and stays while BOTH answer, then the next card replaces it. Tal's own voice asking can be cut
   to the card alone when it is long or coached (street-qa-dose: only the clean final ask is heard).
3. **Answers:** the speaker on a tight single (crop of the wide), the listener's reaction on their single, back to the
   wide for laughs, agreement and touch (a hand on a shoulder, a hug). Hard cuts; whip only between the two singles.
4. **Captions:** their words lower-middle (classic or dose look), never over a face; Hebrew/Arabic gets the small
   original-language line under the English when it adds context.
5. **Sound:** clean voices (`denoise: auto`), no music needed; whooshes on whips only.
6. **Ending:** the warmest moment between THEM (a laugh, a hug, a shared word: salaam / shalom), then logo + 1 s outro.

## Built (2026-12-26)
`system/scripts/whip-cards.py` adds three things to a project's `shots.py`: `WHIP = {shot: +1 or -1}` (4 frames out, 4 in, sideways blur,
swish 0.14 s early), `CARDS = [(first shot, last shot, "TEXT\nTEXT")]` (white card, size 56, y 290) and, with `bed=True`, the Chef Tova
bed at gain .045. Crop each face alone (`ZOOM`), check the crops on stills, keep the card off their heads. iPhone clips: LESSONS 303 colours.
