"""Build the Word résumé from app/data/resume.json.

Usage (from anywhere; paths default to the repo's):
    python scripts/resume/build-docx.py [input.json] [output.docx]

Defaults: app/data/resume.json -> public/downloads/noel-lines-resume.docx
Needs python-docx (see requirements.txt). The PDF comes from build-pdf.sh, and
the page itself reads the same JSON, so regenerate all three together. The
summary's years figure is fixed at the year of generation.
"""
import datetime, json, sys
from pathlib import Path
from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, RGBColor

root = Path(__file__).resolve().parents[2]
src = sys.argv[1] if len(sys.argv) > 1 else root / "app/data/resume.json"
out = sys.argv[2] if len(sys.argv) > 2 else root / "public/downloads/noel-lines-resume.docx"
d = json.load(open(src, encoding="utf-8"))

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for side in ("left_margin", "right_margin"): setattr(sec, side, Inches(0.8))
sec.top_margin = Inches(0.7); sec.bottom_margin = Inches(0.7)

normal = doc.styles["Normal"]
normal.font.name = "Calibri"; normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
normal.paragraph_format.space_after = Pt(3)
bullet = doc.styles["List Bullet"]
bullet.font.name = "Calibri"; bullet.font.size = Pt(10.5)
bullet.paragraph_format.space_after = Pt(2)

def hyperlink(par, text, url):
    r_id = par.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), r_id)
    r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    c = OxmlElement("w:color"); c.set(qn("w:val"), "1F4E79"); rpr.append(c)
    r.append(rpr); t = OxmlElement("w:t"); t.text = text; r.append(t); h.append(r)
    par._p.append(h)

def rule(par):
    ppr = par._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "888888")): bt.set(qn(k), v)
    b.append(bt); ppr.append(b)

def heading(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text.upper()); r.bold = True; r.font.size = Pt(10); r.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    rule(p)

def bullets(items):
    for b in items:
        p = doc.add_paragraph(style="List Bullet"); p.add_run(b)

# Name, headline, contact
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
r = p.add_run(d["name"]); r.bold = True; r.font.size = Pt(22)
p = doc.add_paragraph(); r = p.add_run(d["headline"]); r.bold = True; r.font.size = Pt(11)
p = doc.add_paragraph()
for i, c in enumerate(d["contact"]):
    if i: p.add_run("  ·  ")
    hyperlink(p, c["value"], c["href"])

years = datetime.date.today().year - d["careerStartYear"]
heading("Summary"); doc.add_paragraph(d["summary"].replace("{years}", str(years)))

heading("Experience")
width = sec.page_width - sec.left_margin - sec.right_margin
for job in d["experience"]:
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.keep_with_next = True
    p.paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run(f'{job["role"]} — {job["company"]}'); r.bold = True; r.font.size = Pt(11)
    p.add_run("\t" + job["period"]).font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    if "bullets" in job: bullets(job["bullets"])
    for g in job.get("groups", []):
        gp = doc.add_paragraph(); gp.paragraph_format.space_before = Pt(4); gp.paragraph_format.keep_with_next = True
        gr = gp.add_run(g["heading"]); gr.bold = True
        bullets(g["bullets"])

heading("Skills")
for s in d["skills"]:
    p = doc.add_paragraph(); p.add_run(s["label"] + ": ").bold = True; p.add_run(s["items"])

heading("Education")
for e in d["education"]:
    p = doc.add_paragraph(); p.add_run(e["degree"]).bold = True; p.add_run(" " + e["detail"])

cp = doc.core_properties
cp.title = "Noel Lines — Résumé"; cp.author = d["name"]; cp.last_modified_by = d["name"]
cp.subject = ""; cp.keywords = ""; cp.comments = ""; cp.category = ""
import datetime
now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0, tzinfo=None)
cp.created = now; cp.modified = now
doc.save(out)
print("wrote", out)
