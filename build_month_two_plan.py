from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r"C:\Users\taldo\Downloads\videos to edit\VIDEOS OUT\Social Accords Month Two Content Plan.docx"
NAVY, PALE, GOLD = "17365D", "EEF3F8", "C9A227"

def shade(cell, color):
    p = cell._tc.get_or_add_tcPr(); x = OxmlElement('w:shd'); x.set(qn('w:fill'), color); p.append(x)
def border(cell):
    p=cell._tc.get_or_add_tcPr(); b=OxmlElement('w:tcBorders')
    for side in ('top','left','bottom','right'):
        x=OxmlElement('w:'+side); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'D9D9D9'); b.append(x)
    p.append(b)
def hyperlink(p, label, url):
    rid=p.part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
    h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid); r=OxmlElement('w:r'); rp=OxmlElement('w:rPr'); c=OxmlElement('w:color'); c.set(qn('w:val'),NAVY); rp.append(c); u=OxmlElement('w:u'); u.set(qn('w:val'),'single'); rp.append(u); r.append(rp); t=OxmlElement('w:t'); t.text=label; r.append(t); h.append(r); p._p.append(h)
def text(cell, value, bold=False, size=8.1):
    p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); r=p.add_run(value); r.bold=bold; r.font.name='Aptos'; r.font.size=Pt(size); return p
def table(doc, headers, rows, widths, links=None):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.width=Inches(widths[i]); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; shade(c,NAVY); border(c); p=text(c,h,True)
        for r in p.runs: r.font.color.rgb=RGBColor(255,255,255)
    for n,row in enumerate(rows):
        cells=t.add_row().cells
        for i,val in enumerate(row):
            c=cells[i]; c.width=Inches(widths[i]); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; border(c)
            if n%2: shade(c,PALE)
            if links and i in links and val.startswith('@'):
                hyperlink(c.paragraphs[0],val,'https://www.instagram.com/'+val[1:]+'/')
            else: text(c,val)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
def heading(doc,s,l=1):
    p=doc.add_paragraph(style=f'Heading {l}'); p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(5); p.add_run(s); return p
def bullets(doc, rows):
    for row in rows:
        p=doc.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(2); p.add_run(row)

doc=Document(); sec=doc.sections[0]
for a in ('top_margin','bottom_margin','left_margin','right_margin'): setattr(sec,a,Inches(.58))
for sty,size in [('Normal',9.2),('Title',23),('Heading 1',15),('Heading 2',11)]:
    s=doc.styles[sty]; s.font.name='Aptos' if sty=='Normal' else 'Aptos Display'; s.font.size=Pt(size); s.font.color.rgb=RGBColor(0,0,0)
p=doc.add_paragraph(style='Title'); p.add_run('Social Accords Month Two Content Plan')
p=doc.add_paragraph('Approval pool and posting plan for Montana'); p.runs[0].italic=True
p=doc.add_paragraph(); p.add_run('Goal: ').bold=True; p.add_run('Approve and schedule 40 posts. The tables below are the wider content pool from which those 40 will be selected.')
p=doc.add_paragraph(); p.add_run('How to use: ').bold=True; p.add_run('Enter Yes or No in the Montana column and add a posting date or next action in Comments. A post counts toward the 40 only when it is approved and dated.')
p=doc.add_paragraph(); p.add_run('Creator outreach: ').bold=True; p.add_run('Log outreach in the creator dashboard so Kelsey can track it in Metricool. Keep access credentials outside this document.')
p=doc.add_paragraph(); hyperlink(p,'Open the Social Accords creator dashboard','https://tal-outreach.onrender.com')

heading(doc,'Month Two Target')
table(doc,['Content type','Target posts','Selection rule'],[
('Tal the Traveler','8','Choose from Tal content and approved street interviews.'),('Montana','3','Prioritize the three strongest finished or nearly finished ideas.'),('Creator collaborations','12','Approve only with confirmed creator, concept, budget, and delivery plan.'),('Social Accords originals','9','Use the original concepts below or move an approved Tal or street item here.'),('Carousels','8','Select the strongest researched stories for the design team.')],[1.55,.9,4.55])
heading(doc,'Contents')
bullets(doc,['Tal the Traveler content and homeless kindness','Street interviews and additional Israel ideas','Montana content and Los Angeles ideas','Creator collaboration shortlist','Social Accords originals','Carousel pipeline'])

heading(doc,'Tal the Traveler Content')
tal='''1|Save a Childs Heart with Julius|Edited
2|Hospital visit|Edited
3|Open slot for a new Tal idea|Open
4|Nissim Black NAS Daily style|Edited - final touches
5|Nissim Black POV|Edited
6|Muslim man in a vintage car|Filmed
7|Tell Me Your Good News with Gabe Einhorn|Needs final edit
8|Free Hugs Tel Aviv|Needs final edit
9|Erez and Shlomit|Edited
10|Tell Me Where You Are From|Filmed
11|Nigerian church POV|Needs edit
12|What Makes You Happy|Needs edit
13|Sivan|Needs edit
14|Oasis of Peace|Filmed
15|Temple shared by Indians and Pakistanis|Filmed
16|Yemenite woman on a motorbike|Needs edit
17|Algerian man kindness story|Needs edit
18|Woman from Gaza|Needs edit'''
table(doc,['#','Video','Status','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in tal.splitlines()],[.35,3.65,1.15,1.45])
heading(doc,'Homeless Kindness',2)
table(doc,['#','Video','Status','Montana Yes No / Comments'],[
('19','1,000 shekels act of kindness with a barber','Needs edit',''),('20','Homeless transformation, music only','Filmed',''),('21','Feeding the homeless, no words','Filmed','')],[.35,3.65,1.15,1.45])
heading(doc,'Street Interviews')
street='''22|Japanese Christian couple in Israel|Filmed
23|Black Christian basketball player|Filmed
24|Brazilian Christian|Filmed
25|Christian woman from Ethiopia|Filmed
26|Couple from the UK and India|Filmed
27|Tunisian Muslim who speaks 35 languages|Filmed
28|Ethiopian Jewish woman|Filmed
29|Jewish woman from Liberia|Filmed'''
table(doc,['#','Video','Status','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in street.splitlines()],[.35,3.65,1.15,1.45])
p=doc.add_paragraph('Approved street interviews may be counted as Social Accords originals when that is the better publishing fit.'); p.runs[0].italic=True

heading(doc,'Additional Israel Ideas')
ideas='''30|Aziz Abu Sarah and Maoz Inon|Friendship across loss; possible NAS Daily style, POV, or both. Already contacted.
31|Synagogue of Pekiin|Jewish family that never left Pekiin keeps an ancient synagogue among Druze and Arab neighbours.
32|Journey to Israel from Ethiopia or Eritrea|Find a person who made the journey and tell the story with care.
33|King Lati|Israeli heir to a Senegalese throne. Verify all biographical details before production.
34|Phone to the Middle East|Record messages, have local creators deliver them, and film the replies.
35|Taking a homeless man to eat|Hear his story of loss and his desire to leave drugs behind.
36|Akram Abed and Arabeska Haifa|Story of an inclusive restaurant celebrating food, Arab culture, and LGBTQ+ community.'''
table(doc,['#','Idea','Concept','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in ideas.splitlines()],[.35,1.6,4.35,1.15])
heading(doc,'Re Edit Archive',2)
archive='''37|Shabbat dinner with a stranger|Tal asks a stranger to join Shabbat dinner.
38|Black Christian from Jamaica and Ghana|Previously reached 1M views.
39|Muslim police officer in Israel|Re-edit opportunity.
40|Girl from South Korea in Israel|Re-edit opportunity.
41|Christian Indian in Israel|Re-edit opportunity.
42|Nigerians in Israel|Previously reached 3.2M views.'''
table(doc,['#','Video','What it is','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in archive.splitlines()],[.35,1.8,3.8,1.5])

heading(doc,'Montana Content')
montana='''1|Montana and Michael|Conversation with an Egyptian Coptic Christian.|Filmed
2|Hug Me If You Are Having a Bad Day|Montana asks strangers for a free hug.|Needs edit
3|Buying Out the Fruit Vendor|Montana buys a vendors full stock as an act of kindness.|Needs edit
4|Montana with Matthew and James Maslow|Collaboration with The Social Accords.|Edited
5|Dance video with other cultures in LA|Culture-led dance piece.|Edited'''
table(doc,['#','Video','What it is','Status','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in montana.splitlines()],[.35,1.55,2.75,1.05,1.35])
heading(doc,'Los Angeles Ideas',2)
la='''Dr Kwane Stewart|The Street Vet treats homeless peoples pets for free. Montana joins him in LA and The Social Accords covers one treatment.
Dr Yehudah Pryce|After more than 16 years in prison, he found Judaism, earned a doctorate, and now helps people rebuild their lives.
Carine Attieh Bassili|Lebanese Christian singer. Confirm all context and permissions before production.'''
table(doc,['Idea','Story','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in la.splitlines()],[1.65,4.85,1.2])

heading(doc,'Creator Collaboration Shortlist')
creators='''1|Morgan Kaliszuk|Kindness content; strong collaboration potential.
2|Liellee Blinkoff|Ask a woman what she is proud of; possible cancer-survivor story.
3|@gabe_einhorn|POV: a Jew and a Muslim feed homeless people in New York City.
4|@gabe_einhorn|Gabe takes an Indian non-Jew to shop for Shabbat dinner.
6|@yoavazbeatbox|AZ B-Box: Sit down if you are sad; could become a multi-person compilation.
7|@young_sbn_|Paid $600. Social Accords collaboration with David, a man in need.
8|@ahmedkassem.official|Egyptian creator; possible brick-factory kindness stories.
9|Lourd Atia|Muslim Israeli woman and Jewish partner help homeless people or share a meal.
10|@keenanbank|In contact.
11|Peter Bond|In contact.
12|@niall.donnan|Potential repeat collaboration.
13|@ezelcutz|Potential repeat collaboration.
14|@victorthegoodboss|Potential collaboration.
15|@gwarnin.studio|London street and kindness content.
16|@branchout.experiences|Jerusalem-based positive-content collaboration.
17|@mariabiblewalks|Christian creator in Jerusalem.
18|@that_semite|Potential peace interview or related concept.
19|@dancooking7|New York creator who cooks for homeless people.
20|Dudi Kepler|Potential collaboration.
21|@gabe_einhorn|Muslims and Jews; filmed September 29 and needs editing.
22|@softj_prank|Nigeria; kindness videos and social experiments.
23|@b.edroo|Syria; kindness content.
24|Slightly Enlightened|Kindness content in America.
25|@benji_siko|Ethiopia.
26|Street Naija|Africa.
27|Builders of the Middle East|Tal has spoken with the management team.
28|Chris Rod|Taking homeless people out to spend time together.
29|Video Lee|In contact.
30|@fortworthpeople|Potential collaboration.'''
table(doc,['#','Creator','Collaboration idea or status','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in creators.splitlines()],[.35,1.8,4.0,1.3],links={1})
p=doc.add_paragraph('Collaboration gate: confirm creator, concept, budget, deliverables, and target posting date before approval.'); p.runs[0].italic=True

heading(doc,'Social Accords Originals')
originals='''1|Call Someone You Love|Filmed in Israel without naming Israel. No face on camera, so it can work as an original.
2 to 4|Kindness tests in Syria|Three Arabic-language pieces organised by Havyi. Budget: $500 for all three.
5|LA Humans of New York style|Ask people about the hardest thing they have been through and how they overcame it.
6|LA Meta glasses kindness|Buy flowers for strangers, or test help and reward it with $100.
7|POV meeting a Jew abroad|Tal coordinates the piece.
8|Reichman University students|Students make kindness videos and UGC-style content.
9|Open Montana idea|Add a new idea or move an approved Tal or street item here.
10|Miami Hummus Achla|Will hosts at Hummus Achla, a Miami Israeli hummus restaurant owned by a Muslim. Already filmed; needs edit.'''
table(doc,['#','Video','Plan','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in originals.splitlines()],[.55,1.7,4.05,1.15])
heading(doc,'More Original Ideas',2)
more='''10|Kindness test in the West Bank|A host runs a street kindness test.
11|Haseki Sultan|Jerusalem Old City kitchen that has fed people for free for centuries.
12|Firqat Al Nur Orchestra|Jewish and Arab musicians in Israel who play together every week.
13|Queen of Sheba|A Jewish Ethiopian woman hosts kindness interactions with strangers.'''
table(doc,['#','Idea','Plan','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in more.splitlines()],[.55,1.7,4.05,1.15])

heading(doc,'Carousel Pipeline')
car='''1|Brothers reunited after 74 years|India and Pakistan. Hook: They were separated for 74 years. Then strangers brought them back together.|Washington Post
2|A stranger and a lonely boy|India. Hook: She spent a few minutes with a little boy. What happened next made millions cry.|Indian Express / @shafeera.s
3|Rivals and a kidney donation|Hook: He accused his rival of cheating. Ten years later, he saved his life.|Washington Post / Good Morning America
4|Brandon Farbstein|Anti-bullying advocate and speaker. Verify claims before design.|Eagles Talent / Richmond Magazine
5|Yusra and Sara Mardini|Syrian sisters who helped pull a disabled boat to Lesbos.|Source to verify
6|Vivian Silver|Peace activist who helped Gazan patients access Israeli hospitals.|Source to verify
7|Dr David Hasan|Palestinian-American neurosurgeon and community builder.|The National / Duke
8|Tachlowini Gabriyesos|Eritrean refugee who represented the Refugee Olympic Team.|Source to verify
9|Arno Michaelis and Pardeep Singh Kaleka|A former white supremacist and a Sikh man became friends.|Source to verify
10|Yossi and Haya Shalva|Father and daughter cross marathon finish lines together.|Source to verify
11|Aisam ul Haq Qureshi and Amir Hadad|Pakistani Muslim and Israeli Jewish doubles partners.|Source to verify
12|Nasir Dhillon and Bhupinder Singh Lovely|Creators reunite families separated during Partition.|Source to verify
13|Susan Retik and Patti Quigley|Two 9 11 widows later helped widows in Afghanistan.|Source to verify'''
table(doc,['#','Story','Working angle','Source or watch link','Montana Yes No / Comments'],[tuple(x.split('|'))+('',) for x in car.splitlines()],[.35,1.35,3.15,1.35,1.15])
p=doc.add_paragraph('Research queue: identify independently sourced stories of Afghan women who escaped, rebuilt their lives, fought for education, or help other women rebuild.'); p.runs[0].italic=True
heading(doc,'Approval Checklist')
bullets(doc,['Approve or decline each item and add a concise reason or next action.','Add a posting date before counting it toward the 40-post target.','For collaborations, confirm budget, creator agreement, deliverables, and posting plan.','For carousels and factual stories, verify core facts and gather direct source links before design begins.','For sensitive stories, confirm consent, tone, and final framing before publication.'])
doc.core_properties.title='Social Accords Month Two Content Plan'; doc.core_properties.author='Social Accords'; doc.save(OUT); print(OUT)
