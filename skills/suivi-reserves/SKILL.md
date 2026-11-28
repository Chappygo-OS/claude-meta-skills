---
name: suivi-reserves
description: Generates and maintains a French "Suivi des Réserves" (construction defect/punch-list tracker) as a live .xlsx with conditional formatting, a summary sheet with formulas, and a per-lot breakdown — tracking each reserve from the PV de réception (and, if wanted, observations from site-meeting CRs or defects notified during the parfait achèvement year) through to levée. Works for any project type, public or private works. Use when the user mentions "suivi des réserves", "levée de réserves", "tableau des réserves", "état des réserves", or "suivi OPR".
---

# Suivi des Réserves / Levée

A living tracker, not a one-shot report: items get added as they're raised (in a `/pv-reception`, a `/cr-chantier` or a `/rapport-visite-chantier`) and updated as they're cleared. Once a tracker exists, edit it rather than regenerating from scratch.

## Usage

```
/suivi-reserves [list of reserves, or an update to an existing tracker]
```

Examples:
```
/suivi-reserves Réception prononcée le [date], 3 réserves : R-01 relevé d'étanchéité terrasse lot 03 (majeur, levée avant le [date]), R-02 reprise peinture hall lot 08 (mineur), R-03 prise hors service bureau 12 lot 10 (mineur)
/suivi-reserves La réserve R-03 est levée, constat du [date]
/suivi-reserves Où en sont les réserves du lot peinture ?
```

**Not for**: generating the reception PV itself (use `/pv-reception`, which raises the reserves this skill then tracks) or a site visit report (use `/rapport-visite-chantier`).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-suivi-reserves.md` for the field list, sheet structure, formulas and conditional-formatting spec before generating anything.

For each item, get: number (keep the number from the source document: `R-xx` from the PV, `OBS-xx-yy` from a CR or visit report), type (réserve de réception / observation de chantier / désordre notifié en GPA), date raised, source document, lot and entreprise, precise location, description, gravité (Mineur / Majeur / Critique), **date limite de levée**, current status, and clearance date if any.

Ask once for the **reception date** (needed for the parfait achèvement end date) and whether a **retenue de garantie** applies; if unknown, leave `[à préciser]` — never invent dates or délais. If a délai is given in days, convert it to a date from the date raised and say so.

### Step 2 — Update or create the tracker

**If a tracker already exists** in the conversation (uploaded by the user), edit it directly — add rows, update statuses and dates — rather than creating a new file.

**If none exists**, build the three sheets described in `references/structure-suivi-reserves.md`: the detail sheet, the "Synthèse" sheet with formula-driven counts, and the "Par lot" breakdown. Overdue status ("Hors délai") is computed by formula from the deadline and today's date — never typed by hand.

### Step 3 — Generate the file

Default output is **.xlsx**, using the platform's `xlsx` skill/capability. If the user also wants a `.docx`/`.pdf` snapshot, produce it as a companion using the structure in the reference file, but keep the xlsx as the source of truth.

Name the file `Suivi-Reserves-[NomProjet].xlsx`.

### Step 4 — Report

State the current counts (total, levées, en attente, en cours, hors délai), flag any item approaching or past its deadline, and remind the user of the end of the parfait achèvement year (and, if a retenue de garantie applies, of its release rules) when the reception date is known.

## Skill integrations

- **`/pv-reception`** — the reserves listed at reception (`R-xx`) seed this tracker, with the reception date.
- **`/cr-chantier`** and **`/rapport-visite-chantier`** — observations (`OBS-…`) raised before reception can be tracked here too, typed "Observation de chantier".

## Reference files

- `references/structure-suivi-reserves.md` — the three-sheet structure (détail, synthèse, par lot), exact column layout, working formulas, conditional-formatting colors, and the legal reminders (GPA, retenue de garantie).
