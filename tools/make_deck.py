"""Build the presentation from content.py. Usage: python make_deck.py <out_dir>"""
import sys, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from content import *

OUT = sys.argv[1]
BG, PANEL, INK, DIM, GOLD, RED = (RGBColor.from_string(x) for x in ("12100E", "1C1916", "E9E1D3", "A99D8A", "C9A25A", "B5533C"))
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)

def text(s, x, y, w, h, lines, size=18, color=INK, bold=False):
    tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame; tf.word_wrap = True
    for i, line in enumerate([lines] if isinstance(lines, str) else lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = line; r.font.size = Pt(size); r.font.color.rgb = color; r.font.bold = bold; r.font.name = "Georgia"
        p.space_after = Pt(size * 0.45)

def panel(s, x, y, w, h, title, lines, size=14, accent=GOLD):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    b.fill.solid(); b.fill.fore_color.rgb = PANEL; b.line.color.rgb = accent
    text(s, x + .15, y + .1, w - .3, .4, title, 15, accent, True)
    text(s, x + .15, y + .6, w - .3, h - .7, lines, size)

def slide(title, kicker, notes):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    text(s, .6, .35, 12, .4, kicker.upper(), 12, DIM, True); text(s, .6, .7, 12, .9, title, 32, GOLD, True)
    s.notes_slide.notes_text_frame.text = notes
    return s

n = {k: sum(r[3] == k for r in REQS) for k in ["Must", "Should", "Could", "Won't"]}
top = sorted(RISKS, key=lambda r: -SCORE[r[3]] * SCORE[r[4]])[:3]

s = slide(PROJECT, "Project management · final project", "Introduce yourself and the one-line idea. About 20 seconds.")
text(s, .6, 2.0, 11, 1.2, TAGLINE, 24)
text(s, .6, 5.6, 11, 1, [f"{PM}  ·  Sponsor: {SPONSOR}", f"Team of 4  ·  10 weeks  ·  {START} to {END}"], 16, DIM)

s = slide("The concept", "From the charter · 1-2 min", "Problem, solution, why it changed from the Abyss pathway idea. The pivot is the main insight from writing the charter.")
panel(s, .6, 1.8, 3.9, 4.9, "Problem", ["LOTMCraft has 11 pathways and about 500 abilities.", "Documentation is one long wiki page per pathway: no cross-pathway search, poor on a phone.", "The mod's Discord answers the same questions every day."], accent=RED)
panel(s, 4.7, 1.8, 3.9, 4.9, "Solution", ["A free, static web app built from the mod's own wiki data.", "Search every ability, browse Sequence 9 to 0, compare pathways, track your advancement.", "Refreshed with one command when the mod updates."])
panel(s, 8.8, 1.8, 3.9, 4.9, "Why not my first idea", ["I started the term with a charter to build the Abyss pathway inside the mod.", "That plan ran ten months, cannot be published as an app, and needs teammates who already know the mod.", "Same community, same sponsor, but a scope a 4-person team can ship in 10 weeks."])

s = slide("Key requirements", "Requirements · MoSCoW · Business model canvas · 1-2 min", "24 features. Point out that the Won't column is a real decision, and that the BMC shows zero revenue, so cost must stay zero: that is why there is no back end.")
for i, (k, col) in enumerate([("Must", RED), ("Should", GOLD), ("Could", DIM), ("Won't", DIM)]):
    panel(s, .6 + i * 3.07, 1.8, 2.92, 3.3, f"{k} ({n[k]})", [r[1] for r in REQS if r[3] == k][:8], 11, col)
panel(s, .6, 5.3, 12.13, 1.6, "What the canvas told us", ["Value: find any ability in seconds, on a phone, beside the game. Customers: new players, planners, the mod team itself.",
      "Revenue is none (fan project), so running cost has to be $0: static site, no accounts, no server."], 13)

s = slide("Stakeholders and RACI", "Who cares and who decides · 1-2 min", "Four stakeholders matter most. Wiki editors were the surprise.")
key = [x for x in STAKEHOLDERS if x[0] in ("SwimmingTuna", "Capstone instructor", "LOTMCraft players", "Community wiki editors")]
for i, x in enumerate(key):
    panel(s, .6 + i * 3.07, 1.8, 2.92, 2.9, x[0], [x[1], "Wants: " + x[5]], 12)
panel(s, .6, 4.9, 6, 2.0, "RACI in one line each", ["Sponsor is accountable for scope changes, not the PM.", "Capstone instructor is accountable for accepting the charter.", "Every build activity has one accountable person and a named doer."], 13)
panel(s, 6.75, 4.9, 5.98, 2.0, "Insight", ["Wiki editors only appeared once I mapped where the data comes from. They have no formal role, but without their pages the product has no content."], 13, RED)

s = slide("Top risks and the plan for each", "Known knowns · 1 min", "Three risks only. Each has an owner and a trigger in the register.")
for i, r in enumerate(top):
    panel(s, .6 + i * 4.1, 1.8, 3.93, 5.0, f"{r[0]} · {rating(r[3], r[4])} · {r[5]}", [r[1], "Plan: " + r[6], "Owner: " + r[7]], 13, RED if rating(r[3], r[4]) in ("Critical", "High") else GOLD)

s = slide("The plan: five two-week sprints", "Schedule · 1 min", "MVP is done at the end of Sprint 2, beta after Sprint 3. Sprint 5 is deliberately a buffer of Could items.")
for i, sp in enumerate(SPRINTS):
    panel(s, .6 + i * 2.46, 1.8, 2.34, 4.0, f"Sprint {sp[0]}", [sp[1], sp[2], sp[3]], 12)
text(s, .6, 6.05, 12, .9, ["Milestones: proposal accepted Jan 15 · MVP Feb 5 · public beta Feb 19 · final release Mar 19",
     "How it meets the charter: every Must item lands by Sprint 3, leaving four weeks for depth, testing with real players and handover."], 14, DIM)

s = slide("The app", "Vibe-coded prototype · 1-2 min", "Live demo: search 'lightning', open Sailor, set progress to Sequence 5, compare two pathways. Replace the placeholders with the real links once published.")
s.shapes.add_picture(os.path.join(OUT, "app_screenshot.jpg"), Inches(.6), Inches(1.8), height=Inches(5.1))
panel(s, 7.6, 1.8, 5.13, 5.1, "Working today", [x[1] for x in REQS if x[6] == "Yes"] + ["App: beyonder-pathway-codex.lovable.app", "Code: github.com/LucasCowie/beyonder-pathway-codex", "Plans: github.com/LucasCowie/beyonders-codex"], 12)

s = slide("Lessons learned", "What the artifacts changed", "Close on these, then questions.")
panel(s, .6, 1.8, 12.13, 5.0, "Insights from doing the planning", [
 "The charter killed my first idea. Writing milestones for the Abyss pathway showed a ten-month project.",
 "The business model canvas set the architecture. No revenue means no running costs, which means a static site and no accounts.",
 "MoSCoW is mostly about the Won't column. Saying no to accounts, comments and an in-game overlay is what makes ten weeks realistic.",
 "The top risk is not technical. The data belongs to someone else and changes whenever the mod updates, so the importer is the real product.",
 "A working prototype changes the conversation: people react to something they can click faster than to a requirements list."], 15)

s = slide("Questions?", "Q&A · 1-2 min", "")
text(s, .6, 2.4, 12, 2, [PROJECT, TAGLINE], 22)

prs.save(os.path.join(OUT, "08_Presentation.pptx")); print("slides:", len(prs.slides))
