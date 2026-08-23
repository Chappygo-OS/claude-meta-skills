---
name: suivi-reserves
description: Generates and maintains a French "Suivi des Réserves" (construction defect/punch-list tracker) as a live .xlsx with conditional formatting, a summary sheet with formulas, and a per-lot breakdown — tracking every reserve from a PV de réception or CR de chantier through to levée (clearance). Use when the user mentions "suivi des réserves", "levée de réserves", "tableau des réserves", "état des réserves", or "suivi OPR".
---

# Suivi des Réserves / Levée

A living tracker, not a one-shot report: reserves get added as they're raised (in a `/pv-reception` or `/cr-chantier`) and updated as they're cleared. Default to editing the existing file in the conversation rather than regenerating from scratch once one exists.

## Usage

```
/suivi-reserves [list of reserves, or an update to an existing tracker]
```

Examples:
```
/suivi-reserves Réception du projet Martin le 12 mars, 3 réserves : étanchéité balcon lot 4 (majeur, 30j), peinture hall (mineur, 15j), prise électrique salon (mineur, 15j)
/suivi-reserves La réserve n°3 est levée
/suivi-reserves Où en sont les réserves du lot peinture ?
```

**Not for**: generating the reception PV itself (use `/pv-reception`, which raises the reserves this skill then tracks) or a one-off site visit report (use `/rapport-visite-chantier`).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-suivi-reserves.md` for the full field list, sheet structure, and conditional-formatting spec before generating anything.

For each reserve, get: number, date raised, source document, lot and entreprise, precise location, description, gravité (Mineur/Majeur/Critique), délai de levée, current status, and (if applicable) the clearance date.

### Step 2 — Update or create the tracker

**If a tracker already exists** in the conversation (uploaded by the user), edit it directly — add rows, update statuses and dates — rather than creating a new file.

**If none exists**, build the three sheets described in `references/structure-suivi-reserves.md`: the reserves detail sheet, the "Synthèse" sheet with formula-driven counts, and the "Par lot" breakdown. Apply the exact conditional formatting given there — the color coding is what makes the tracker scannable at a glance.

### Step 3 — Generate the file

Default output is **.xlsx**, using the platform's `xlsx` skill/capability, since this is meant to be filtered and re-sorted. If the user also wants a `.docx`/`.pdf` snapshot, produce it as a companion using the document-format structure in the reference file, but keep the xlsx as the source of truth.

Name the file `Suivi-Reserves-[NomProjet].xlsx`.

### Step 4 — Report

State the current counts (total, levées, en attente, en cours, hors délai) and flag any reserve approaching or past its délai de levée.

## Skill integrations

- **`/pv-reception`** — the initial reserves list at reception seeds this tracker.
- **`/cr-chantier`** and **`/rapport-visite-chantier`** — new reserves raised in either feed back into this tracker as they're identified.

## Reference files

- `references/structure-suivi-reserves.md` — the three-sheet structure (detail, synthèse, par lot), exact column layout, conditional-formatting colors, and the summary formulas.
