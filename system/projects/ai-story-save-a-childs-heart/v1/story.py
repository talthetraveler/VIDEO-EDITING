# Save a Child's Heart: "Born in Gaza. A Jewish doctor saved his life." V1, 2026-11-24. REAL-IMAGE STORY (format B), LOOK = "deploy".
# Series: HUMANITY WITHOUT BORDERS. George narrator + the real people's own voices: Adam's mother (English), Dr. Lior Sasson (English),
# Dr. Basshir Abu Jarad (Arabic, captioned in English). Script + fact ledger + sources: script.md. No AI shots.
# S = ISRAEL21c, "Save a Child's Heart", 24 Dec 2020 (YouTube zx-jUUYFkf4, 1920x1080, A:/CLAUDE WORK/sach/). Third-party footage, NOT cleared.
#     It has BURNED-IN English subtitles at y 905-1075 and name boxes at y 810-900 (x 45-620): every crop is 506x900 from y 0 (9:16),
#     with x chosen so the name boxes stay out. The ISRAEL21c "21" bug sits top-right and is outside most crops.
LOOK = "deploy"
S = "A:/CLAUDE WORK/sach/zx-jUUYFkf4.mp4"


def C(x):
    return f"crop=506:900:{x}:0"


VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("h1", "Born in Gaza."),
     ("h2", "A Jewish doctor saved his life. This is Adam's story."),
     ("n1", "Adam was five months old. He has Down syndrome, and two holes in his heart."),
     ("n2", "Every week, kids like him cross into Israel, to a free heart clinic run by Save a Child's Heart."),
     ("n3", "The charity pays for everything. Dr. Lior Sasson's team had to stop Adam's heart, and let a machine pump his blood."),
     ("n4", "Then Covid closed the borders. Months later, Adam came back for a second surgery."),
     ("n5", "Founded by Dr. Ami Cohen in 1995, the charity has treated more than eight thousand five hundred children from seventy-five countries. About half are Palestinian.")]
# Bites: sound range(s) joined in order, then the picture range (same length = lip sync). Boundaries from 50 ms RMS (speech > 70 dB, music bed 57-62).
ON = {"b1": (S, [(140.75, 146.95)], (140.75, 147.06), C(517)),          # mother: "I was shocked. It was hard, very hard for me to have a baby with this disease."
      "b3": (S, [(406.08, 412.85)], (406.08, 413.30), C(707)),          # Dr. Abu Jarad, ARABIC: "Me and my colleague doctors here are brothers, working as a team." (ISRAEL21c's own translation)
      "b4": (S, [(434.72, 442.14)], (434.72, 442.60), C(803)),          # mother's selfie video: "Adam is okay. His heart is beating better. I'd like to thank every single person."
      "b2": (S, [(310.10, 320.98)], (310.10, 321.60), C(611))}          # Dr. Sasson: "We are treating patients from Gaza since Save a Child's Heart was incepted. For us it's very normal to treat a child, because we consider a child is a child is a child."
BITELANG = {"b3": "ar"}
CLIPS = {"v_baby": (S, 151.6, 155.6, 1.0, C(553)),          # Adam asleep, close (the "Adam Abu Galion" name box is outside the crop)
         "v_bottle": (S, 109.1, 112.9, 1.0, C(1180)),       # Adam awake, close, bottle, his mother's orange sleeve (shot 108.92-113.56; crop ends at x 1686, left of the "21" bug). Replaces v_baby@1.2 in n1 (no repeats, LESSONS 261)
         "v_sasF": (S, 322.4, 325.6, 1.0, C(611)),          # Dr. Sasson, face, no name box
         "v_probe": (S, 132.0, 136.0, 1.0, C(707)),         # Adam on the ward bed, echo probe on his chest
         "v_erez": (S, 23.0, 27.0, 1.0, C(438)),            # Erez crossing: a mother carries a baby through
         "v_wolf": (S, 44.5, 48.0, 1.0, C(611)),            # families walking into Wolfson Medical Center
         "v_papers": (S, 147.2, 150.4, 1.0, C(517)),        # Adam's grandfather with the papers, Adam on the mother's lap
         "v_or": (S, 299.8, 303.2, 1.0, C(707)),            # the operating room, Adam's surgery day
         "v_pump": (S, 342.2, 345.6, 1.0, C(707)),          # heart-lung machine tubing, red with blood
         "v_gate": (S, 10.5, 14.5, 1.0, C(900)),            # Erez crossing turnstiles
         "v_crib": (S, 282.0, 284.2, 1.0, C(937)),          # Adam in the crib, his mother in a mask behind
         "v_hands": (S, 284.2, 287.0, 1.0, C(707)),         # Adam's hand holding a finger
         "v_kids": (S, 98.5, 102.0, 1.0, C(707))}           # children playing in the Tuesday clinic
SEQ = [("h1", .12), ("h2", .30), ("n1", .25), ("b1", .10), ("n2", .25), ("n3", .25), ("b3", .30), ("n4", .25), ("b4", .35), ("n5", .30), ("b2", .45)]
WHO = {}
TEXT = {
    "h1": "!Born in Gaza.",
    "h2": "!A Jewish doctor | !saved his life. | This is | *Adam&rsquo;s story.",
    "n1": "Adam was | five months old. | He has | Down syndrome, | and two *holes | in his heart.",
    "b1": "I was *shocked. | It was hard, | very hard | for me | to have a baby | with this *disease.",
    "n2": "Every week, | kids like him | cross into *Israel, | to a free | heart clinic | run by | Save a *Child's Heart.",
    "n3": "The charity | pays for *everything. | Dr. Lior Sasson&rsquo;s | team had to | *stop | Adam&rsquo;s heart, | and let a machine | pump his *blood.",
    "b3": "Me and my | colleague doctors | here are | *brothers, | working | as a team.",
    "n4": "Then *Covid | closed the borders. | Months later, | Adam came back | for a *second | surgery.",
    "b4": "Adam is *okay. | His heart | is beating | better. | I&rsquo;d like | to *thank | every single | person.",
    "n5": "Founded by | Dr. *Ami Cohen | in 1995, | the charity | has treated | more than | 8,500 children | from 75 | countries. | About *half | are Palestinian.",
    "b2": "We are treating | patients | from *Gaza | since Save | a Child&rsquo;s Heart | was incepted. | For us, | it&rsquo;s very normal | to treat | a child, | because | we consider | a child | is a child | is a *child.",
}
I21 = "ISRAEL21C, 2020"
CREDIT = {"X": I21}
BITECREDIT = {"b1": "FATMA ABU GALION, ADAM'S MOTHER &middot; " + I21, "b3": "TRANSLATION: ISRAEL21C &middot; " + I21,
              "b4": "HER OWN VIDEO &middot; " + I21, "b2": I21}
SACH = "SAVE A CHILD'S HEART"
PC = {"v_baby.mp4@0": "ADAM, 5 MONTHS, FROM GAZA &middot; " + I21,
      "v_bottle.mp4@0": "ADAM, GAZA &middot; " + I21,
      "b_b1_0.mp4@0": "FATMA ABU GALION, ADAM'S MOTHER &middot; " + I21,
      "v_erez.mp4@0": "EREZ CROSSING, GAZA-ISRAEL &middot; " + I21,
      "v_gate.mp4@0": "EREZ CROSSING &middot; " + I21,
      "v_wolf.mp4@0": "WOLFSON MEDICAL CENTER, HOLON &middot; " + I21,
      "v_or.mp4@0": "ADAM'S SURGERY DAY &middot; " + I21,
      "aj_face.jpg": "DR. BASSHIR ABU JARAD, PEDIATRIC CARDIOLOGIST, GAZA &middot; " + I21,
      "sas_face.jpg": "DR. LIOR SASSON, HEAD OF PEDIATRIC CARDIAC SURGERY &middot; " + I21,
      "ami2.jpg": "DR. AMI COHEN, FOUNDER (DIED 2001) &middot; " + SACH,
      "ami1.jpg": "DR. AMI COHEN &middot; " + SACH,
      "amir_main.jpg": "AMIR, 5, FROM GAZA: THE 3,000TH PALESTINIAN CHILD, NOV 2022 &middot; PHOTO COURTESY OF SACH, VIA ISRAEL21C",
      "sasson_with_child.jpg": "DR. LIOR SASSON WITH A YOUNG PATIENT &middot; " + SACH,
      "hospital_ext.jpg": "MAP: NATURAL EARTH"}
# Shares: a negative number is a fixed length in seconds, a positive one shares what is left. x = object-position % (numeric = full-bleed).
PLAN = [
    ("h1", [(1, "V", "v_baby.mp4@0", 50, "")]),
    ("h2", [(-2.2, "V", "v_sasF.mp4@0", 50, ""), (1, "V", "v_bottle.mp4@0", 50, "")]),
    ("n1", [(-1.7, "V", "v_bottle.mp4@1.9", 50, ""), (1, "V", "v_probe.mp4@0", 50, "flash")]),
    ("b1", [(1, "V", "b_b1_0.mp4@0", 50, "tag:FATMA, ADAM'S MOTHER")]),
    ("n2", [(-1.60, "V", "v_erez.mp4@0", 50, ""), (-1.35, "P", "hospital_ext.jpg", 50, "geo:GAZA"), (1, "V", "v_wolf.mp4@0", 50, "")]),
    ("n3", [(-2.00, "V", "v_papers.mp4@0", 50, ""), (-2.78, "V", "v_or.mp4@0", 50, ""), (1, "V", "v_pump.mp4@0.40", 50, "")]),          # v1c: his face was on screen three times (hook, here, his bite); "his team" now plays on the operating room
    ("b3", [(-2.0, "P", "aj_face.jpg", 50, "tag:DR. BASSHIR ABU JARAD, GAZA"), (1, "V", "b_b3_0.mp4@2.0", 50, "")]),
    ("n4", [(-1.62, "V", "v_gate.mp4@0", 50, "flash"), (-2.10, "V", "v_crib.mp4@0", 50, ""), (1, "V", "v_hands.mp4@0", 50, "")]),
    ("b4", [(1, "V", "b_b4_0.mp4@0", 50, "tag:FATMA, ADAM'S MOTHER")]),
    ("n5", [(-2.85, "P", "ami2.jpg", 50, "flash"), (-1.20, "P", "ami1.jpg", 80, ""), (-2.60, "V", "v_kids.mp4@0.88", 50, "num:8,500+"), (1, "P", "amir_main.jpg", 45, "")]),
    ("b2", [(-1.9, "P", "sasson_with_child.jpg", 50, ""), (-2.9, "V", "b_b2_0.mp4@1.9", 50, "tag:DR. LIOR SASSON"), (1, "V", "b_b2_0.mp4@4.8", 50, "")]),
    ("end", [(1, "V", "v_baby.mp4@0", 25, "z1.6")]),          # callback over the FIRST picture: tight (z1.6) on his face, x 25 not 50, so it reads as a new shot (LESSONS 261)
]
GEO = {"GAZA": {"box": (30, 40, 28, 36), "view0": (35.0, 31.8, 9.0), "view1": (34.6, 31.72, 1.5), "lines": [],
                "labels": [("GAZA", 34.40, 31.45, 70), ("HOLON", 34.78, 32.01, 56)]}}
