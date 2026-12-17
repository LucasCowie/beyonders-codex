"""Single source of truth for the planning artifacts, so the xlsx files, PRD and slides cannot disagree."""
PROJECT = "Beyonder's Codex"
TAGLINE = "A searchable web companion for the LOTMCraft (Lord of the Mysteries) Minecraft mod"
PM = "Lucas Cowie"
SPONSOR = "SwimmingTuna (LOTMCraft lead developer)"
START, END = "January 11, 2027", "March 19, 2027"
TEAM = [("Lucas Cowie", "Project manager / technical lead"), ("Developer A (TBD)", "Front-end developer"),
        ("Developer B (TBD)", "Data and pipeline developer"), ("Developer C (TBD)", "QA, UX and content")]

# id, feature, description, MoSCoW, sprint, acceptance criterion, in prototype?
REQS = [
 ("F01", "Pathway catalogue", "List every pathway implemented in the mod with its main ability themes.", "Must", 1, "All pathways in the current mod release appear and open in one click.", "Yes"),
 ("F02", "Sequence detail", "Show Sequence 9 to 0 for a pathway: name, passives, abilities and notes.", "Must", 1, "Every documented ability of a pathway is shown under the right Sequence.", "Yes"),
 ("F03", "Data importer", "Script that converts the mod wiki / mod data into the JSON the site reads.", "Must", 1, "One command rebuilds the data; the build fails loudly if a pathway parses empty.", "Yes"),
 ("F04", "Global ability search", "Search all abilities across all pathways by name or description.", "Must", 2, "Typing 'lightning' returns matching abilities with pathway and Sequence in under 1 second.", "Yes"),
 ("F05", "Spirituality stats", "Show the spirituality pool and regeneration for each Sequence.", "Must", 2, "Values match the mod wiki for every Sequence that documents them.", "Yes"),
 ("F06", "Mobile-friendly layout", "Usable on a phone held next to the game.", "Must", 2, "No horizontal scrolling at 375 px width; all controls reachable.", "Yes"),
 ("F07", "Public deployment with CI", "Site auto-publishes from the main branch on GitHub.", "Must", 1, "A merged pull request is live at the public URL within 5 minutes.", "No"),
 ("F08", "Progress tracker", "Players mark their pathway and current Sequence; saved in the browser.", "Must", 3, "Progress survives a page reload and shows unlocked vs locked abilities.", "Yes"),
 ("F09", "Pathway compare", "Side-by-side table of two pathways by Sequence.", "Should", 3, "Any two pathways can be compared across all ten Sequences.", "Yes"),
 ("F10", "Shareable deep links", "Each pathway (later each ability) has its own URL.", "Should", 3, "Pasting a link in Discord opens the same pathway.", "Partial"),
 ("F11", "Potion recipe lookup", "Ingredients and recipe drop chances per Sequence potion.", "Should", 4, "Recipes for the Path to Divinity modpack are listed with their version.", "No"),
 ("F12", "Mod version selector", "Switch the data between mod releases; show what changed.", "Should", 4, "At least the two most recent releases are selectable.", "No"),
 ("F13", "Accessibility (WCAG 2.1 AA)", "Keyboard navigation, contrast and screen-reader labels.", "Should", 4, "Automated audit passes with no critical issues; full keyboard walkthrough works.", "Partial"),
 ("F14", "Mobs, rituals and sealed artifacts", "Reference pages for the non-pathway content in the mod wiki.", "Should", 4, "Each wiki category has a browsable, searchable section.", "No"),
 ("F15", "Build planner", "Pick abilities into an ability-wheel loadout and share it.", "Could", 5, "A loadout can be saved and shared as a link.", "No"),
 ("F16", "Discord bot lookup", "A /codex command in the community Discord bot that links to an ability.", "Could", 5, "The command returns the ability summary and a link.", "No"),
 ("F17", "Light theme", "Optional light colour theme.", "Could", 5, "Theme choice is remembered.", "No"),
 ("F18", "Community tier list", "Players vote on pathway strength per Sequence.", "Could", 5, "Votes are limited to one per browser and shown as an aggregate.", "No"),
 ("F19", "Accounts and cloud sync", "Log in to sync progress across devices.", "Won't", None, "Deferred: adds a back end, auth and privacy obligations.", "No"),
 ("F20", "In-game overlay", "Show Codex pages inside Minecraft through a mod.", "Won't", None, "Deferred: belongs to the mod team's own menu work.", "No"),
 ("F21", "Live server status", "Online players and server health.", "Won't", None, "Deferred: separate dashboard project already exists.", "No"),
 ("F22", "Novel lore encyclopaedia", "Canon lore beyond what the mod implements.", "Won't", None, "Deferred: spoiler and copyright risk, and the canon wiki already covers it.", "No"),
 ("F23", "Native mobile app", "App-store Android or iOS app.", "Won't", None, "Deferred: the responsive site covers the need.", "No"),
 ("F24", "User comments and guides", "Player-written guides with moderation.", "Won't", None, "Deferred: moderation load is too high for a four-person, ten-week team.", "No"),
]

# name, role/organisation, type, interest, influence, motivation, engagement strategy
STAKEHOLDERS = [
 ("Lucas Cowie", "Project manager / technical lead", "Internal", "High", "High", "Deliver a working capstone that the mod community actually uses.", "Runs sprint planning and reviews; owns the backlog."),
 ("Developers A, B, C", "Project team", "Internal", "High", "High", "Pass the course with portfolio-quality work; learn a modern web stack.", "Daily stand-up notes, sprint ceremonies, shared board."),
 ("SwimmingTuna", "Sponsor; LOTMCraft lead developer", "External", "High", "High", "Fewer repeated questions in Discord; accurate public documentation of the mod.", "Sprint review demo every two weeks; approves scope changes."),
 ("Capstone instructor", "NSCC, next-term course owner", "External", "Medium", "High", "Project meets course outcomes and is achievable in ten weeks.", "Proposal sign-off in week 1; sprint reviews and check-ins."),
 ("Project management instructor", "NSCC, this course", "External", "Medium", "Medium", "Planning artifacts are complete and consistent.", "Final presentation and artifact submission."),
 ("LOTMCraft players", "End users (Discord and modpack community)", "External", "High", "Low", "Find what an ability does, quickly, on a phone, without digging through a wiki.", "Beta link in Discord after Sprint 3; feedback form."),
 ("Community wiki editors", "Maintain the mod wiki the data comes from", "External", "Medium", "Medium", "Their work is credited and not made redundant.", "Attribution on every page; report data errors back to the wiki."),
 ("Path to Divinity modpack maintainers", "Modpack that most players use", "External", "Medium", "Low", "Recipes shown match their modpack version.", "Ask for recipe data once in Sprint 3; inform on release."),
 ("Server owners", "Run public LOTMCraft servers", "External", "Medium", "Low", "A link they can give new players.", "Announce public release; keep informed."),
 ("Novel author and publisher", "Rights holders of Lord of the Mysteries", "External", "Low", "High", "Their IP is not sold or misrepresented.", "Monitor only: non-commercial, clearly unofficial, no novel text."),
]

RACI_PEOPLE = ["Lucas (PM)", "Dev A (Front end)", "Dev B (Data)", "Dev C (QA/UX)", "Sponsor", "Capstone instructor", "Wiki editors", "Players"]
RACI = [
 ("Project charter and proposal",      "R", "C", "C", "C", "C", "A", "I", "I"),
 ("Requirements and backlog",          "A", "C", "C", "R", "C", "I", "I", "C"),
 ("Data importer and schema",          "A", "C", "R", "C", "C", "I", "C", "I"),
 ("UI design and component library",   "A", "R", "I", "C", "C", "I", "I", "C"),
 ("Pathway, search and compare pages", "A", "R", "C", "C", "I", "I", "I", "I"),
 ("Progress tracker",                  "A", "R", "C", "C", "I", "I", "I", "C"),
 ("Recipes and extra reference data",  "A", "C", "R", "C", "C", "I", "C", "I"),
 ("CI/CD and hosting",                 "A", "R", "C", "I", "I", "I", "I", "I"),
 ("Testing and accessibility audit",   "A", "C", "C", "R", "I", "I", "I", "C"),
 ("Community beta and feedback",       "A", "I", "I", "R", "C", "I", "I", "C"),
 ("Scope change approval",             "R", "C", "C", "C", "A", "C", "I", "I"),
 ("Final presentation and handover",   "R", "C", "C", "C", "I", "A", "I", "I"),
]
# The person doing the work is not always accountable; these rows put accountability outside the PM on purpose.

# id, description, category, probability, impact, approach, action plan, owner, trigger
RISKS = [
 ("R001", "The mod updates during the project and the Codex shows outdated or wrong ability text.", "External - Data", "High", "High", "Mitigate", "Automate the import so a refresh is one command; show the mod version and import date on every page; re-import at each sprint review.", "Dev B", "A new LOTMCraft release or wiki edit burst."),
 ("R002", "Community and sponsor requests push work beyond the ten weeks (scope creep).", "Internal - Scope", "High", "Medium", "Avoid", "Freeze Must and Should items after Sprint 1; new ideas go to a post-release backlog; the sponsor approves any swap.", "Lucas", "More than two unplanned items requested in a sprint."),
 ("R003", "A rights holder or the wiki host objects to the use of names or wiki text.", "External - Legal", "Low", "High", "Mitigate", "Stay non-commercial and clearly unofficial; credit the wiki under CC BY-SA; use only mod content, no novel text; keep data separable so it can be removed quickly.", "Lucas", "Any takedown or licence complaint."),
 ("R004", "The capstone instructor does not accept the proposal or asks for major changes.", "External - Stakeholder", "Medium", "High", "Mitigate", "Present the charter and prototype in week 1; map features to course outcomes; keep a fallback scope with a back end (accounts) if more technical depth is required.", "Lucas", "Proposal feedback in week 1."),
 ("R005", "Wiki pages are inconsistent, so the importer drops or mislabels abilities.", "Technical - Data", "High", "Medium", "Mitigate", "Validation step that fails the build on empty pathways; manual spot-check list per pathway; fix the wiki at source where possible.", "Dev B", "Importer warnings or a tester finds a missing ability."),
 ("R006", "Only Lucas knows the mod, so the team is blocked when he is unavailable.", "Internal - Resource", "Medium", "High", "Mitigate", "Onboarding session and glossary in week 1; pair on data work; decisions written in the repository.", "Lucas", "A teammate waits more than a day for a domain answer."),
 ("R007", "A team member drops the course or cannot contribute for a sprint.", "Internal - Resource", "Medium", "Medium", "Accept", "Could items are the buffer; cross-train so each area has two people; re-plan at the next sprint planning.", "Lucas", "A missed stand-up two days running."),
 ("R008", "Players do not adopt the site and keep asking in Discord.", "Stakeholder - Adoption", "Medium", "Medium", "Mitigate", "Beta with real players after Sprint 3; ask the sponsor to pin the link and link it from the mod page; measure visits and search use.", "Dev C", "Fewer than 50 visits in the first beta week."),
 ("R009", "Free hosting limits or a broken deploy block the final demo.", "Technical - Infrastructure", "Low", "High", "Mitigate", "Static site with no back end; deploy from Sprint 1; keep a tagged known-good build and an offline copy for the presentation.", "Dev A", "A failed deploy in the final week."),
 ("R010", "The site reveals story spoilers or unreleased mod content.", "Stakeholder - Quality", "Low", "Medium", "Avoid", "Import only released, documented mod content; sponsor reviews new sections before they go public.", "Dev C", "Sponsor or player complaint."),
]
SCORE = {"Low": 1, "Medium": 2, "High": 3}
def rating(p, i): return {1: "Low", 2: "Low", 3: "Medium", 4: "Medium", 6: "High", 9: "Critical"}[SCORE[p] * SCORE[i]]

SPRINTS = [
 (1, "Jan 11 - Jan 22", "Foundations", "Repository, CI and public URL live; importer produces data; pathway catalogue and Sequence pages work.", "F01 F02 F03 F07"),
 (2, "Jan 25 - Feb 5", "Core reference", "Search, spirituality stats and a phone-friendly layout: the site is already more useful than asking in Discord.", "F04 F05 F06"),
 (3, "Feb 8 - Feb 19", "Personal and shareable", "Progress tracker, compare and deep links; first beta link shared with players.", "F08 F09 F10"),
 (4, "Feb 22 - Mar 5", "Depth and quality", "Recipes, version selector, extra reference sections, accessibility audit, usability test with players.", "F11 F12 F13 F14"),
 (5, "Mar 8 - Mar 19", "Harden and hand over", "Fix beta feedback, Could items if time allows, documentation, handover to the mod team, final presentation.", "F15-F18 (buffer)"),
]
# task, owner, start week, end week (1-10), is milestone
GANTT = [
 ("Proposal sign-off with capstone instructor", "Lucas", 1, 1, True),
 ("Team onboarding and LOTM glossary", "Lucas", 1, 1, False),
 ("Repository, CI and hosting", "Lucas / Dev A", 1, 2, False),
 ("Data importer and schema", "Dev B", 1, 3, False),
 ("UI design and components", "Dev A / Dev C", 1, 3, False),
 ("Pathway catalogue and Sequence pages", "Dev A", 2, 3, False),
 ("Search and spirituality stats", "Dev A / Dev B", 3, 4, False),
 ("Mobile layout", "Dev A", 4, 4, False),
 ("MVP complete (all Must reference features)", "Team", 4, 4, True),
 ("Progress tracker", "Dev A", 5, 6, False),
 ("Compare and deep links", "Dev B", 5, 6, False),
 ("Public beta released to Discord", "Dev C", 6, 6, True),
 ("Recipes and extra reference data", "Dev B", 7, 8, False),
 ("Mod version selector", "Dev A", 7, 8, False),
 ("Accessibility audit and usability tests", "Dev C", 7, 8, False),
 ("Beta feedback fixes and Could items", "Team", 9, 10, False),
 ("Documentation and handover", "Lucas / Dev C", 9, 10, False),
 ("Final release and presentation", "Team", 10, 10, True),
]

BMC = {
 "Key Partners": ["LOTMCraft mod team (sponsor, source of truth)", "Community wiki editors", "Path to Divinity modpack maintainers", "NSCC (instructors, course time)", "GitHub (free hosting and CI)"],
 "Key Activities": ["Import and validate mod data", "Build and test the web app", "Re-sync on each mod release", "Collect and act on player feedback"],
 "Key Resources": ["Four-person student team", "Mod wiki and mod source access", "Lucas's knowledge of the mod", "GitHub repository, Pages and Actions"],
 "Value Propositions": ["Find any ability in seconds, on a phone, beside the game", "One accurate, versioned reference instead of scattered wiki pages and Discord answers", "Plan a pathway: see what each Sequence unlocks and compare pathways", "For the mod team: fewer repeated support questions"],
 "Customer Relationships": ["Self-service site, no account needed", "Feedback through Discord and GitHub issues", "Sponsor demo every sprint"],
 "Channels": ["Pinned link in the mod's Discord", "Link on the mod and modpack download pages", "Community wiki cross-links", "Shared deep links between players"],
 "Customer Segments": ["New players choosing a first pathway", "Experienced players planning advancement or PvP", "Server owners and modpack makers onboarding players", "The mod's developers and helpers answering questions"],
 "Cost Structure": ["Hosting: $0 (static site on a free tier)", "Optional domain: about $15 per year", "Team time: 4 people x 10 weeks, about 8 hours a week each", "Ongoing: about 1 hour per mod release to re-import"],
 "Revenue Streams": ["None: free, non-commercial fan project", "Return is measured in adoption (visits, searches) and fewer support questions", "Portfolio and course credit for the team"],
}
