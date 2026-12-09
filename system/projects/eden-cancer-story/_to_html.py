import html, re
P = 'C:/Users/taldo/Downloads/videos to edit/system/projects/eden-cancer-story/'
src = open(P + 'EDEN-ALL-CLIPS-HEBREW-ENGLISH.md', encoding='utf-8').read().split('\n')
HEB = re.compile(r'[\u0590-\u05FF]')
body = []
i = 0
# skip the original header block (first heading + notes); we write our own
while i < len(src) and not src[i].startswith('# Visit'):
    i += 1
block = None
for line in src[i:]:
    s = line.rstrip()
    if not s:
        continue
    if s.startswith('# '):
        body.append(f'<h2>{html.escape(s[2:])}</h2>')
    elif s.startswith('## '):
        body.append(f'<h3>{html.escape(s[3:])}</h3>')
    elif s.startswith('- **'):
        m = re.match(r'- \*\*(.+?)\*\* (.*)', s)
        body.append(f'<div class="row"><div class="t">{html.escape(m[1])}</div><div class="en plain">{html.escape(m[2])}</div></div>')
    elif s.startswith('**') and s.endswith('**') and '·' not in s and ' to ' not in s and not re.match(r'\*\*\d', s):
        body.append(f'<p class="note">{html.escape(s.strip("*"))}</p>')
    elif s.startswith('**IMG_'):
        body.append(f'<p class="note">{html.escape(s.replace("**", ""))}</p>')
    elif s.startswith('**'):
        m = re.match(r'\*\*(.+?)\*\*', s)
        stamp = m[1]
        who = ''
        if ' · ' in stamp:
            stamp, who = stamp.split(' · ', 1)
        cls = 'eden' if who.startswith('Eden') else ''
        body.append(f'<div class="row {cls}"><div class="t">{html.escape(stamp)}<span class="who">{html.escape(who)}</span></div>')
        block = True
    elif s.startswith('*') and s.endswith('*'):
        body.append(f'<div class="en">{html.escape(s.strip("*"))}</div></div>')
        block = None
    elif HEB.search(s):
        body.append(f'<div class="he" dir="rtl" lang="he">{html.escape(s)}</div>')
    else:
        body.append(f'<p>{html.escape(s)}</p>')
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eden hospital clips - transcript</title>
<style>
body{{font-family:Segoe UI,Arial,sans-serif;max-width:860px;margin:24px auto;padding:0 16px;color:#1c1c1c;background:#fff;line-height:1.45}}
h1{{font-size:24px;margin-bottom:4px}} h2{{margin-top:36px;border-bottom:2px solid #1c1c1c;padding-bottom:4px;font-size:20px}}
h3{{margin-top:28px;font-size:17px;background:#f0f0f0;padding:6px 10px;border-radius:4px}}
.intro{{background:#fff8e1;border:1px solid #e6d28a;padding:10px 14px;border-radius:6px;font-size:14px}}
.row{{display:grid;grid-template-columns:150px 1fr;column-gap:14px;padding:6px 0;border-bottom:1px solid #eee}}
.row.eden{{background:#f3f8ff}}
.t{{font-variant-numeric:tabular-nums;font-weight:600;font-size:13px;grid-row:span 2}}
.who{{display:block;font-weight:400;color:#555}}
.he{{grid-column:2;font-size:16px}} .en{{grid-column:2;font-style:italic;color:#333}} .en.plain{{font-style:normal}}
.note{{color:#555;font-size:14px}}
</style></head><body>
<h1>Eden in the hospital - transcript of every clip</h1>
<p class="intro"><b>For the editor.</b> Frame.io folder: SHOT IN ISRAEL / NEEDS TO BE EDITED / HOSPITAL KIDS TO TOYS.
Times are the start and end of each line inside that clip, accurate to about one second, so check each cut by ear.
Hebrew is the raw machine transcript and has spelling mistakes; do not copy it on screen. The English under it is the translation.
[unclear] means the line needs a listen. Lines where Eden speaks are shaded blue. Who is speaking was worked out from the questions and answers.</p>
{chr(10).join(body)}
</body></html>'''
open(P + 'EDEN-TRANSCRIPT-FOR-EDITOR.html', 'w', encoding='utf-8').write(page)
print(len(body), page.count('class="row eden"'), page.count('<h3>'))
