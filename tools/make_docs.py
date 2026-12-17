"""Generate the planning artifacts in docs/ from content.py. Usage: python make_docs.py <out_dir>"""
import sys, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from docx import Document
from docx.shared import Pt
from content import *

OUT = sys.argv[1]
HEAD = PatternFill("solid", fgColor="2B2520"); GOLD = "C9A25A"
FILL = {k: PatternFill("solid", fgColor=v) for k, v in {"Must": "F4B6A6", "Should": "F8DDA0", "Could": "CFE3B4", "Won't": "D9D9D9",
        "Critical": "E06666", "High": "F4B6A6", "Medium": "F8DDA0", "Low": "CFE3B4", "R": "F8DDA0", "A": "F4B6A6", "C": "CFE2F3", "I": "EFEFEF"}.items()}
THIN = Border(*(Side(style="thin", color="999999"),) * 4)
WRAP = Alignment(wrap_text=True, vertical="top")

def sheet(wb, title, headers, rows, widths, colour_cols=()):
    ws = wb.create_sheet(title); ws.append(headers)
    for c in ws[1]: c.font = Font(bold=True, color=GOLD); c.fill = HEAD
    for r in rows: ws.append(list(r))
    for row in ws.iter_rows():
        for c in row:
            c.alignment = WRAP; c.border = THIN
            if c.row > 1 and c.column - 1 in colour_cols and c.value in FILL: c.fill = FILL[c.value]
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.freeze_panes = "A2"
    return ws

def grid(ws, r1, c1, r2, c2, title, items, fill=None):
    """One titled box of a canvas-style diagram, drawn as a merged cell."""
    ws.merge_cells(start_row=r1, start_column=c1, end_row=r2, end_column=c2)
    c = ws.cell(r1, c1, title.upper() + "\n\n" + "\n".join("• " + i if i else "" for i in items))
    c.alignment = WRAP; c.font = Font(size=10)
    for row in ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2):
        for x in row:
            x.border = THIN
            if fill: x.fill = fill

def book(name, build):
    wb = Workbook(); wb.remove(wb.active); build(wb)
    for ws in wb:  # print/PDF on one landscape page wide
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(os.path.join(OUT, name))

# --- 02 Requirements -------------------------------------------------------
def reqs(wb):
    sheet(wb, "Requirements", ["ID", "Feature", "Description", "MoSCoW", "Sprint", "Acceptance criterion", "In prototype"],
          [(a, b, c, d, e if e else "-", f, g) for a, b, c, d, e, f, g in REQS], [7, 28, 55, 10, 8, 60, 12], colour_cols=(3,))
    ws = sheet(wb, "Summary", ["MoSCoW", "Count", "Share"], [], [14, 8, 10], colour_cols=(0,))
    for k in ["Must", "Should", "Could", "Won't"]:
        n = sum(r[3] == k for r in REQS); ws.append([k, n, f"{n / len(REQS):.0%}"]); ws.cell(ws.max_row, 1).fill = FILL[k]
book("02_Project_Requirements.xlsx", reqs)

# --- 03 MoSCoW diagram + BMC ----------------------------------------------
def canvas(wb):
    ws = wb.create_sheet("MoSCoW")
    ws["A1"] = f"{PROJECT}: MoSCoW prioritisation"; ws["A1"].font = Font(bold=True, size=14)
    for i, (k, sub) in enumerate([("Must", "Without these there is no product"), ("Should", "Important, but the release survives without them"),
                                  ("Could", "Only if the sprint has slack (schedule buffer)"), ("Won't", "Agreed out of scope for this ten-week release")]):
        col = 1 + i * 2
        grid(ws, 3, col, 22, col + 1, f"{k} have" if k != "Won't" else "Won't have (this time)", [sub, ""] + [f"{r[0]} {r[1]}" for r in REQS if r[3] == k], FILL[k])
    for c in range(1, 9): ws.column_dimensions[L(c)].width = 19
    ws = wb.create_sheet("Business Model Canvas")
    ws["A1"] = f"{PROJECT}: Business Model Canvas"; ws["A1"].font = Font(bold=True, size=14)
    box = lambda k, r1, c1, r2, c2: grid(ws, r1, c1, r2, c2, k, BMC[k])
    box("Key Partners", 3, 1, 22, 2); box("Key Activities", 3, 3, 12, 4); box("Key Resources", 13, 3, 22, 4)
    box("Value Propositions", 3, 5, 22, 6); box("Customer Relationships", 3, 7, 12, 8); box("Channels", 13, 7, 22, 8)
    box("Customer Segments", 3, 9, 22, 10); box("Cost Structure", 23, 1, 32, 5); box("Revenue Streams", 23, 6, 32, 10)
    for c in range(1, 11): ws.column_dimensions[L(c)].width = 17
book("03_MoSCoW_and_Business_Model_Canvas.xlsx", canvas)

# --- 04 RACI + stakeholders -----------------------------------------------
def raci(wb):
    for row in RACI: assert row.count("A") == 1 and "R" in row, f"RACI row needs exactly one A and at least one R: {row[0]}"
    sheet(wb, "RACI", ["Deliverable / activity"] + RACI_PEOPLE, RACI, [36] + [15] * len(RACI_PEOPLE), colour_cols=range(1, 9))
    ws = wb["RACI"]; ws.append([]); ws.append(["R = Responsible (does the work)   A = Accountable (one per row, signs off)   C = Consulted (two-way)   I = Informed (one-way)"])
    sheet(wb, "Stakeholder Register", ["Stakeholder", "Role / organisation", "Type", "Interest", "Influence", "Motivation (what they want)", "Engagement strategy"],
          STAKEHOLDERS, [26, 34, 10, 10, 10, 50, 50], colour_cols=(3, 4))
    ws = wb.create_sheet("Power-Interest Grid")
    ws["A1"] = "Power / interest grid"; ws["A1"].font = Font(bold=True, size=14)
    q = lambda inf, intr: [s[0] for s in STAKEHOLDERS if (s[4] == "High") == inf and (s[3] == "High") == intr]
    grid(ws, 3, 1, 10, 3, "Keep satisfied (high influence, lower interest)", q(True, False), FILL["Medium"])
    grid(ws, 3, 4, 10, 6, "Manage closely (high influence, high interest)", q(True, True), FILL["High"])
    grid(ws, 11, 1, 18, 3, "Monitor (lower influence, lower interest)", q(False, False), FILL["I"])
    grid(ws, 11, 4, 18, 6, "Keep informed (lower influence, high interest)", q(False, True), FILL["Low"])
    for c in range(1, 7): ws.column_dimensions[L(c)].width = 20
book("04_RACI_and_Stakeholder_Register.xlsx", raci)

# --- 05 Risk register ------------------------------------------------------
def risks(wb):
    rows = [(a, b, c, p, i, rating(p, i), ap, plan, own, trig) for a, b, c, p, i, ap, plan, own, trig in RISKS]
    sheet(wb, "Risk Register", ["Identification Number", "Risk Description", "Risk Category", "Probability", "Impact", "Rating", "Approach", "Action Plan", "Responsible Person", "Trigger / early warning"],
          rows, [10, 48, 22, 12, 10, 10, 11, 62, 12, 36], colour_cols=(3, 4, 5))
    ws = wb.create_sheet("Matrix"); ws["A1"] = "Probability x impact"; ws["A1"].font = Font(bold=True, size=14)
    ws.append(["Probability \\ Impact", "Low", "Medium", "High"])
    for p in ["High", "Medium", "Low"]:
        ws.append([p] + [", ".join(r[0] for r in RISKS if r[3] == p and r[4] == i) for i in ["Low", "Medium", "High"]])
        for j, i in enumerate(["Low", "Medium", "High"], 2): ws.cell(ws.max_row, j).fill = FILL[rating(p, i)]
    for c in range(1, 5): ws.column_dimensions[L(c)].width = 24
book("05_Risk_Register.xlsx", risks)

# --- 06 Schedule -----------------------------------------------------------
def sched(wb):
    weeks = ["Jan 11", "Jan 18", "Jan 25", "Feb 1", "Feb 8", "Feb 15", "Feb 22", "Mar 1", "Mar 8", "Mar 15"]
    ws = sheet(wb, "Gantt", ["Task", "Owner", "Start wk", "End wk"] + [f"W{i + 1}\n{w}" for i, w in enumerate(weeks)], [], [44, 16, 8, 8] + [8] * 10)
    ws.insert_rows(1); ws["A1"] = f"{PROJECT}: schedule, {START} to {END} (5 two-week sprints)"; ws["A1"].font = Font(bold=True, size=14)
    for s in SPRINTS:
        c = ws.cell(3, 5 + (s[0] - 1) * 2, f"Sprint {s[0]}"); ws.merge_cells(start_row=3, start_column=c.column, end_row=3, end_column=c.column + 1)
        c.fill = HEAD; c.font = Font(bold=True, color=GOLD); c.alignment = Alignment(horizontal="center")
    bar, mile = PatternFill("solid", fgColor="7A9CC6"), PatternFill("solid", fgColor="B5533C")
    for t, o, a, b, m in GANTT:
        ws.append([("◆ " if m else "") + t, o, a, b])
        for w in range(a, b + 1): ws.cell(ws.max_row, 4 + w).fill = mile if m else bar
        if m: ws.cell(ws.max_row, 1).font = Font(bold=True)
    ws.append([]); ws.append(["Blue = task   Red ◆ = milestone"]); ws.freeze_panes = "E4"
    sheet(wb, "Sprint Goals", ["Sprint", "Dates (2027)", "Theme", "Sprint goal", "Requirements"], SPRINTS, [8, 18, 22, 80, 20])
book("06_Schedule_Gantt.xlsx", sched)

# --- 01 Charter (same section numbering as the course template) -------------
d = Document(); d.styles["Normal"].font.size = Pt(11)
d.add_heading("Project Charter", 0)
def sec(title, *paras, bullets=()):
    d.add_heading(title, 2)
    for p in paras: d.add_paragraph(p)
    for b in bullets: d.add_paragraph(b, style="List Bullet")
musts = [r for r in REQS if r[3] == "Must"]
sec("1.0 Project Identification")
t = d.add_table(rows=0, cols=2); t.style = "Light Grid Accent 1"
for k, v in [("Project Name", PROJECT), ("Description", TAGLINE + ". Players browse every pathway and Sequence the mod implements, search all abilities at once, compare pathways and track their own advancement, from a phone or second monitor while they play."),
             ("Sponsor", SPONSOR), ("Project Manager", PM), ("Team size / duration", f"4 people, 10 weeks ({START} to {END})"), ("Charter Date", "December 16, 2026")]:
    c = t.add_row().cells; c[0].text = k; c[1].text = v
sec("1.1 Project Background",
    "LOTMCraft is a community Minecraft mod based on the web novel Lord of the Mysteries. Players become Beyonders by drinking potions and advance along a pathway from Sequence 9 to Sequence 0, unlocking new abilities at each step. The mod currently documents 11 pathways with roughly 500 abilities and passives.",
    "That information lives on a community wiki with one long page per pathway, and in the heads of experienced players. There is no way to search across pathways, the pages are awkward on a phone, and the mod's Discord fields the same questions repeatedly (\"what does this ability do?\", \"which pathway gets flight?\", \"what do I unlock next?\"). The mod's lead developer wants accurate public documentation without taking time away from development.",
    "This project started the term as a charter to implement the Abyss pathway inside the mod. That idea was reshaped for the capstone: a Minecraft mod cannot be published as a web application, takes about ten months rather than ten weeks, and offers little for teammates who do not know the mod. The Codex keeps the same community and sponsor, but is a web product a four-person team can ship in one term.")
sec("2.0 Project Scope", "Build and publish a responsive web application that:", bullets=[f"{r[1]}: {r[2]}" for r in REQS if r[3] in ("Must", "Should")])
d.add_paragraph("The project is done when every Must requirement meets its acceptance criterion, the site is live at a public URL, at least five real players have used the beta, and the repository and import process are handed over to the mod team.")
sec("2.1 The scope of the project DOES NOT include:", bullets=[f"{r[1]}: {r[5].replace('Deferred: ', '')}" for r in REQS if r[3] == "Won't"] + ["Any change to the LOTMCraft mod itself.", "Paid hosting, advertising or any form of monetisation."])
sec("3.0 Key Project Deliverables", bullets=["Public web application (GitHub Pages) with continuous deployment.", "Data importer that rebuilds the site data from the mod wiki in one command, with validation.",
    "Source code in a public GitHub repository with README and contribution notes.", "Test evidence: automated checks, accessibility audit, and a usability test summary from the player beta.",
    "Planning artifacts: requirements, MoSCoW, business model canvas, RACI, stakeholder register, risk register, schedule and PRD.", "Handover guide for the mod team and a final presentation."])
sec("4.0 Project Milestone Dates")
t = d.add_table(rows=1, cols=2); t.style = "Light Grid Accent 1"; t.rows[0].cells[0].text = "Date due"; t.rows[0].cells[1].text = "Event / milestone"
for when, what in [("January 15, 2027", "Proposal accepted by capstone instructor; repository and public URL live"), ("January 22, 2027", "Sprint 1 review: catalogue and Sequence pages from imported data"),
                   ("February 5, 2027", "Sprint 2 review: MVP complete (search, stats, mobile layout)"), ("February 19, 2027", "Sprint 3 review: progress tracker and compare; public beta shared in Discord"),
                   ("March 5, 2027", "Sprint 4 review: recipes, version selector, accessibility audit, usability test"), ("March 19, 2027", "Final release, handover and presentation")]:
    c = t.add_row().cells; c[0].text = when; c[1].text = what
sec("5.0 Project Assumptions", "We assume the following to be true:", bullets=["The capstone instructor accepts the proposal in week 1 and the course runs about ten weeks from January 11, 2027 (dates to be confirmed).",
    "Three teammates join, and each of the four members has about eight hours a week.", "The mod wiki stays public and its page structure stays roughly as it is today.",
    "The sponsor remains available for a short demo every two weeks.", "A static site on a free hosting tier is enough; no server or database is needed for the Must and Should features.",
    "Teammates do not need to know the novel or the mod; a one-hour onboarding and a glossary are sufficient."])
sec("6.0 Project Constraints", "The project is limited by the following constraints:", bullets=["Fixed duration of ten weeks and a fixed team of three to four students.", "No budget: free tools and hosting only.",
    "The content is fan material based on someone else's intellectual property, so the site must stay non-commercial, clearly unofficial and limited to mod content.",
    "Data accuracy depends on a volunteer-edited wiki and a mod that is still changing.", "Must meet the capstone course's technical and documentation requirements, which are confirmed only at the start of next term.",
    "Only one team member starts with domain knowledge."])
sec("7.0 Critical Success Factors", bullets=[f"All {len(musts)} Must requirements pass their acceptance criteria by February 19, 2027 and the site is live by March 19, 2027.",
    "Every pathway in the current mod release is present, and a spot-check of 30 abilities against the wiki finds no errors.", "A player can find a named ability in under 10 seconds on a phone (measured in the usability test with at least five players).",
    "The data can be refreshed for a new mod release in under one hour by someone other than the original author.", "The sponsor agrees to pin the link in the mod's Discord.", "Accessibility audit shows no critical issues."])
ext = [s for s in STAKEHOLDERS if s[2] == "External"]; inte = [s for s in STAKEHOLDERS if s[2] == "Internal"]
sec("8.0 Project Stakeholders", "External:", bullets=[f"{s[0]} ({s[1]}): {s[5]}" for s in ext])
d.add_paragraph("Internal:")
for s in inte: d.add_paragraph(f"{s[0]} ({s[1]}): {s[5]}", style="List Bullet")
sec("8.1 Sponsor", f"{SPONSOR}. Acts as product owner: confirms the data is accurate, approves scope changes and decides whether the site is promoted to players.")
sec("8.2 Internal Steering Committee", "The capstone instructor, who accepts the proposal, reviews each sprint and can remove course-level blockers.")
sec("8.3 External Steering Committee", "The LOTMCraft mod team (sponsor and helpers) and a community wiki editor, consulted when the source data is unclear or wrong.")
sec("8.4 Project Team", bullets=[f"{n}: {r}" for n, r in TEAM])
sec("9.0 Signoff", "Authorization to proceed.", f"Program Sponsor: {SPONSOR}", "", "Signature: ___________________________   Date: _______________________")
d.save(os.path.join(OUT, "01_Project_Charter.docx"))

# --- 07 PRD ----------------------------------------------------------------
def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows])
top = sorted(RISKS, key=lambda r: -SCORE[r[3]] * SCORE[r[4]])[:3]
prd = f"""# {PROJECT}: Product Requirements Document

Version 0.1, December 16, 2026. Owner: {PM}. Sponsor: {SPONSOR}.

## 1. Summary
{TAGLINE}. It turns the mod's long wiki pages into a fast, searchable, phone-friendly reference with personal progress tracking.

## 2. Problem
LOTMCraft has 11 pathways and about 500 abilities, documented one long wiki page per pathway. Players cannot search across pathways, the wiki is slow to use beside the game, and the same questions are asked in Discord every day. The mod team has no time to maintain better documentation by hand.

## 3. Users and goals
{table(["User", "Goal", "Success looks like"], [
 ("New player", "Choose a first pathway", "Understands what each pathway plays like in a few minutes"),
 ("Active player", "Look up an ability mid-game; see what the next Sequence unlocks", "Answer found in under 10 seconds on a phone"),
 ("PvP / theory player", "Compare pathways", "Two pathways side by side, Sequence by Sequence"),
 ("Mod team and helpers", "Stop answering the same questions", "Can reply with a link"),
])}

## 4. Goals and non-goals
Goals: accurate and current mod reference; zero cost to run; refreshable in under an hour per mod release; usable without an account.

Non-goals (this release): {"; ".join(r[1].lower() for r in REQS if r[3] == "Won't")}.

## 5. Requirements
{table(["ID", "Feature", "Priority", "Sprint", "Acceptance criterion"], [(r[0], r[1], r[3], r[4] or "-", r[5]) for r in REQS if r[3] != "Won't"])}

## 6. Key user flows
1. **Look up**: open site, type part of an ability name or effect, read the result with its pathway and Sequence, tap through to the pathway.
2. **Plan**: open a pathway, set "My progress" to the current Sequence, see unlocked abilities and what the next Sequences add.
3. **Compare**: choose two pathways, read the Sequence-by-Sequence table.
4. **Refresh data (maintainer)**: run the importer against the wiki export, review the summary, merge; the site redeploys itself.

## 7. Technical approach
- Static single-page site (HTML, CSS, JavaScript), no back end; hosted on GitHub Pages and deployed by GitHub Actions.
- `tools/build_data.py` parses the mod wiki markdown into one JSON data file and fails if a pathway comes out empty.
- Progress is stored in the browser's local storage; no personal data leaves the device.
- Capstone build: migrate the prototype to a component framework with TypeScript and automated tests, keeping the same data contract. The framework is chosen with the capstone instructor in week 1.

## 8. Data model
`Pathway {{ name, source, main[], spirituality{{sequence: value}}, sequences[] }}`; `Sequence {{ n, name, passives[], abilities[] }}`; `Ability {{ name, desc, notes[] }}`.

## 9. Non-functional requirements
- Loads in under 2 seconds on a mid-range phone; total page weight under 500 KB.
- WCAG 2.1 AA: keyboard operable, visible focus, sufficient contrast.
- Every page shows the mod version and import date, the wiki attribution (CC BY-SA) and an "unofficial fan project" notice.

## 10. Success metrics
- All Must requirements accepted by February 19, 2027.
- At least five players complete the usability test; median time to find a named ability under 10 seconds.
- Link pinned in the mod's Discord; 200 visits in the first month after release.

## 11. Top risks
{table(["ID", "Risk", "Response"], [(r[0], r[1], r[6]) for r in top])}

## 12. Release plan
{table(["Sprint", "Dates (2027)", "Goal"], [(s[0], s[1], s[3]) for s in SPRINTS])}

## 13. Prototype status
The vibe-coded prototype in `app/` already covers: {", ".join(r[1].lower() for r in REQS if r[6] == "Yes")}. Not yet built: public deployment with CI, recipes, version selector and the remaining Should and Could items.

## 14. Open questions
- Which framework and testing tools does the capstone course require?
- Will the mod team expose ability data directly from the mod source, so the wiki is no longer the only input?
- Does the sponsor want the site under the mod's own domain?
"""
open(os.path.join(OUT, "07_PRD.md"), "w", encoding="utf8").write(prd)
print("\n".join(sorted(os.listdir(OUT))))
