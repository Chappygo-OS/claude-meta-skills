---
name: lettre-mission
description: Generates a French architect's "lettre de mission" (.docx) — a lighter, letter-format contractual document for short or one-off engagements (feasibility study, consultation, esquisse-only, advisory). Legally binding but concise (3-5 pages vs. 15-20 for a full contract). Use when the user mentions lettre de mission, mission courte, mission ponctuelle, consultation, étude de faisabilité, or mission limitée.
---

# Lettre de Mission

A simplified contractual letter for short or limited engagements — still legally binding, but written as a professional letter rather than a numbered-article contract.

## Usage

```
/lettre-mission [mission scope, deliverables, duration, fee]
```

Examples:
```
/lettre-mission Étude de faisabilité pour surélévation, 4 semaines, forfait 3000€
/lettre-mission Mission de conseil ponctuelle sur un projet existant, temps passé
```

**Not for**: a full multi-phase mission (use `/contrat-moe`), modifying an existing engagement (use `/avenant-contrat`), or unpaid-invoice follow-up (use `/mise-en-demeure`).

## Instructions for Claude

### Step 1 — Confirm this is the right document

Appropriate for: short/one-off missions (feasibility study, consultation, diagnostic), missions limited to one or two phases (esquisse alone, for instance), advisory missions (opinion on a project, amicable expertise), small projects that don't warrant a full contract, or a preliminary phase before a full contract.

### Step 2 — Collect the information

Objet précis de la mission, livrables attendus, durée de la mission, rémunération (forfait ou taux horaire), conditions de paiement (souvent 50% à la signature, 50% à la remise des livrables).

### Step 3 — Build the letter

Read `references/structure-lettre.md` for the 7-paragraph letter structure (contexte, description de la mission, livrables, calendrier, rémunération, conditions générales condensées, acceptation) and example phrasing for each.

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Lettre-Mission-[NomClient]-[Date].docx`. Reference: `LM-[AAAA]-[NNN]`.

### Step 5 — Report

Confirm the mission scope, fee, and payment schedule, and remind the user this remains legally binding once signed.

## Skill integrations

- **`/contrat-moe`** — if the mission later expands into a full multi-phase engagement, move to the full contract rather than stacking lettres de mission.
- **`/facture-acompte`** — the signing deposit referenced in the letter's payment terms.

## Reference files

- `references/structure-lettre.md` — the 7-paragraph structure with example phrasing, and a comparison table against the full contract.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
