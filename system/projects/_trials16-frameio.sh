#!/bin/bash
# 2026-11-26: the 16 podcast clips booked as trials -> Frame.io APPROVED FOR TRIALS (Tal's rule: booked trials live there); remakes replace their old version.
SYS="C:/Users/taldo/Downloads/videos to edit/system"; cd "$SYS"; F="SHOT IN ISRAEL/FINAL VIDEOS/APPROVED FOR TRIALS"
while IFS='|' read -r d n old oldname <&3; do
  url=$(node scripts/frameio-deliver.mjs "projects/$d/final_draft.mp4" --name "$n" --folder "$F" --allow-any-folder 2>&1 </dev/null | grep -o "view/[0-9a-f-]*" | cut -d/ -f2)
  fs=$(node scripts/_frameio-file-info.mjs "$url" </dev/null 2>/dev/null | grep -o "size [0-9]*" | awk '{print $2}'); ls_=$(stat -c %s "projects/$d/final_draft.mp4")
  [ -n "$url" ] && [ "$fs" = "$ls_" ] || { echo "FAIL $n ($fs vs $ls_)"; continue; }
  if [ -n "$old" ]; then node scripts/_frameio-delete-one.mjs "$old" --yes --expect "$oldname" </dev/null >/dev/null 2>&1 && echo "OK $n (replaced $oldname)" || echo "OK $n, old NOT deleted: $oldname"; else echo "OK $n"; fi
done 3<<'LIST'
podcast-luai-ahmed/v2|PODCAST CLIP - Luai Ahmed V3.mp4|95aade10-8a68-4639-8917-947276589c05|PODCAST CLIP - Luai Ahmed V1.mp4
podcast-rawan/v1|PODCAST CLIP - Rawan Osman, the shopkeeper's smile V1.mp4||
podcast-william/v4|PODCAST CLIP - will.i.am, Mazel Tov in I Gotta Feeling V4.mp4|46701aea-2312-40ea-a296-1e6ee9bb38e0|PODCAST CLIP - will.i.am, Mazel Tov in I Gotta Feeling V3.mp4
podcast-mohammed/b1|PODCAST CLIP - Mohammed Al Samawi, Abraham ran after him V1.mp4||
podcast-dalia/v1|PODCAST CLIP - Dalia Ziada, she fell in love with Judaism V1.mp4||
podcast-drphil/c3|PODCAST CLIP - Dr Phil, as a Christian I believe V1.mp4||
podcast-meryl-streep/v4|PODCAST CLIP - Meryl Streep at the UN V4.mp4|017f85b6-1638-4674-ac03-5b31c49ff3b6|PODCAST CLIP - Meryl Streep at the UN V3.mp4
podcast-frank/v1|PODCAST CLIP - Frank Meeink, his Jewish boss V1.mp4||
podcast-mosab/v5|PODCAST CLIP - Mosab Hassan Yousef, Israel is my home V4.mp4|122eb29d-e608-4a71-9ccb-bcb441fbd2ca|PODCAST CLIP - Mosab Hassan Yousef, Israel is my home V3.mp4
podcast-rick/v1|PODCAST CLIP - Dr Rick Hodes, don't say no V1.mp4||
podcast-dalia/a2|PODCAST CLIP - Dalia Ziada, Egypt's stars were Jewish V1.mp4||
podcast-mohammed/v1|PODCAST CLIP - Mohammed Al Samawi, 3 Jews and a Christian V1.mp4||
podcast-drphil/v4|PODCAST CLIP - Dr Phil, which side of history V3.mp4|995af990-9188-40cd-9616-78694a7e810d|PODCAST CLIP - Dr Phil, which side of history V2.mp4
podcast-mosab/v4|PODCAST CLIP - Mosab Hassan Yousef, It's a family V1.mp4||
podcast-dalia/a3|PODCAST CLIP - Dalia Ziada, on October 7 V1.mp4||
podcast-drphil/v3|PODCAST CLIP - Dr Phil, too rich and too poor V1.mp4||
LIST
