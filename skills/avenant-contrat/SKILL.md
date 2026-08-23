---
name: avenant-contrat
description: Generates a French architect's "avenant" (.docx) — a formal amendment to an existing contrat de maîtrise d'œuvre or lettre de mission, covering scope extensions, fee changes, program changes, delay adjustments, or newly discovered site conditions. Always references the original contract explicitly. Use when the user mentions avenant, modifier le contrat, extension de mission, supplément d'honoraires, or prolongation.
---

# Avenant au Contrat

A formal amendment to an existing engagement — never a silent renegotiation. Every avenant explicitly references the original contract and states exactly what changes, with its financial and schedule impact.

## Usage

```
/avenant-contrat [original contract reference, what's changing, why]
```

Examples:
```
/avenant-contrat Avenant n°2 au contrat du 12/03, extension pour étude thermique RE2020, +2000€
/avenant-contrat Démolition a révélé une charpente à reprendre, avenant pour études complémentaires
```

**Not for**: the original engagement (use `/contrat-moe` or `/lettre-mission`) or unpaid-invoice follow-up (use `/mise-en-demeure`).

## Instructions for Claude

### Step 1 — Collect the information

Référence du contrat initial (date, objet), numéro de l'avenant (séquentiel — Avenant n°1, n°2...), objet de la modification, détail des modifications (quelles clauses changent, ancien vs. nouveau texte), impact financier, impact sur les délais, justification.

### Step 2 — Build the amendment

Read `references/structure-avenant.md` for the 6-article structure (objet, rappel du contexte, modifications apportées as a before/after table, incidence financière, incidence sur les délais, dispositions inchangées) and example phrasing for common triggers (extension de mission, aléas de réhabilitation, changement de programme).

### Step 3 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Avenant-[N]-[NomClient]-[Date].docx`.

### Step 4 — Report

Confirm what changed, the new total contract amount, and any delay impact. Remind the user: get this signed **before** performing the additional work it covers.

## What this skill does not do

- Does not rewrite the original contract — every unmodified clause stays in force as-is (state this explicitly in the closing article).
- Does not skip numbering — avenants are sequential and each must be self-contained (understandable without re-reading the original contract).

## Skill integrations

- **`/contrat-moe`** / **`/lettre-mission`** — the original engagement this avenant modifies.
- **`/facture-situation`** — a fee-increasing avenant changes the contractual total used in progress-invoice calculations.

## Reference files

- `references/structure-avenant.md` — the 6-article structure, before/after modification table, and financial-impact block.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
