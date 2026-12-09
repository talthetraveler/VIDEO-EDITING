# Dr. Rick Hodes, PODCAST CLIP "Don't say no" (his own voice only). Tal 2026-11-26: "Yes, build them" (the slate clips).
# Source: The White Coat Investor, Podcast #188 "Dr. Rick Hodes, a Life Dedicated to Service" (YouTube n6D1CgK04Is, 55:02), a Zoom
# split screen. Moment from the full transcript (_podcast-moments-2026-11-26/slate/CLIP-SHEET.md, #4) + his outcome (1369-1395).
# Honesty gate: the medical detail (1239-1292) and "did I want that much permanence" are cut; meaning kept.
SRC = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-slate/raw/n6D1CgK04Is.mp4"
CROPS = {"z": "crop=364:648:252:312"}          # his Zoom tile (x 0-936, y 312-960): face x ~432, y ~620
LEVEL = True
ZOOM = 0.03          # the Zoom tile is small: barely any punch
PIECES = [
    (1217.02, 1227.10, "z", 0.15),     # So I'm a Jewish doctor from Long Island ... Catholic nuns, taking care of Ethiopian Orthodox Christians and Muslims. It was the whole world working together.
    (1231.66, 1239.30, "z", 0.15),     # In 1999, I got an admission one day of two abandoned orphans and they had TB of the spine.
    (1304.26, 1309.26, "z"),     # So I was walking around, and I got this brilliant idea one day that I could adopt them,
    (1310.12, 1315.28, "z"),     # add them to my American health insurance, and get them surgery in the United States.
    (1316.08, 1323.72, "z", 0.2),     # Now, the problem is when you adopt an abandoned orphan who has no known relatives, they become yours for life.
    (1341.66, 1348.16, "z"),     # So I'm walking along one day, and I looked up at the sky, and I said to the Almighty, what do you want me to do?
    (1352.40, 1367.10, "z", 0.3),     # But three days later ... it's like I got a fax sent to my brain ... I'm offering you a chance to help these boys. Don't say no.
    (1374.70, 1375.80, "z"),     # I adopted them,
    (1378.10, 1383.90, "z", 0.15),     # I brought them down to Texas Scottish Rite Hospital in Dallas and they had successful surgery.
    (1389.50, 1396.30, "z", 0.4),     # One of them is now in pharmacy school in Atlanta and the other one is a businessman in Ethiopia.
]
NAME = (0.4, "DR. RICK HODES", "A JEWISH DOCTOR IN ETHIOPIA")
HEADLINE = "A JEWISH DOCTOR IN ETHIOPIA|ADOPTED ORPHANS TO SAVE THEM"
KEYS = {"jewish", "nuns", "muslims", "together", "orphans", "spine", "adopt", "insurance", "life", "almighty", "fax", "boys", "surgery", "pharmacy", "businessman"}
FACE = "50% 45%"
B = "C:/Users/taldo/Downloads/videos to edit/system/projects/podcast-rick/broll/"
AI = "ILLUSTRATION &middot; AI IMAGE"
OVER = [
    (1219.90, 1227.10, "photo", {"img": B + "g_clinic.jpg", "tag": AI}),        # "the Catholic nuns, taking care of Ethiopian Orthodox Christians and Muslims"
    (1235.00, 1239.30, "photo", {"img": B + "g_xray.jpg", "tag": AI}),          # "two abandoned orphans ... TB of the spine"
    (1316.08, 1323.72, "card", {"key": "LIFE"}),                                 # "they become yours for life"
    (1341.66, 1348.16, "photo", {"img": B + "g_sky.jpg", "tag": AI}),           # "I looked up at the sky ... the Almighty"
    (1357.00, 1361.60, "photo", {"img": B + "g_fax.jpg", "tag": AI}),           # "a fax sent to my brain"
    (1366.30, 1367.40, "card", {"key": "NO"}),          # holds into the pause after "no." (it ended 1 frame after NO appeared)                                   # "Don't say no."
    (1378.10, 1383.90, "photo", {"img": B + "g_boys.jpg", "tag": AI}),          # "Texas Scottish Rite Hospital in Dallas ... successful surgery"
]
MUSIC = "house"
