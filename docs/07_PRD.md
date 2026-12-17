# Beyonder's Codex: Product Requirements Document

Version 0.1, December 16, 2026. Owner: Lucas Cowie. Sponsor: SwimmingTuna (LOTMCraft lead developer).

## 1. Summary
A searchable web companion for the LOTMCraft (Lord of the Mysteries) Minecraft mod. It turns the mod's long wiki pages into a fast, searchable, phone-friendly reference with personal progress tracking.

## 2. Problem
LOTMCraft has 11 pathways and about 500 abilities, documented one long wiki page per pathway. Players cannot search across pathways, the wiki is slow to use beside the game, and the same questions are asked in Discord every day. The mod team has no time to maintain better documentation by hand.

## 3. Users and goals
| User | Goal | Success looks like |
|---|---|---|
| New player | Choose a first pathway | Understands what each pathway plays like in a few minutes |
| Active player | Look up an ability mid-game; see what the next Sequence unlocks | Answer found in under 10 seconds on a phone |
| PvP / theory player | Compare pathways | Two pathways side by side, Sequence by Sequence |
| Mod team and helpers | Stop answering the same questions | Can reply with a link |

## 4. Goals and non-goals
Goals: accurate and current mod reference; zero cost to run; refreshable in under an hour per mod release; usable without an account.

Non-goals (this release): accounts and cloud sync; in-game overlay; live server status; novel lore encyclopaedia; native mobile app; user comments and guides.

## 5. Requirements
| ID | Feature | Priority | Sprint | Acceptance criterion |
|---|---|---|---|---|
| F01 | Pathway catalogue | Must | 1 | All pathways in the current mod release appear and open in one click. |
| F02 | Sequence detail | Must | 1 | Every documented ability of a pathway is shown under the right Sequence. |
| F03 | Data importer | Must | 1 | One command rebuilds the data; the build fails loudly if a pathway parses empty. |
| F04 | Global ability search | Must | 2 | Typing 'lightning' returns matching abilities with pathway and Sequence in under 1 second. |
| F05 | Spirituality stats | Must | 2 | Values match the mod wiki for every Sequence that documents them. |
| F06 | Mobile-friendly layout | Must | 2 | No horizontal scrolling at 375 px width; all controls reachable. |
| F07 | Public deployment with CI | Must | 1 | A merged pull request is live at the public URL within 5 minutes. |
| F08 | Progress tracker | Must | 3 | Progress survives a page reload and shows unlocked vs locked abilities. |
| F09 | Pathway compare | Should | 3 | Any two pathways can be compared across all ten Sequences. |
| F10 | Shareable deep links | Should | 3 | Pasting a link in Discord opens the same pathway. |
| F11 | Potion recipe lookup | Should | 4 | Recipes for the Path to Divinity modpack are listed with their version. |
| F12 | Mod version selector | Should | 4 | At least the two most recent releases are selectable. |
| F13 | Accessibility (WCAG 2.1 AA) | Should | 4 | Automated audit passes with no critical issues; full keyboard walkthrough works. |
| F14 | Mobs, rituals and sealed artifacts | Should | 4 | Each wiki category has a browsable, searchable section. |
| F15 | Build planner | Could | 5 | A loadout can be saved and shared as a link. |
| F16 | Discord bot lookup | Could | 5 | The command returns the ability summary and a link. |
| F17 | Light theme | Could | 5 | Theme choice is remembered. |
| F18 | Community tier list | Could | 5 | Votes are limited to one per browser and shown as an aggregate. |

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
`Pathway { name, source, main[], spirituality{sequence: value}, sequences[] }`; `Sequence { n, name, passives[], abilities[] }`; `Ability { name, desc, notes[] }`.

## 9. Non-functional requirements
- Loads in under 2 seconds on a mid-range phone; total page weight under 500 KB.
- WCAG 2.1 AA: keyboard operable, visible focus, sufficient contrast.
- Every page shows the mod version and import date, the wiki attribution (CC BY-SA) and an "unofficial fan project" notice.

## 10. Success metrics
- All Must requirements accepted by February 19, 2027.
- At least five players complete the usability test; median time to find a named ability under 10 seconds.
- Link pinned in the mod's Discord; 200 visits in the first month after release.

## 11. Top risks
| ID | Risk | Response |
|---|---|---|
| R001 | The mod updates during the project and the Codex shows outdated or wrong ability text. | Automate the import so a refresh is one command; show the mod version and import date on every page; re-import at each sprint review. |
| R002 | Community and sponsor requests push work beyond the ten weeks (scope creep). | Freeze Must and Should items after Sprint 1; new ideas go to a post-release backlog; the sponsor approves any swap. |
| R004 | The capstone instructor does not accept the proposal or asks for major changes. | Present the charter and prototype in week 1; map features to course outcomes; keep a fallback scope with a back end (accounts) if more technical depth is required. |

## 12. Release plan
| Sprint | Dates (2027) | Goal |
|---|---|---|
| 1 | Jan 11 - Jan 22 | Repository, CI and public URL live; importer produces data; pathway catalogue and Sequence pages work. |
| 2 | Jan 25 - Feb 5 | Search, spirituality stats and a phone-friendly layout: the site is already more useful than asking in Discord. |
| 3 | Feb 8 - Feb 19 | Progress tracker, compare and deep links; first beta link shared with players. |
| 4 | Feb 22 - Mar 5 | Recipes, version selector, extra reference sections, accessibility audit, usability test with players. |
| 5 | Mar 8 - Mar 19 | Fix beta feedback, Could items if time allows, documentation, handover to the mod team, final presentation. |

## 13. Prototype status
The vibe-coded prototype in `app/` already covers: pathway catalogue, sequence detail, data importer, global ability search, spirituality stats, mobile-friendly layout, progress tracker, pathway compare. Not yet built: public deployment with CI, recipes, version selector and the remaining Should and Could items.

## 14. Open questions
- Which framework and testing tools does the capstone course require?
- Will the mod team expose ability data directly from the mod source, so the wiki is no longer the only input?
- Does the sponsor want the site under the mod's own domain?
