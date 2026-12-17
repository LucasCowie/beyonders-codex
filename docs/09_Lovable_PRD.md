# Beyonder's Codex: Lovable PRD

Owner: Lucas Cowie. Version 1.0, December 2026. Source documents: project charter, requirements list, MoSCoW, business model canvas, risk register.

**How to use this document.** Paste sections 1 to 8 into the project's Knowledge (or the first message in Chat/Plan mode) so every later prompt has the context. Upload `codex-data.json` with the first build prompt. Then send the prompts in section 9 one at a time, checking the preview after each before sending the next.

---

## 1. Product in one paragraph
Beyonder's Codex is a free, unofficial web companion for LOTMCraft, a Minecraft mod based on the novel Lord of the Mysteries. In the mod, players pick a "pathway" and advance from Sequence 9 (weakest) to Sequence 0 (strongest), unlocking abilities at each Sequence. The Codex lets a player look up any ability in seconds on a phone beside the game, see what each Sequence unlocks, compare two pathways and track their own progress.

## 2. Problem
The mod has 11 pathways and about 500 abilities, documented as one long wiki page per pathway. There is no search across pathways, the wiki is slow on a phone, and the mod's Discord answers the same questions every day.

## 3. Users
| User | Needs | Success |
|---|---|---|
| New player | Choose a first pathway | Understands how each pathway plays within a few minutes |
| Active player | Look up an ability mid-game; see what comes next | Finds a named ability in under 10 seconds on a phone |
| Planner / PvP player | Compare pathways | Sees two pathways side by side, Sequence by Sequence |
| Mod team and helpers | Stop repeating answers | Can reply to a question with a link |

## 4. Scope (MoSCoW)
**Must have (build these):**
1. Pathway catalogue: a card for every pathway with its name and main ability themes.
2. Pathway page: Sequences 9 down to 0, each with its name, spirituality value, passives and abilities, including sub-notes.
3. Global search: one search box that matches ability name, description and notes across all pathways; each result shows pathway and Sequence and links to it.
4. Progress tracker: on a pathway page the user picks their current Sequence. Sequences they have not reached are dimmed and a count of unlocked abilities is shown. Saved in the browser.
5. Phone-first responsive layout.

**Should have (build after the Must items work):**
6. Compare page: choose two pathways, see a table with one row per Sequence.
7. Shareable URLs for every pathway and every ability.
8. Keyboard accessible, visible focus, WCAG AA contrast.

**Will not have (do not build, do not suggest):**
- Accounts, login, a database or any back end.
- Comments, ratings or other user-generated content.
- Payments, ads or analytics that track individuals.
- Novel plot summaries or any content that is not in the data file.

## 5. Pages and routes
| Route | Page | Contents |
|---|---|---|
| `/` | Home | Title, one-line explanation, large search box, grid of pathway cards. Cards for pathways the user is tracking show "Sequence N". |
| `/pathway/:name` | Pathway | Header with name and theme chips, "My progress" selector, then one section per Sequence (9 first, 0 last). |
| `/search?q=` | Search results | Result count, list of ability cards with pathway and Sequence badges. Empty state suggests example searches. |
| `/compare?a=&b=` | Compare | Two pathway pickers and a ten-row table: Sequence name, spirituality, ability names. |
| `/about` | About | What this is, data source and licence, "unofficial fan project" statement. |

A persistent header has the site name (links home), the search box and a Compare link. A footer on every page carries the attribution text from section 8.

## 6. Data
All content comes from the uploaded file `codex-data.json`. Bundle it with the app as a static import. Do not invent, summarise or rewrite ability text, and do not call any external API.

```ts
type Ability  = { name: string; desc: string; notes: string[] };
type Sequence = { n: number; name: string; passives: Ability[]; abilities: Ability[] };
type Pathway  = { name: string; source: string; main: string[];
                  spirituality: Record<string, string>;   // key is the Sequence number as a string
                  sequences: Sequence[] };                // ordered 9 down to 0
// codex-data.json is Pathway[]
```
Rules: a Sequence may have no abilities or passives; show "Not documented yet". A pathway may have no spirituality values; hide that label. Progress is stored in `localStorage` under the key `codex.progress` as `{ [pathwayName]: sequenceNumber }`.

## 7. Design direction
- Mood: Victorian occult ledger. Dark, quiet, readable. Not neon, not "gamer".
- Colours: background `#12100E`, panels `#1C1916`, borders `#3A332B`, text `#E9E1D3`, muted text `#A99D8A`, accent gold `#C9A25A`, passive badge red `#B5533C`.
- Type: a serif for headings (for example Cormorant Garamond or Georgia), a clean sans-serif for body text.
- Ability card: name in gold, a small "Ability" or "Passive" badge, description, then notes as a muted bulleted list.
- Phone first at 375 px wide with no horizontal scrolling. On desktop the pathway list becomes a left sidebar.
- No stock images, no AI-generated art, no emoji.

## 8. Technical and content constraints
- React, TypeScript, Vite, Tailwind CSS and shadcn/ui components. React Router for the routes above.
- Front end only. No Supabase, no authentication, no environment secrets.
- Search runs in the browser over the bundled data and must feel instant.
- Footer text, exactly: "Fan-made and unofficial. Ability text from the LOTMCraft community wiki (CC BY-SA). Not affiliated with the author or publisher of Lord of the Mysteries. Your progress is stored only in this browser."

## 9. Build prompts (send in order, one at a time)

Build note: on Lovable's free plan (5 credits a day) the app was built on December 16, 2026 by sending sections 1 to 8 with prompts 1 and 2 as the first message, prompts 3 and 4 as the second, and prompts 5 and 6 as the third. Credits ran out during the polish pass in prompt 6.

**Prompt 1: foundation**
> Read the knowledge for this project. Using the attached `codex-data.json` as the only content source, set up the app shell: routing for the five routes in section 5, the persistent header and footer, and the colour and type system from section 7. Build the Home page with the pathway card grid. Other routes can be placeholders. Do not add login, a database or any feature not listed in section 4.

**Prompt 2: pathway page**
> Build the Pathway page at `/pathway/:name`. Show Sequences 9 to 0 in that order with the Sequence name and spirituality value, then passives and abilities as cards as described in section 7, including the notes list. Handle Sequences with no entries using the "Not documented yet" state. Do not change the Home page or the header.

**Prompt 3: search**
> Make the header search work. Typing two or more characters navigates to `/search?q=` and lists every ability or passive whose name, description or notes contain the text, case-insensitive. Each result shows pathway and Sequence badges and links to that pathway. Add an empty state with three example searches: lightning, teleport, dream. Do not change the Pathway page layout.

**Prompt 4: progress tracker**
> Add the "My progress" selector to the Pathway page with the options "Not on this pathway" and each Sequence. Save it to localStorage as specified in section 6. Dim Sequences the user has not reached, show how many abilities are unlocked, and show "Sequence N" on that pathway's Home card. Progress must survive a page reload.

**Prompt 5: compare**
> Build the Compare page: two pathway pickers and a table with one row per Sequence from 9 to 0, showing each pathway's Sequence name, spirituality and ability names. Keep the selection in the URL as `?a=&b=`. On a phone the table must stay readable without horizontal page scrolling.

**Prompt 6: polish and check**
> Review the whole app against section 4 and section 7. Fix anything that scrolls horizontally at 375 px, make every control reachable by keyboard with a visible focus ring, add page titles, and add the About page. List anything in the Must or Should lists that is not finished. Do not add new features.

## 10. Acceptance checks (run by hand before publishing)
- Home shows 11 pathway cards.
- Opening Sailor shows Sequence 9 "Sailor" first and Sequence 0 "Tyrant" last.
- Searching "lightning" returns results from more than one pathway.
- Setting Sailor progress to Sequence 5, then reloading, still shows Sequence 5 and dims Sequences 4 to 0.
- Compare shows ten rows for any two pathways.
- Marauder shows "Not documented yet" for its Sequences instead of an empty or broken page.
- At 375 px wide nothing scrolls sideways.
- The footer attribution appears on every page.

## 11. Published URL
https://beyonder-pathway-codex.lovable.app
