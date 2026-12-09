# Dr. Phil, PODCAST CLIP C2 "Too rich and too poor" (his own voice only). Tal 2026-11-26: podcast clips, best moments, no AI
# voice, way more fast-paced. Moment from the full transcript (_podcast-moments-2026-11-26/CLIP-SHEET.md, C2). Not used before
# (v2 = the opening + "which side of history"). Honesty gate: his question (11:34) moved to the front - his own cold open uses it.
# The show cuts to its OWN graphics at 619.0-621.7 ("LOOK AT WHAT JEWS HAVE BEEN BLAMED FOR") and 651.5-660.0 (a "...CONTROL THE
# MEDIA" board): both are fully covered by our cards. His side panels (x 120-480 and 1400-1760) fall outside the "w" crop.
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-drphil/raw/-pyL58xD8EM.mp4"
CROPS = {"w": "crop=405:720:742:0",          # face x ~945; ends ABOVE the show's own captions (y 740-900) and clear of its side panels (x<540, x>1395)
         "h": "crop=405:720:920:0"}          # the hook angle (694-698): face x ~1125
LEVEL = True
ZOOM = 0.06          # the crop is already tight (it must stop above the show captions)
PIECES = [
    (694.19, 697.95, "h", 0.15),     # What is it about the Jews that bothers the world so much?
    (619.26, 625.08, "w"),     # Look at what Jews have been blamed for. They've been called too rich and too poor.
    (626.64, 628.28, "w"),     # Communist and capitalist.
    (630.08, 631.84, "w"),     # condemned for having no country
    (633.00, 635.80, "w"),     # and now condemned for having a country
    (637.68, 640.20, "w"),     # attacked by the far left and the far right
    (641.72, 647.80, "w"),     # when the accusations contradict each other, that tells you the hatred came first
    (649.00, 654.24, "w"),     # the excuse just gets filled in later. And today the word Jew
    (655.34, 659.48, "w"),     # has simply been swapped out for Zionist.
    (660.02, 661.52, "w", 0.3),     # Same hatred, new vocabulary.
]
FIX = [(25.0, "this", "just")]          # whisper: "the excuse this gets" = "the excuse just gets"
NAME = (0.4, "DR. PHIL McGRAW", "THE DR. PHIL PODCAST")
HEADLINE = "TOO RICH AND TOO POOR|THE HATRED CAME FIRST"
KEYS = {"rich", "poor", "communist", "capitalist", "country", "right", "first", "zionist", "vocabulary"}
FACE = "50% 30%"
OVER = [
    (619.26, 622.70, "card", {"key": "BLAMED"}),          # covers the show's own text card (619.0-621.7)
    (622.70, 625.08, "card", {"key": "POOR"}),            # "too rich and too poor"
    (626.64, 628.28, "card", {"key": "CAPITALIST"}),      # "communist and capitalist"
    (649.00, 654.24, "card", {"key": "JEW"}),             # covers the show's board (651.5-660.0): "...today the word Jew"
    (655.34, 659.48, "card", {"key": "ZIONIST", "bg": "#1b1b1f", "fg": "#f2f2f2"}),
]
MUSIC = "house"
