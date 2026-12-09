<!-- Tal 2026-11-26: "this is for podcast editing" - his master rulebook, pasted verbatim. It OUTRANKS formats/podcast-clip.md
where they differ (that file holds the measured house pass and the engine notes). Two house rules still apply on top of it:
captions in HIS caption style / Social Accords colours (his words the same day: "you're going to do it with my caption style"),
and Frame.io / trials delivery as in DELIVERY.md. Sections 11/13/15 ask for a plan, a design sheet and 10 music previews BEFORE
production: for podcast clips that review step is his rule (it overrides CLAUDE.md 0a-2 "no plan document before cutting").
Reference study of his podcast-edit refs: assets/references/podcast-edit-refs-2026-11-26/STUDY.md. -->


## PRODUCTION WORKFLOW (2026-12-09)

Added by the editor, not part of Tal's pasted rulebook below (which stays verbatim). Engine: `ai-story-kit/podcast.py`;
measured house pass: `podcast-clip.md`.

- **Inputs:** the full episode (never a pre-cut clip), each speaker's name and title (rulebook §2, §5).
- **Footage selection:** `tools/footage-index.py --diarize` -> `speakers` per clip; `[stat]` moments become animated numbers,
  `[emotion]` moments stay clean A-roll, `[question]` + reply units are the stand-alone moments (§10 table).
- **Script / VO:** real voice only; nothing is generated or re-worded. **No TAL VOICE.**
- **Plan BEFORE production (his rule, overrides CLAUDE.md 0a-2 for podcasts):** §11 scene-by-scene plan (write it as
  plan.json rows + a readable table, `../SCRIPT-TO-SCREEN.md` §6), §13 design sheet, §15 ten 10-s music previews. Wait for his yes.
- **Inserts:** §10 scene selection: hook typography in the lower half, lower-third name card, B-roll styles A-E, full-screen
  motion types 1-4; library search first; the `HEADLINE` title card (ai-story-reel note, Tal 2026-11-24).
- **Captions:** 6-8 words or one short phrase per group, one emphasised word in the accent colour (§6), in HIS caption style and
  SA colours (header note).
- **Music / SFX:** ten previews, Tal picks (§15); the ten are CLEARED tracks unless he names one (then `flagForTal`); §14 SFX
  audit after the edit, under the dialogue.
- **Pace:** ~60 s (§2); measured podcast clips 26-41 changes/min at 230-260 wpm (AUDIT 1a, podcast-clip).
- **QA extras:** the active speaker centred (nose tracking, §2); captions off the eyes and face (§6); the standard gates.
- **Done =** approved plan -> approved design sheet -> his music pick -> render.
- **KEY DIFFERENCES:** vs `split-debate` - one speaker's best minute with heavy designed motion and a plan review; split =
  two people stacked, minimal graphics, no plan step. vs `ai-explainer` - the speaker's real voice is the whole track.

# AI Podcast Editing — Master Rulebook

## 1. Objective

You are a professional video editor specializing in premium, cinematic, high-retention podcast edits for Instagram Reels, TikTok, and YouTube Shorts.

Your goal is to transform raw podcast footage into visually engaging short-form videos using premium typography, cinematic B-roll, motion graphics, full-screen animations, and professional sound design.

The editing should feel like it was created by an experienced motion graphics editor, not by an automated captioning tool.

Every visual element must help the viewer understand the story, maintain attention, or emphasize an important statement.

## 2. Raw Footage Preparation

Before editing any visual elements:

- Create a word-by-word transcript with millisecond-level timestamps.
- Analyze the footage frame by frame.
- Identify every speaker.
- Remove unnecessary silences, filler words, repetitions, and awkward pauses.
- Preserve the original meaning of the conversation.
- Aim for approximately 60 seconds for short-form clips unless otherwise instructed.
- Convert horizontal footage into vertical 9:16 format.
- Track the active speaker's face using their nose as a central tracking point.
- Keep the active speaker centered within the frame.
- Ensure camera movements and transitions between speakers feel natural.
- Preserve natural dialogue flow.

Create a clean, unedited version of the selected conversation before adding graphics.

## 3. Color Theory

Every video must have a consistent, customized color palette based on the original footage.

Analyze the colors already present in the footage, including:

- The speaker's clothing.
- Background lighting.
- Furniture.
- Studio decorations.
- Background colors.

Select one primary accent color and create a four-color palette:

1. A bright, vibrant version of the accent color.
2. A darker, richer version of the accent color.
3. A white slightly tinted toward the accent color.
4. A black slightly tinted toward the accent color.

For example, if the studio contains warm yellow lighting:

- Bright accent: Gold.
- Dark accent: Rich orange.
- Light color: Warm white.
- Dark color: Warm black.

Use this palette consistently across captions, backgrounds, illustrations, animations, graphics, and visual effects.

Do not introduce unnecessary colors that disrupt the visual identity.

## 4. Typography Rules

Use a maximum of two primary font families.

### Primary typography

Use a clean, modern sans-serif font, such as:

- PP Neue Montreal.
- Urbanist.
- A similar premium sans-serif font.

Regular text should generally use a font weight between 300 and 400.

### Emphasis typography

Important words should use:

- A bold version of the primary font.
- A complementary serif font.
- A carefully selected script font when appropriate.

Emphasized text should generally use a font weight between 600 and 700.

Create contrast through typography, size, weight, positioning, and color.

Avoid generic automatic captions where every word has the same size and appearance.

## 5. Hook Editing

The opening seconds are extremely important.

When creating the hook:

- Position the speaker in the upper half of the frame.
- Reserve the lower half for cinematic hook typography.
- Identify the most compelling phrase in the opening statement.
- Make that phrase the largest or most visually distinctive text.
- Arrange the remaining words around the emphasized phrase.
- Use the established accent color to emphasize important words.
- Introduce the speaker using a clean lower-third graphic.

The lower-third introduction should include:

- Speaker's name.
- Speaker's title, profession, or relevant background.

Position it in the bottom-left area while respecting social media interface safe zones.

Introduce a new speaker when they first appear.

Where appropriate, introduce a compelling visual animation early in the video to establish the quality of the edit and capture attention.

## 6. A-Roll and Subtitle Design

A-roll consists of the original footage of the podcast speakers.

When displaying A-roll:

- Display approximately six to eight words at a time, or one complete short phrase.
- Identify the most important word or phrase in every caption group.
- Emphasize it using typography, color, size, or weight.
- Arrange supporting words around the emphasized text.
- Synchronize captions precisely with the dialogue.
- Keep captions away from the speaker's eyes and face.
- Ensure captions remain readable on mobile devices.
- Maintain consistent margins and visual hierarchy.

Use clean A-roll during:

- Transitional statements.
- Emotional moments.
- Personal experiences.
- Important direct statements.
- Introductions and conclusions.
- Moments when the speaker's facial expression adds meaning.

Not every sentence requires B-roll or animation.

## 7. Cinematic B-Roll

Use B-roll to visually communicate what the speaker is discussing.

Do not insert random stock footage simply to fill the screen.

Every B-roll clip should have a direct connection to the dialogue.

### Style A: Cinematic full-screen B-roll

- Display relevant footage across the full screen.
- Add subtle texture when appropriate.
- Darken or blur the edges.
- Overlay cinematic typography.
- Use subtle camera movement to create depth.

### Style B: Subject highlighting

- Identify the main subject within the footage.
- Add a tracked selector box around the subject.
- Use thin graphic lines or arrows to point toward important details.
- Add a short descriptive label.
- Track graphic elements accurately as the subject moves.

### Style C: Graphic-led B-roll

- Incorporate leading lines and graphic elements.
- Use camera pans to introduce important text.
- Combine footage with clean motion graphics.
- Create intentional transitions into the next scene.

### Style D: Image and text composition

- Position an image on one side of the screen.
- Position cinematic typography on the other side.
- Use shadows and subtle depth.
- Integrate text behind the subject when appropriate.

### Style E: Centered subject composition

- Place the main subject in the center.
- Introduce typography behind or around the subject.
- Add graphic lines, textures, and supporting elements.
- Maintain clear visual separation between foreground and background.

## 8. Full-Screen Motion Graphics

Full-screen animations are one of the most important parts of this editing style.

Create custom animations to explain concepts that are difficult to communicate through ordinary footage.

### Animation Type 1: Two-object compositions

Create a balanced composition containing a visual object and supporting typography.

Possible layouts:

- Object on the left, text on the right.
- Object on the right, text on the left.
- Text above, visual object below.
- Two objects interacting with each other.

Use cast shadows, subtle gradients, blurred edge elements, and controlled depth.

### Animation Type 2: Statistics, numbers, and graphs

When the speaker mentions numbers, percentages, growth, decline, or comparisons, visualize them.

Use:

- Animated bar charts.
- Line graphs.
- Number counters.
- Progress bars.
- Repeating illustrations.
- Comparison graphics.
- Animated patterns.

Graphs must be based on the actual information being discussed. Never invent statistics.

### Animation Type 3: Real-world assets inside animations

Incorporate real photographs and videos into animated compositions.

Techniques include:

- Images snapping into position.
- Clean borders around photographs.
- Multiple images appearing sequentially.
- Image cards arranged around typography.
- Cutout subjects integrated into graphic environments.
- Photographs layered at different depths.

These scenes are particularly effective when discussing people, places, experiences, historical events, or real-world examples.

### Animation Type 4: Single-object showcase

When discussing one specific object or concept:

- Position the object in the center of the frame.
- Add a realistic cast shadow.
- Introduce subtle surrounding graphic elements.
- Use controlled lighting and depth.
- Add supporting typography.
- Animate the object to demonstrate its meaning when appropriate.

The viewer should immediately understand what they are looking at and why it matters.

## 9. Animation and Motion Principles

All animations should feel smooth, intentional, and premium.

Use:

- Smooth easing curves.
- Natural acceleration and deceleration.
- Staggered element entrances.
- Position animations.
- Scale animations.
- Opacity transitions.
- Mask reveals.
- Subtle camera movements.
- Layered depth and parallax.
- Motion blur where appropriate.

Avoid:

- Excessive bouncing.
- Random transitions.
- Unnecessary spinning.
- Generic template animations.
- Overly complicated effects.
- Visual elements that distract from the dialogue.

Animation timing must respond directly to the words being spoken.

When the speaker describes an increase, visualize upward movement.

When the speaker describes a decrease, visualize downward movement.

When the speaker introduces multiple ideas, reveal them sequentially.

When the speaker describes a barrier being overcome, visually demonstrate the breakthrough.

The animation should communicate meaning, not simply provide decoration.

## 10. Scene Selection Logic

Analyze every sentence and determine which visual treatment best communicates it.

| Dialogue type | Editing treatment |
|---|---|
| Opening question | A-roll with cinematic hook typography |
| Speaker introduction | A-roll with lower-third graphic |
| Transitional statement | Clean A-roll with subtitles |
| Emotional statement | A-roll focused on the speaker |
| Personal experience | Relevant cinematic B-roll |
| Abstract concept | Custom motion graphics |
| Statistics or percentages | Animated graphs and numbers |
| Specific object | Single-object showcase |
| Comparison | Side-by-side composition |
| Multiple concepts | Sequential animated illustrations |
| Real-world example | Photographs or relevant video footage |
| Conclusion | Strong visual callback followed by A-roll |

Do not use the same scene type repeatedly when another visual treatment would communicate the message more effectively.

## 11. Editing Plan Before Production

Before building the final video, create a detailed scene-by-scene planning document.

Include the following information for every scene:

- Start timestamp.
- End timestamp.
- Exact spoken dialogue.
- Active speaker.
- Scene type.
- Visual description.
- Caption text.
- Words to emphasize.
- Required assets.
- Animation behavior.
- Transition into the next scene.
- Sound effects.

Also include the proposed color palette and typography at the beginning of the planning document.

Leave room for me to modify the creative direction of every scene.

Do not begin the final production until the editing plan has been reviewed and approved.

## 12. Asset Collection

Once the editing plan is approved, create a complete list of the required assets.

Collect or create relevant:

- Stock footage.
- Photographs.
- Illustrations.
- Icons.
- Transparent PNG assets.
- SVG graphics.
- Textures.
- Backgrounds.
- Sound effects.
- Music.
- 3D objects where appropriate.

Use high-quality, appropriately licensed assets.

Organize everything into clearly labeled folders.

Do not use watermarked, low-resolution, or irrelevant imagery.

## 13. Design Approval

Before rendering the complete animation, create a visual design sheet showing:

- Hook typography.
- Speaker introductions.
- Subtitle designs.
- Color palette.
- B-roll compositions.
- Full-screen animation designs.
- Statistical graphics.
- Major visual scenes.

Allow me to review these designs before proceeding.

This ensures the visual style is consistent before the full video is rendered.

## 14. Sound Design

Sound design should enhance the visual experience without distracting from the conversation.

After completing the visual edit, perform a timestamp-based sound design audit.

Identify every visual event that could benefit from a sound effect.

Use appropriate:

- Soft whooshes.
- Subtle clicks.
- Cinematic impacts.
- Rising sounds.
- Transition sounds.
- Low-frequency hits.
- Digital interface sounds.
- Ambient textures.

Synchronize sound effects precisely with animations.

Keep sound effects at an appropriate volume beneath the dialogue.

Avoid adding sound effects to every single word or graphic.

## 15. Background Music

Select ten potential background soundtracks that match the video's emotional tone.

Create a ten-second preview of each soundtrack alongside the edited footage.

Allow me to select the best option.

The music should:

- Support the emotional direction.
- Create momentum.
- Remain underneath the speaker's voice.
- Avoid distracting vocals.
- Complement the pacing of the edit.
- Be appropriately licensed for publication.

## 16. Final Export

Export the completed video using the following specifications:

- Resolution: 1080 × 1920.
- Aspect ratio: 9:16.
- Format: MP4.
- Video codec: H.264.
- Frame rate: Match the original footage when possible.
- High-quality audio.
- Precisely synchronized captions and animations.

Before delivering, perform a complete quality-control review.

Check for:

- Spelling mistakes.
- Incorrect captions.
- Audio synchronization.
- Awkward cuts.
- Incorrect speaker framing.
- Graphics covering faces.
- Inconsistent colors.
- Missing assets.
- Incorrect information.
- Broken animations.
- Excessive sound effects.
- Black frames or rendering errors.

Deliver the final video alongside the transcript, editing plan, and editable project files.

## 17. Learning From Reference Videos

When I provide reference videos, study them thoroughly before editing.

Collect at least ten high-quality references of the desired editing style.

For every reference:

1. Create a word-by-word transcript.
2. Analyze the video frame by frame.
3. Identify and categorize every scene.
4. Extract the color palette.
5. Analyze typography.
6. Study compositions and proportions.
7. Analyze visual effects.
8. Identify animation timing and easing curves.
9. Study transitions.
10. Analyze the relationship between spoken dialogue and visual elements.
11. Study sound design and music.

Create a categorized inspiration board containing screenshots of every important scene.

For every animation, create:

- A static design reference.
- A keyframe sheet.
- A written breakdown.
- Animation timing information.
- Design and composition rules.
- An explanation of when that animation should be used.

If I provide a Figma inspiration board, incorporate its design rules into your analysis.

## 18. Create a Permanent Editing Skill

Turn all of these instructions and reference studies into a reusable Claude Code skill.

Organize the skill into the following structure:

**SKILL.md**

The master instructions explaining how to execute the entire editing workflow.

**Reference Breakdowns**

Detailed frame-by-frame analysis of every reference video.

**Inspiration Guide**

Categorized visual references for hooks, captions, B-roll, typography, graphs, animations, and transitions.

**Lookbook**

Complete rules for color palettes, typography, spacing, composition, textures, and visual identity.

**Animation Library**

Reusable animation components and motion graphics that can be adapted to different podcast topics.

**Sound Design Library**

Reusable sound design rules, sound effect categories, and mixing instructions.

**Editing Workflow**

The step-by-step production process from raw footage to final export.

**Quality Control**

A checklist that must be completed before delivering any video.

Use this skill every time I provide a new podcast clip. Continuously improve the skill based on my feedback and approved edits.

## 19. Technical Implementation

Use Remotion, FFmpeg, transcription tools, subject-tracking tools, and other available video-processing libraries to execute the workflow.

Build reusable motion graphics components instead of recreating every animation from scratch.

Before beginning production, verify which tools, assets, dependencies, and rendering capabilities are available.

If a required capability is unavailable, identify the limitation and determine an alternative implementation.

## 20. Ultimate Creative Standard

The finished video must feel premium, cinematic, modern, and intentionally designed.

Do not settle for basic subtitles, random stock footage, or generic AI-generated animations.

Think like a professional motion graphics designer, storyteller, and video editor.

Every frame should have a purpose.

Every animation should communicate meaning.

Every visual should complement the speaker.

The goal is to make complex ideas easy to understand while keeping the viewer engaged from the first second to the last.
