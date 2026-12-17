# Beyonder's Codex

Unofficial, non-commercial web companion for the LOTMCraft (Lord of the Mysteries) Minecraft mod: browse pathways and Sequences, search every ability, compare pathways and track your own advancement.

**Live app:** https://beyonder-pathway-codex.lovable.app

## What is in this repository

| Path | Contents |
|---|---|
| `app/` | First prototype: a static site in plain HTML, CSS and JavaScript, no build step |
| `docs/09_Lovable_PRD.md` | The PRD used to generate the live app in Lovable |
| `docs/codex-data.json` | The data both versions use: 11 pathways, about 500 abilities |
| `docs/` | Planning artifacts: charter, requirements, MoSCoW and business model canvas, RACI and stakeholder register, risk register, schedule, presentation |
| `tools/` | Scripts that build the data file and regenerate the planning artifacts |

The live app was generated in Lovable from the PRD and the data file; its source is in [LucasCowie/beyonder-pathway-codex](https://github.com/LucasCowie/beyonder-pathway-codex), which Lovable keeps in sync. `app/` here is the earlier hand-built prototype of the same design.

## Run the prototype

It loads its data with a script tag, so serve the folder instead of opening the file directly:

```
python -m http.server --directory app
```

Then open http://localhost:8000.

## Rebuild

Requires Python 3 with `openpyxl`, `python-docx` and `python-pptx`.

```
python tools/build_data.py <folder of mod-wiki markdown> app/data.js
cd tools
python make_docs.py ../docs
python make_deck.py ../docs
```

`build_data.py` stops with an error if no pathway parses. The planning artifacts are all generated from `tools/content.py`, so edit that file, not the spreadsheets.

## Credits

Ability text comes from the [LOTMCraft community wiki](https://lord-of-the-mysteries-craft.fandom.com/wiki/Pathways) and is used under CC BY-SA. This project is not affiliated with the author or publisher of Lord of the Mysteries, or with Mojang or Microsoft.
