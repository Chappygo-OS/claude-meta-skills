---
name: planning-chantier
description: Generates a French construction-site execution Gantt (.xlsx) from project documents — CCTP, devis, DPGF, marchés, comptes rendus, emails, programme. Extracts the lots and sub-tasks as numbered in the marché, reconstructs the technical sequencing (new build: structure → hors d'eau → hors d'air → second œuvre → OPR/réception; renovation: diagnostics → curage/démolition → reprises → clos-couvert → second œuvre) with dependencies, dates and relative week numbers, and outputs a 3-tab .xlsx (color-coded Gantt by lot, Jalons, Notice & hypothèses). Every duration not taken from the documents is written down as a hypothesis to confirm. Works for housing, individual houses, ERP, tertiary, public or private works. Use when the user mentions planning de chantier, Gantt chantier, ordonnancement, phasage des lots, calendrier de chantier, échéancier travaux, OPC, délais d'exécution, or hands over a CCTP/devis/CR asking for a schedule. Also trigger for "planifie les travaux", "ordonne les lots", "quand intervient tel lot", and for recalibrating a schedule after a delay. Not for an architect's own mission schedule (ESQ→AOR) — that's a different document entirely.
---

# Planning de Chantier

Produces a construction-execution Gantt in `.xlsx` from whatever project documents exist. The analysis work — reading the documents, identifying the lots, sequencing them — is Claude's job; the file formatting is done by a script, for a consistent result every time.

## Output overview

Three tabs:
1. **Planning chantier** — table + Gantt diagram. Columns: N°, Lot, Entreprise, Travaux, Durée (sem.), Date début, Date fin, Sem. début, Sem. fin, Antériorité, Avanc., Observations; then a S1…Sn week grid with bars colored by lot, closed weeks (congés, provisioned bad weather) greyed out, a milestone row (◆), and a legend. Frozen panes, landscape A4.
2. **Jalons** — milestone list (planned date / actual date / status).
3. **Notice & hypothèses** — scheduling principles, the project-specific hypotheses (every estimated value), and what's still needed to firm up the dates.

## Usage

```
/planning-chantier [CCTP, devis, DPGF, or programme — or just describe the lots and constraints]
```

Examples:
```
/planning-chantier Voici le CCTP et la DPGF, démarrage prévu le [date]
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

Identify: the **list of lots / corps d'état** with the marché's own numbering and titles, and their key sub-tasks; the **entreprises** if named in devis/marchés (otherwise "À désigner"); the **contractual durations** (délai global, délais par lot, période de préparation) if stated; any **quantity or constraint** relevant to timing.

Never add a lot that is not in the documents, and never borrow durations from another project.

### Step 3 — Ask for missing parameters

Ask in one grouped question for what the documents don't give:
- **Start date** (required) — or a target reception date → switch to backward scheduling.
- **Nature of works**: new build / extension / renovation; construction system (masonry/concrete, timber or steel frame; pitched roof or flat roof).
- **Contractual durations** if any (délai global d'exécution, délais par lot, période de préparation).
- **Closures**: the companies' summer and year-end closure weeks — ask, don't assume.
- **Constraints**: occupied site / phasing, weather exposure, long procurement lead times, imposed lot order, required inspections before use.
- **Level of detail**: by lot / mixed (lots + key sub-tasks) / detailed.

If the user already answered any of these earlier in the conversation, don't ask again.

### Step 4 — Sequence the work

Read `references/sequencement-chantier.md` to reconstruct the technical sequencing (new build or renovation variant), set the dependencies, and place the milestones (end of structure, hors d'eau, hors d'air, OPR/réception — reception being a maître d'ouvrage decision, mark it "prévisionnelle"). Take durations from the documents first; when you must estimate one, record it in the config's `hypotheses` list so it appears in the Notice tab, and tell the user. Map durations onto the calendar **skipping closure weeks**.

### Step 5 — Build the config file

Write a `config.json` following `references/schema-config.md` (projet, demarrage, n_semaines, conges, taches[], jalons[], hypotheses[]). Use `[à préciser]` for unknown text fields rather than inventing names or addresses.

### Step 6 — Generate the xlsx

```bash
python scripts/generer_planning.py config.json Planning-Chantier-<Projet>.xlsx
```

The script validates the config first (weeks out of range, missing fields) and stops with an explicit message if something is wrong — fix the config and rerun. It hardcodes every value — no formulas, so nothing needs recalculating.

### Step 7 — Check, then present

Verify the render looks right (bars, closure weeks, and milestones aligned correctly), then present the file with a short summary of the hypotheses made and what's still needed to firm things up.

## Sequencing rules (quick reference)

- **S1 is the calendar week containing the start date**; working days shown Monday→Friday. Week numbers in the config are relative (S1…Sn), not ISO week numbers.
- Always ask about **company closures** (often a few weeks in summer and at year-end in France, but dates vary) and mark only confirmed or explicitly assumed weeks as closed.
- Structuring milestones: **hors d'eau** (roof or waterproofing done) and **hors d'air** (exterior joinery installed) gate the second-fix trades.
- Technical lots (électricité/plomberie/CVC) usually run in **2 passes** (rough-in, then fit-out).
- Rough-in networks **before** closing partitions and ceilings.
- Renovation: diagnostics (asbestos survey before works) and any removal come **before** demolition.
- Consultation-phase (DCE) source → entreprises marked "À désigner".

## Updating an existing schedule

The schedule is a living document. When the user reports a delay ("le gros œuvre a pris 2 semaines de plus") or progress ("lot X terminé"), recalculate **in cascade**: shift the affected task and everything downstream via the dependencies, update `avancement`, then regenerate the file from the modified `config.json`.

## Naming convention

`Planning-Chantier-<NomProjet>.xlsx`

## Skill integrations

- **`/cr-chantier`** — weekly per-lot progress reported in the CR is exactly the input that should trigger a cascade recalculation here.
- **`/rapport-visite-chantier`** — a site-visit finding a delay or a completed lot updates this schedule the same way.

## Reference files

- `references/sequencement-chantier.md` — technical sequencing for new build and renovation, typical dependencies, order-of-magnitude durations (only as stated hypotheses), and calendar constraints to always ask about (closures, weather, public holidays, procurement lead times, occupied site).
- `references/schema-config.md` — full field-by-field spec for the `config.json` the script consumes.
- `scripts/generer_planning.py` — the generator script (Python, openpyxl). Takes a config JSON and an output path, no other setup required.
