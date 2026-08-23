---
name: planning-chantier
description: Generates a French construction-site execution Gantt (.xlsx) from project documents — CCTP, devis, DPGF, comptes rendus, emails, programme. Extracts the lots and sub-tasks, reconstructs the technical sequencing (gros œuvre → charpente → couverture/hors d'eau → menuiseries/hors d'air → cloisons + réseaux → finitions → réception) with dependencies, dates AND week numbers, and outputs a 3-tab .xlsx (color-coded Gantt by lot, Jalons, Notice). Bakes in French construction conventions (hors d'eau, hors d'air, congés du bâtiment, réception/AOR). Use when the user mentions planning de chantier, Gantt chantier, ordonnancement, phasage des lots, calendrier de chantier, échéancier travaux, OPC, délais d'exécution, or hands over a CCTP/devis/CR asking for a schedule. Also trigger for "planifie les travaux", "ordonne les lots", "quand intervient tel lot", and for recalibrating a schedule after a delay. Not for an architect's own mission schedule (ESQ→AOR) — that's a different document entirely.
---

# Planning de Chantier

Produces a construction-execution Gantt in `.xlsx` from whatever project documents exist. The analysis work — reading the documents, identifying the lots, sequencing them — is Claude's job; the file formatting is done by a script, for a consistent result every time.

## Output overview

Three tabs:
1. **Planning chantier** — table + Gantt diagram. Columns: N°, Lot, Entreprise, Travaux, Durée (sem.), Date début, Date fin, Sem. début, Sem. fin, Antériorité, Avanc., Observations; then a S1…Sn week grid with bars colored by lot, holiday weeks greyed out, a milestone row (◆), and a legend. Frozen panes, landscape A4.
2. **Jalons** — milestone list (planned date / actual date / status).
3. **Notice & hypothèses** — scheduling assumptions and what's still needed to firm up the dates.

## Usage

```
/planning-chantier [CCTP, devis, DPGF, or programme — or just describe the lots and constraints]
```

Examples:
```
/planning-chantier Voici le CCTP du projet Sainte-Marie, démarrage prévu le 1er juillet
/planning-chantier Le gros œuvre a pris 2 semaines de plus, recale le planning
/planning-chantier Quand intervient le lot menuiseries dans ce planning ?
```

**Not for**: an architect's own mission planning (ESQ through AOR phases) — this skill is specifically the site-execution schedule for the construction lots themselves.

## Instructions for Claude

### Step 1 — Read the source documents

Files are typically uploaded. Depending on type:
- **PDF** (CCTP, DPGF, programme): extract text, then locate the lots and their articles.
- **docx / xlsx**: extract text directly.
- **Emails, messages, CRs pasted in chat**: use directly.

If the input type isn't obvious, use whatever file-reading capability the platform provides.

### Step 2 — Extract the material

Identify: the **list of lots / corps d'état** and their key sub-tasks; the **entreprises** if named in devis/marchés (otherwise "À désigner"); any **quantity or constraint** relevant to timing the durations.

### Step 3 — Ask for missing parameters

- **Start date** (required) — or an imposed reception date → switch to backward scheduling.
- **Level of detail**: by lot / mixed (lots + key sub-tasks) / detailed.
- **Constraints**: occupied site, congés du bâtiment, weather, long procurement lead times, imposed lot order.

If the user already answered any of these earlier in the conversation, don't ask again.

### Step 4 — Sequence the work

Read `references/sequencement-chantier.md` to reconstruct the technical sequencing, set the dependencies, estimate durations (in work-weeks), and place the milestones (end of gros œuvre, hors d'eau, hors d'air, réception). Map durations onto the calendar **skipping holiday/closure weeks**.

### Step 5 — Build the config file

Write a `config.json` following `references/schema-config.md` (projet, démarrage, n_semaines, congés, tâches[], jalons[]).

### Step 6 — Generate the xlsx

```bash
python scripts/generer_planning.py config.json Planning-Chantier-<Projet>.xlsx
```

The script hardcodes every value — no formulas, so nothing needs recalculating.

### Step 7 — Check, then present

Verify the render looks right (bars, holiday weeks, and milestones aligned correctly), then present the file with a short summary of the assumptions made and what's still needed to firm things up.

## Sequencing rules (quick reference)

- **S1 is the week containing the start date.** Weeks run Monday→Friday.
- Always ask about **congés du bâtiment** (~2–3 weeks in August in France) whenever a summer start is mentioned, and mark those weeks as closed.
- Structuring milestones: **hors d'eau** (after roofing) and **hors d'air** (after exterior joinery) gate the second-fix trades.
- The technical lot (électricité/plomberie/CVC) usually runs in **2 passes** (rough-in, then fit-out).
- Tiling **before** painting; rough-in networks **before** closing up partitions.
- Consultation-phase (DCE) source → entreprises marked "À désigner".

## Updating an existing schedule

The schedule is a living document. When the user reports a delay ("le gros œuvre a pris 2 semaines de plus") or progress ("lot X terminé"), recalculate **in cascade**: shift the affected task and everything downstream via the dependencies, update `avancement`, then regenerate the file from the modified `config.json`.

## Naming convention

`Planning-Chantier-<NomProjet>.xlsx`

## Skill integrations

- **`/cr-chantier`** — weekly per-lot progress reported in the CR is exactly the input that should trigger a cascade recalculation here.
- **`/rapport-visite-chantier`** — a site-visit finding a delay or a completed lot updates this schedule the same way.

## Reference files

- `references/sequencement-chantier.md` — the standard technical sequencing for a new building, typical dependencies, durations by trade, and calendar constraints to always ask about (congés du bâtiment, weather, procurement lead times).
- `references/schema-config.md` — full field-by-field spec for the `config.json` the script consumes.
- `scripts/generer_planning.py` — the generator script (Python, openpyxl). Takes a config JSON and an output path, no other setup required.
