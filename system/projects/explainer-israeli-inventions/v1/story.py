# 5 ISRAELI INVENTIONS YOU USE WITHOUT KNOWING. EXPLAINER (AI-VIDEO-GUIDE C + D): George narrator, Blender studio objects
# (system/tools/blender/studio.py: usb, phone, drip, pill, bandage, 3.5 s each), real Commons photos, two OpenArt stills
# (capsule in a palm, bandage being tightened). Script + sources + flags: ../SCRIPT.md. "Filed the patent", never "invented"
# (the USB stick claim is disputed). Waze price left out. Drip hectares figure dated 2012.
# 2026-11-24c: no repeated pictures (LESSONS 261). New real photos inv_*.jpg (Flickr CC BY 2.0 via Openverse, Museums Victoria CC BY 4.0);
# sources: A:/CLAUDE WORK/israeli-inventions/ and ../raw/CREDITS.md. n6 s2 is a 1942-dated WWII field dressing (a type, not the ones Bar-Natan saw).
LOOK = "deploy"
VOICE = "JBFqnCBsd6RMkjVDRZzb"      # George
SPEED = 1.1
L = [("n1", "You probably touched an Israeli invention today. Here are five, and the last one saves lives."),
     ("n2", "Number one. The USB stick. In nineteen ninety-nine, engineers at an Israeli company called M-Systems filed the patent."),
     ("n3", "Number two. Waze. Drivers share what's on the road ahead, and in twenty thirteen, Google bought it."),
     ("n4", "Number three. Drip irrigation. Simcha Blass and his son built the plastic emitter in the nineteen-sixties. By twenty twelve, it watered over ten million hectares."),
     ("n5", "Number four. A camera you swallow. Gavriel Iddan's PillCam was cleared in two thousand and one. Since then, millions of procedures."),
     ("n6", "Number five. In nineteen eighty-four, a medic named Bernard Bar-Natan noticed the army's bandages were dated nineteen forty-two. So he designed a new one."),
     ("n7", "The Emergency Bandage went on sale in nineteen ninety-eight, and it's made to stop serious bleeding."),
     ("n8", "Five small ideas. Millions of people. Which one surprised you? Tell me below.")]
SEQ = [("n1", .40), ("n2", .30), ("n3", .30), ("n4", .30), ("n5", .55), ("n6", .25), ("n7", .40), ("n8", .40)]
TEXT = {
    "n1": "!You probably touched | !an Israeli invention | today. | Here are *five, | and the last one | saves *lives.",
    "n2": "Number one. | The *USB stick. | In 1999, | engineers at | an Israeli company | called M-Systems | filed the *patent.",
    "n3": "Number two. | *Waze. | Drivers share | what&rsquo;s on | the road ahead, | and in 2013, | *Google bought it.",
    "n4": "Number three. | *Drip irrigation. | Simcha Blass | and his son | built the plastic | *emitter | in the 1960s. | By 2012, | it watered over | *10 million hectares.",
    "n5": "Number four. | A camera | you *swallow. | Gavriel Iddan&rsquo;s | *PillCam | was cleared | in 2001. | Since then, | *millions | of procedures.",
    "n6": "Number five. | In 1984, | a medic named | Bernard Bar-Natan | noticed the army&rsquo;s | bandages were dated | 1942. | So he designed | a *new one.",
    "n7": "The Emergency Bandage | went on sale | in 1998, | and it&rsquo;s made | to stop | serious *bleeding.",
    "n8": "Five small *ideas. | Millions of *people. | Which one | surprised you? | Tell me *below.",
}
CREDIT = {"X": "", "V": ""}
AI = "AI IMAGE &middot; NOT A REAL PHOTO"
R3 = "3D ILLUSTRATION"
PC = {"usb-flash-drive.jpg": "USB FLASH DRIVE &middot; EU+MEXICO, CC0",
      "drip_button_dripper.jpg": "DRIP EMITTER &middot; BORISSHIN, CC BY-SA 4.0",
      "drip_cover_cabbage.jpg": "DRIP IRRIGATION &middot; SCHLAGHECKEN JOSEF, CC BY-SA 4.0",
      "capsule_endoscopy1.jpg": "CAPSULE ENDOSCOPY &middot; JANAK BHATTA, CC BY-SA 4.0",
      "bandage_packaging.jpg": "THE EMERGENCY BANDAGE &middot; STRUPPIG TAUCHER, CC BY 4.0",
      "ai_capsule.jpg": AI, "ai_bandage.jpg": AI,
      "inv_waze_hand.jpg": "WAZE IN ISRAEL &middot; MAJENTO, CC BY 2.0",
      "inv_firstaid_kit.jpg": "FIRST AID KIT &middot; MARCIN WICHARY, CC BY 2.0",
      "inv_dressing_1942.jpg": "FIELD DRESSING, DEC 1942 &middot; MUSEUMS VICTORIA / SANDRA MORROW, CC BY 4.0",
      "inv_drip_drop.jpg": "DRIP IRRIGATION &middot; JOBYONE, CC BY 2.0",
      "inv_crowd.jpg": "SHIBUYA, TOKYO &middot; DIMITRY B, CC BY 2.0",
      "inv_waze_screen.jpg": "WAZE &middot; DIAPER (FLICKR), CC BY 2.0",
      "obj_usb.mp4@0": R3, "obj_phone.mp4@0": R3, "obj_drip.mp4@0": R3, "obj_pill.mp4@0": R3, "obj_bandage.mp4@0": R3,
      "obj_usb.mp4@0.8": R3, "obj_phone2.mp4@0": R3, "obj_phone2.mp4@1": R3, "obj_bandage.mp4@1.5": R3}
PLAN = [
    ("n1", [(-2.3, "P", "inv_waze_hand.jpg", 50, "dim title:5_ISRAELI_INVENTIONS|YOU_USE_EVERY_DAY"), (1, "P", "inv_firstaid_kit.jpg", 92, "")]),
    ("n2", [(-3.3, "V", "obj_usb.mp4@0", 50, "flash title:No._1|USB_STICK"), (1, "P", "usb-flash-drive.jpg", 50, "whip")]),
    ("n3", [(-3.3, "V", "obj_phone.mp4@0", 50, "title:No._2|WAZE"), (1, "V", "obj_phone2.mp4@0", 50, "title:June_2013|GOOGLE_BUYS_WAZE")]),
    ("n4", [(-3.4, "V", "obj_drip.mp4@0", 50, "title:No._3|DRIP_IRRIGATION"), (.45, "P", "drip_button_dripper.jpg", 50, "whip"), (1, "P", "drip_cover_cabbage.jpg", 50, "")]),
    ("n5", [(-2.6, "P", "ai_capsule.jpg", 50, "flash title:No._4|A_CAMERA_YOU_SWALLOW"), (-3.0, "V", "obj_pill.mp4@0", 50, ""), (1, "P", "capsule_endoscopy1.jpg", 50, "whip")]),
    ("n6", [(-3.4, "V", "obj_bandage.mp4@0", 50, "title:No._5|THE_LAST_ONE"), (-3.0, "P", "inv_dressing_1942.jpg", 50, "title:Dated|1942"), (1, "P", "bandage_packaging.jpg", 50, "")]),
    ("n7", [(-2.6, "P", "bandage_packaging.jpg", 75, "z1.5"), (1, "P", "ai_bandage.jpg", 50, "z1.15")]),
    ("n8", [(-1.3, "P", "inv_drip_drop.jpg", 70, "flash"), (-1.8, "P", "inv_crowd.jpg", 50, ""), (1, "P", "inv_waze_screen.jpg", 50, "")]),
    ("end", [(1, "P", "inv_waze_screen.jpg", 50, "")]),
]
