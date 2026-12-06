# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

Educasium Skills (formerly `claude-meta-skills`): the free skills published on educasium.com — reusable slash commands that install into `~/.claude/skills/` and invoke with `/skill-name`. Each skill lives in `skills/<name>/` and consists of a `SKILL.md` (the skill definition Claude reads at invocation) plus a `references/` folder (support files the skill instructions point to).

## Install

```bash
bash install.sh
```

This copies all 8 skill folders to `~/.claude/skills/`. Restart Claude Code, then invoke with `/skill-name`. On Windows, copy manually to `%USERPROFILE%\.claude\skills\`.

To install a single skill:
```bash
cp -r skills/humanizer ~/.claude/skills/
```

## Repository structure

```
skills/
  <skill-name>/
    SKILL.md          # Frontmatter (name, description) + instructions Claude reads at invocation
    references/       # Support files referenced in SKILL.md (frameworks, templates, examples)
dist/                 # Pre-packaged .zip files per skill (for distribution)
install.sh            # Copies all skills to ~/.claude/skills/
```

## Skill authoring conventions

Each `SKILL.md` follows this structure:
1. **Frontmatter** — `name` and `description` fields (used by Claude Code to populate the slash command list)
2. **Usage section** — how to invoke the skill with example inputs
3. **Instructions for Claude** — numbered steps Claude follows when the skill is triggered
4. **Reference file pointers** — explicit `references/<file>.md` mentions so Claude loads them

Reference files are named semantically (e.g. `frameworks.md`, `templates.md`, `patterns.md`) and contain the dense reference material (taxonomies, code templates, rubrics) that would bloat the main `SKILL.md` if inlined.

## Skills in this repo

| Skill | Trigger | Purpose |
|-------|---------|---------|
| `process-interviewer` | `/process-interviewer` | Structured interview → full PRD before building |
| `prompt-master` | `/prompt-master` | Brain dump → optimized prompt with model routing |
| `humanizer` | `/humanizer` | Remove AI writing markers; optional voice profile matching |
| `fact-checker` | `/fact-checker` | Verify every claim against primary sources |
| `find-skills` | `/find-skills` | Search skills.sh before building from scratch |
| `frontend-slides` | `/frontend-slides` | Self-contained animated HTML presentation |
| `decision-toolkit` | `/decision-toolkit` | 9-lens first-principles decision framework |
| `mcp-builder` | `/mcp-builder` | Generate MCP server (TypeScript/Python) from API docs |
| `design-critic` | `/design-critic` | Evidence-based architectural design critique across 6 axes |
| `cr-chantier` | `/cr-chantier` | French weekly site-meeting minutes (.docx) |
| `pv-reception` | `/pv-reception` | French formal work-reception record, triggers statutory warranties (.docx) |
| `rapport-visite-chantier` | `/rapport-visite-chantier` | French one-off site visit report, lighter than the CR (.docx) |
| `suivi-reserves` | `/suivi-reserves` | French living defect/reserve tracker (.xlsx) |
| `planning-chantier` | `/planning-chantier` | French construction-site execution Gantt (.xlsx, script-generated) |
| `metre-btp` | `/metre-btp` | Extract a structured quantity takeoff (métré) from French construction drawings (.xlsx) |
| `estimation-financiere-btp` | `/estimation-financiere-btp` | Price a métré against French market unit rates (.xlsx) |
| `devis-architecte` | `/devis-architecte` | French architect fee proposal (.docx) |
| `facture-acompte` | `/facture-acompte` | French architect deposit invoice (.docx) |
| `facture-situation` | `/facture-situation` | French architect progress invoice (.docx/.xlsx) |
| `facture-solde` | `/facture-solde` | French architect final/closing invoice (.docx) |
| `contrat-moe` | `/contrat-moe` | French architect full mission contract (.docx) |
| `lettre-mission` | `/lettre-mission` | French architect short-engagement letter (.docx) |
| `avenant-contrat` | `/avenant-contrat` | French architect contract amendment (.docx) |
| `mise-en-demeure` | `/mise-en-demeure` | French graduated unpaid-invoice follow-up (.docx) |
| `permis-construire` | `/permis-construire` | French PC/PCMI support documents: checklist, notice, bordereau |
| `declaration-prealable` | `/declaration-prealable` | French déclaration préalable support documents: checklist, notice |
| `permis-demolir` | `/permis-demolir` | French demolition permit support documents: checklist, notice |
| `permis-amenager` | `/permis-amenager` | French land-development permit support documents: checklist, notice |
| `controler-image-ia` | `/controler-image-ia` | French architectural image skill (ChatGPT / Nano Banana): Checks an AI image before use: fidelity, mentions, archive, verdict |
| `rendu-esquisse` | `/rendu-esquisse` | French architectural image skill (ChatGPT / Nano Banana): Sketch or model screenshot → faithful intent image |
| `avant-apres-renovation` | `/avant-apres-renovation` | French architectural image skill (ChatGPT / Nano Banana): Existing photo → renovation before/after, same camera |
| `insertion-paysagere-permis` | `/insertion-paysagere-permis` | French architectural image skill (ChatGPT / Nano Banana): PC6/DP6 insertion: AI prepares and blends, real PC7/PC8 photos |
| `interieur-ambiance` | `/interieur-ambiance` | French architectural image skill (ChatGPT / Nano Banana): Mood board → interior view, or room restyle |
| `variantes-materiaux-lumiere` | `/variantes-materiaux-lumiere` | French architectural image skill (ChatGPT / Nano Banana): Material, season, time and night variants on one view |
| `plan-vers-vue-3d` | `/plan-vers-vue-3d` | French architectural image skill (ChatGPT / Nano Banana): Plan or elevation → concept axonometric or aerial view |
| `habiller-image` | `/habiller-image` | French architectural image skill (ChatGPT / Nano Banana): People, local vegetation and vehicles at the right scale |
| `planche-presentation` | `/planche-presentation` | French architectural image skill (ChatGPT / Nano Banana): Competition or client board, rules checked |
| `images-reseaux-sociaux` | `/images-reseaux-sociaux` | French architectural image skill (ChatGPT / Nano Banana): Social media images: formats, AI notice, project status |
| `repondre-demande-entrante` | `/repondre-demande-entrante` | French sales skill for architects: Fast reply to an inbound request: qualifies, no premature price |
| `qualifier-demande-projet` | `/qualifier-demande-projet` | French sales skill for architects: Scores a project request and decides: meeting, more info, redirect or decline |
| `preparer-premier-rendez-vous` | `/preparer-premier-rendez-vous` | French sales skill for architects: First-meeting brief, question guide and post-meeting note |
| `presenter-proposition-honoraires` | `/presenter-proposition-honoraires` | French sales skill for architects: Mission options and phase value, price last |
| `traiter-objections-honoraires` | `/traiter-objections-honoraires` | French sales skill for architects: Exact answers to fee objections, no reflex discount |
| `relancer-devis` | `/relancer-devis` | French sales skill for architects: Useful quote follow-ups, exit rule and file closing |
| `repondre-marche-public` | `/repondre-marche-public` | French sales skill for architects: Public tender: go/no-go, application, criteria-based offer, debrief |
| `valoriser-references` | `/valoriser-references` | French sales skill for architects: Project references, case studies, testimonials and image rights |
| `developper-prescripteurs` | `/developper-prescripteurs` | French sales skill for architects: Prioritised referral network, no commissions |
| `analyser-ventes-agence` | `/analyser-ventes-agence` | French sales skill for architects: Sales funnel, loss reasons and fees, from your own data |

## Skill integration chains

Skills reference each other — common pipelines:
- `/fact-checker` → `/humanizer` (verify accuracy, then de-AI the text)
- `/process-interviewer` → `/prompt-master` (spec a workflow, then clean up the resulting prompt)
- `/find-skills` → `/process-interviewer` (no match found → interview to build a new one)
- `/prompt-master` → any skill (pre-optimize complex input before passing to another skill)
- `/cr-chantier` / `/rapport-visite-chantier` → `/suivi-reserves` (reserves noted during site follow-up feed the standing tracker)
- `/pv-reception` → `/suivi-reserves` (reserves raised at reception seed the tracker)
- `/cr-chantier` / `/rapport-visite-chantier` → `/planning-chantier` (reported delays or progress trigger a cascade recalculation of the schedule)
- `/metre-btp` → `/estimation-financiere-btp` (quantity takeoff from drawings, then priced)
- `/devis-architecte` → `/facture-acompte` → `/facture-situation` (repeated) → `/facture-solde` (the full French architect billing lifecycle for one mission)
- `/contrat-moe` / `/lettre-mission` → `/avenant-contrat` (scope/fee/deadline changes go through an amendment, never a rewrite) → `/mise-en-demeure` (if payment stops)
- `/permis-demolir` → `/permis-construire` (demolition followed by reconstruction on the same site)

## Design note: one document type per skill

Each French construction-admin skill (`cr-chantier`, `pv-reception`, `rapport-visite-chantier`,
`suivi-reserves`, and any future ones covering contrats, devis/factures, urbanisme, etc.) covers
exactly ONE document type. Do not bundle multiple document types into a single skill even when
they share a domain (e.g. "chantier") — split by document, and cross-reference via "Skill
integrations" in each SKILL.md instead. This keeps each skill's trigger conditions and output
format unambiguous.

## Design note: one dossier type per urbanisme skill

`permis-construire`, `declaration-prealable`, `permis-demolir`, and `permis-amenager` split by
**dossier type** (which CERFA procedure applies), not by document type — each skill's checklist
+ notice descriptive + bordereau (where applicable) are always requested together for that one
procedure, matching how architects actually ask for them. This is a deliberate variant of the
"one document type per skill" rule above: the natural atomic unit here is the dossier, not the
individual piece.
