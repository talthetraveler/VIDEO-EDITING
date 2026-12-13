# DAVID ALSTON - "This is what a true hero looks like" - AI story V1, 2026-12-12. Tal: "David Alston ... talking about how this is what
# true like a hero is. We need to fight against extremism on all forms."
# HARD LIMITS (../script.md): never say he stopped or shot the attacker or "saved everyone" (police credit an unnamed armed bystander; no
# official has named Alston); never name or show the attacker; nothing from the livestream. No AI face: his ONE real photo is the family
# photo ABC7 aired, credited by ABC7 to LEROY SCARBOROUGH (his uncle) and narrated "21-year-old security guard David Alston".
# Built like ../../ai-story-milwaukee-mosque/v1 (same sources, same crops - clips copied from its src/), format ai-story-reel.md ->
# sa-story-style.md where the engine can already do it (rolefont stands in for the two-font caption; yellow SA-gold cards; pace 30-45).
# Research: C:/Users/taldo/claude-work/milwaukee-mosque/ (news downloads, tools) and C:/Users/taldo/claude-work/david-alston/raw/ (Commons).
import json as _json, os as _os
MD = "C:/Users/taldo/claude-work/milwaukee-mosque/dl/"
EL = "C:/Users/taldo/Downloads/videos to edit/assets/references/ig-Dg1BZDEB6FF/Dg1BZDEB6FF.mp4"      # TMJ4 / Ben Jordan IG reel (Elliot)
TMJ = MD + "yt_pqst6UWjfEs.mp4"
F30 = ",fps=30"


def ST(x=0, y=0, w=1066):
    return f"crop={w}:{int(w * 9 / 16) // 2 * 2}:{x}:{y}"


PREP_VF = "scale=-2:720:flags=lanczos,setsar=1"
LOOK = "deploy"
NO_GLOW = True
GOLD = "#FACC27"
CAPLOOK = "rolefont"
CAPBLUR = False
GRADE = True
IMPACTS = False          # no booms on the shooting line
SNAPCUTS = True
PACE = (30, 45)          # sa-story-style.md: 30-40 cuts a minute for a story
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
END_HOLD = 0.8
L = [("h1", "He was twenty-one. On Friday, he stood guard outside a mosque in Milwaukee, so others could pray."),
     ("h2", "His name was David Alston. At the mosque, they called him Dawud."),
     ("n1", "He studied Islam in Egypt for two years. He wanted to be a vet. He loved fishing and basketball."),
     ("n2", "He drove up on weekends to volunteer: feeding the needy, keeping people safe."),
     ("n3", "When a gunman wearing a swastika opened fire during prayers, David was killed."),
     ("n4", "The imam says he courageously defended his community. His friend puts it simply: He was a hero, my hero."),
     ("n5", "In one day, people raised more than one hundred and eighty thousand dollars for his family."),
     ("n6", "This is what a true hero looks like. We must fight extremism in all its forms.")]
# BITES (on camera, in sync; edges measured in the source RMS, 20 ms windows; each inside one source shot):
#  bE1 Elliot (TMJ4 / Ben Jordan): "You know, I knew Dawood personally." TMJ4 cut at 4.13; silence -42 dB 3.90-4.14, onset rising from
#      4.16 -> sound + picture from 4.19 (2 frames after the cut; the first 30 ms of "you" are soft); "personally" ends 5.74, silence to 6.20
#      -> sound 4.19-5.95. Split-layout frame: strip of rows 330-734 (his face, above TMJ4's burned caption).
#  bE2 Elliot: "He meant a lot to this community." TMJ4 cut at 13.30; silence -38..-42 dB 13.12-13.38, onset 13.40 -> from 13.37;
#      "community" ends 14.50, 40 ms dip (-27.8 dB) 14.52-14.54, "Everybody" 14.56 -> sound 13.37-14.53 (tight; the only dip).
#  bA  his aunt (TMJ4 News, 11 Dec 2026): "He's a person that likes to help people and be there for people." (cut and measured for the
#      Milwaukee explainer: sound 32.49-35.60, src/b_bA_0.mp4 + vo/bA.wav copied from there).
ON = {"bE1": (EL, [(4.19, 5.95)], (4.19, 6.15), "crop=496:880:112:0"),          # 2026-12-13 full-frame: his whole face above the TMJ4 caption band (y>=890)
      "bE2": (EL, [(13.37, 14.53)], (13.37, 14.80), "crop=496:880:112:0"),
      "bA": (TMJ, [(32.49, 35.60)], (32.49, 35.95), "crop=800:450:420:0" + F30)}
BITELANG = {"bE1": "en", "bE2": "en", "bA": "en"}
WHO = {"bE1": "ELLIOT, WORSHIPPER", "bA": "DAVID ALSTON&rsquo;S AUNT"}
SEQ = [("h1", .05), ("h2", .10), ("bE1", .12), ("n1", .10), ("n2", .10), ("bA", .12), ("n3", .12), ("n4", .10), ("bE2", .15),
       ("n5", .12), ("n6", .08)]
TEXT = {
    "h1": "He was 21. | On Friday, | he stood guard | outside a mosque | in Milwaukee, | so others | could pray.",
    "h2": "His name was | David Alston. | At the mosque, | they called him | Dawud.",
    "bE1": "&ldquo;You know, | I knew Dawood | personally.&rdquo;",
    "n1": "He studied Islam | in Egypt | for two years. | He wanted | to be a vet. | He loved fishing | and basketball.",
    "n2": "He drove up | on weekends | to volunteer: | feeding the needy, | keeping people safe.",
    "bA": "&ldquo;He&rsquo;s a person | that likes to | help people | and be there | for people.&rdquo;",
    "n3": "When a gunman | wearing a swastika | opened fire | during prayers, | David was killed.",
    "n4": "The imam says | he courageously | defended | his community. | His friend | puts it simply: | &ldquo;He was a hero, | my hero.&rdquo;",
    "bE2": "&ldquo;He meant a lot | to this community.&rdquo;",
    "n5": "In one day, | people raised | more than $180,000 | for his family.",
    "n6": "This is what | a true hero | looks like. | We must fight | extremism | in all its forms.",
}
D_ = MD
CLIPS = {          # the first eleven were cut for the Milwaukee explainer with exactly these settings and copied into src/ (prep skips them)
    "abc_david": (D_ + "yt_6qDKs9O5adY.mp4", 62.70, 66.10, 1.0, "crop=880:494:170:40" + F30),   # DAVID ALSTON, family photo (ABC7 credits LEROY SCARBOROUGH)
    "fx_drone": (D_ + "yt_ipu2hywXIt8.mp4", 52.0, 61.05, 1.0, ST(107, 0) + F30),   # FOX6: drone onto the MILWAUKEE ISLAMIC DAWAH CENTER sign
    "ws_sign": (D_ + "yt_oyiTP843e_I.mp4", 92.85, 106.50, 1.0, ST(0, 0)),         # WISN: the sign at night, police lights
    "fx_people": (D_ + "yt_ipu2hywXIt8.mp4", 61.30, 65.03, 1.0, ST(107, 0) + F30), # FOX6: people gathered near the center
    "fx_hug": (D_ + "yt_ipu2hywXIt8.mp4", 124.50, 134.05, 1.0, ST(0, 0) + F30),    # FOX6: women embracing at the tape
    "nb_pray": (D_ + "yt_CWYlsxrIhQE.mp4", 48.60, 53.78, 1.0, ST(107, 0) + F30),   # NBC 26: men at prayer (Oshkosh mosque)
    "nb_quran": (D_ + "yt_CWYlsxrIhQE.mp4", 27.95, 30.98, 1.0, ST(107, 0) + F30),  # NBC 26: a Quran on its stand (Oshkosh mosque)
    "nb_donate": (D_ + "yt_CWYlsxrIhQE.mp4", 62.70, 66.10, 1.0, ST(107, 0) + F30),  # NBC 26: the mosque's donation box (Oshkosh) - "people raised"
    "f7_line": (D_ + "yt_7sEUnyYCfDk.mp4", 62.0, 72.5, 1.0, ST(107, 0) + F30),     # FOX6: officers at the police line
    "fx_street": (D_ + "yt_ipu2hywXIt8.mp4", 134.30, 143.80, 1.0, ST(107, 0) + F30),   # FOX6: the street, police lights
    "fx_tape": (D_ + "yt_ipu2hywXIt8.mp4", 65.25, 72.10, 1.0, ST(107, 0) + F30),   # FOX6: police tape
    "fx_tape2": (D_ + "yt_ipu2hywXIt8.mp4", 72.35, 84.25, 1.0, ST(107, 0) + F30),  # FOX6: tape, police cars
}
Y = "wcard:#FACC27"
_W = {}
if _os.path.exists("words.json"):
    _W = {s_["seg"]: s_["words"] for s_ in _json.load(open("words.json", encoding="utf-8"))}


def _nw(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def _seg(seg, shots):
    """shots: (until, kind, ref, x, flags); until = seg-relative seconds, a word (its next onset after the last cut, -0.04),
    "word+0.22", "@+0.22" or None (= the rest). No words.json yet -> equal shares."""
    ws, t, out = _W.get(seg, []), 0.0, []
    for until, k, ref, x, fl in shots:
        if not ws:
            out.append((1, k, ref, x, fl))
            continue
        if until is None:
            e = None
        elif isinstance(until, (int, float)):
            e = float(until)
        else:
            wd, _, add = until.partition("+")
            if wd.startswith("@"):
                e = t + float(add)
            else:
                e = next((w["start"] - 0.04 for w in ws if _nw(w["word"]) == _nw(wd) and w["start"] - 0.04 > t + 0.2), None)
                if e is None:
                    print(f"story: no word {wd!r} after {t:.2f} in {seg} - equal shares for {seg}")
                    return (seg, [(1, k_, r_, x_, f_) for _, k_, r_, x_, f_ in shots])
                e += float(add or 0)
        if ref.endswith("@="):
            ref = ref[:-1] + f"{max(0.0, t):.2f}"
        out.append((1 if e is None else -round(e - t, 2), k, ref, x, fl))
        if e is not None:
            t = e
    return (seg, out)


S_ = 50          # 2026-12-13 Tal: "they weren't vertical" - full-frame 9:16, no letterbox strips
PLAN = [
    _seg("h1", [("on", "V", "abc_david.mp4@0", S_, ""), ("outside", "V", "fx_drone.mp4@0", S_, ""), ("in", "V", "ws_sign.mp4@2.0", S_, ""),
                ("could", "P", "paper.jpg", 50, "geo:MILWAUKEE flag:us@Milwaukee"), (None, "V", "nb_pray.mp4@0.5", S_, "")]),
    _seg("h2", [("at", "V", "abc_david.mp4@1.2", S_, "z1.6"), (None, "V", "fx_drone.mp4@5.0", S_, "")]),          # the same photo, closer, on the name
    _seg("bE1", [(None, "V", "b_bE1_0.mp4@=", S_, "")]),
    _seg("n1", [("in", "V", "nb_quran.mp4@0", S_, ""), ("he", "P", "paper.jpg", 50, "geo:EGYPT flag:eg@Egypt"),
                ("he", "P", "c_vet.jpg", 50, "z1.1"), ("and", "P", "c_fish.jpg", S_, "z1.1"), (None, "P", "c_hoop.jpg", 50, "z1.1")]),
    _seg("n2", [("to", "V", "fx_street.mp4@0.5", S_, ""), ("feeding", "V", "fx_drone.mp4@6.5", S_, ""), ("keeping", "P", "paper.jpg", 50, Y),
                (None, "V", "f7_line.mp4@1.0", S_, "")]),
    _seg("bA", [(None, "V", "b_bA_0.mp4@=", S_, "")]),
    _seg("n3", [("opened", "V", "fx_tape.mp4@0", S_, ""), ("david", "V", "fx_tape2.mp4@2.0", S_, ""), (None, "V", "fx_hug.mp4@0.5", S_, "")]),
    _seg("n4", [("his", "V", "fx_people.mp4@1.0", S_, ""), ("he", "V", "fx_hug.mp4@4.5", S_, ""),
                (None, "P", "quote.jpg", 50, Y + ":&ldquo;He_was_a_hero,|my_hero.&rdquo;")]),
    _seg("bE2", [(None, "V", "b_bE2_0.mp4@=", S_, "")]),
    _seg("n5", [("people", "V", "nb_donate.mp4@0.3", S_, ""), ("than180000", "V", "ws_sign.mp4@11.0", S_, ""), ("for", "P", "paper.jpg", 50, Y),
                (None, "V", "nb_pray.mp4@3.2", S_, "")]),          # the card cuts in on "one hundred and eighty thousand"
    _seg("n6", [("we", "V", "abc_david.mp4@0", S_, "z1.15"), (None, "P", "sa_home.jpg", 50, "")]),
    ("end", [(1, "P", "sa_home.jpg", 50, "")]),
]
CREDIT = {"X": "", "V": ""}
BITECREDIT = {"bE1": "ELLIOT, WORSHIPPER &middot; TMJ4 / BEN JORDAN", "bE2": "ELLIOT, WORSHIPPER &middot; TMJ4 / BEN JORDAN",
              "bA": "MILWAUKEE &middot; TMJ4 NEWS, DEC 2026"}
PC = {"paper.jpg": "", "quote.jpg": "AMARU MAHDI, HIS FRIEND &middot; VIA AP", "sa_home.jpg": "THESOCIALACCORDS.ORG",
      "c_vet.jpg": "ILLUSTRATIVE &middot; SHIXART1985 / WIKIMEDIA COMMONS, CC BY 2.0",
      "c_hoop.jpg": "ILLUSTRATIVE &middot; SHIXART1985 / WIKIMEDIA COMMONS, CC BY 2.0",
      "c_fish.jpg": "ILLUSTRATIVE &middot; NAHID HOSSAIN / WIKIMEDIA COMMONS, CC BY-SA 3.0"}
_CR = {"abc": "DAVID ALSTON &middot; FAMILY PHOTO VIA ABC7", "fx_": "MILWAUKEE &middot; FOX6 NEWS", "ws_": "MILWAUKEE &middot; WISN 12 NEWS",
       "nb_": "OSHKOSH, WIS. &middot; NBC 26", "f7_": "MILWAUKEE &middot; FOX6 NEWS"}
for c_ in CLIPS:
    PC[f"{c_}.mp4@0"] = _CR.get(c_[:3], "")
# Gentle bed (Eternal Sunshine theme, Tal's Drive library), low under the shooting line and the bites, lifting into n6, dead stop.
MUSIC_CUES = [("level", "h1", -3), ("level", "bE1", -8), ("level", "n1", -2), ("level", "bA", -8), ("level", "n3", -6),
              ("level", "n4", -3), ("level", "bE2", -8), ("level", "n5", -2), ("gap", "n6", 0.4), ("level", "n6", -2.5), ("cut", "n6.end")]          # the track swells into n6 by itself; -2.5 keeps the voice >= 10 dB over it
MUSIC_AUTO = False
GEO = {"MILWAUKEE": {"box": (-135, -55, 15, 55), "view0": (-98, 39, 60), "view1": (-87.95, 43.04, 7), "lines": ["us_states.geojson"],
                     "hl": [("us_states.geojson", "name", "Wisconsin")], "labels": [("MILWAUKEE", -87.95, 42.5, 70), ("WISCONSIN", -89.8, 44.6, 44)]},
       "EGYPT": {"box": (10, 50, 10, 42), "view0": (30, 27, 40), "view1": (30.8, 26.8, 14), "lines": [],
                 "hl": [("countries.geojson", "NAME", "Egypt")], "labels": [("EGYPT", 30.0, 26.0, 70)]}}
