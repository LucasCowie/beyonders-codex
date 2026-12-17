# Beyonder's Codex

Unofficial, non-commercial web companion for the LOTMCraft (Lord of the Mysteries) Minecraft mod: browse pathways and Sequences, search every ability, compare pathways and track your own advancement.

- `app/` the site (static; open through any web server, e.g. `python -m http.server --directory app`)
- `tools/build_data.py <wiki_dir> app/data.js` rebuilds the data from the mod-wiki markdown export
- `tools/make_docs.py docs` and `tools/make_deck.py docs` regenerate the planning artifacts from `tools/content.py`
- `docs/` charter, requirements, MoSCoW and business model canvas, RACI and stakeholder register, risk register, schedule, PRD, slides

Ability text comes from the LOTMCraft community wiki (CC BY-SA). Not affiliated with the author or publisher of Lord of the Mysteries.
