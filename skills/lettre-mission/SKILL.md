---
name: lettre-mission
description: Generates a French architect's "lettre de mission" (.docx) — a lighter, letter-format contractual document for short or one-off engagements (feasibility study, consultation, esquisse-only, advisory), adapted to the client type (particulier/consommateur or professional). Legally binding once signed, but concise (3-5 pages vs. a full contract). Use when the user mentions lettre de mission, mission courte, mission ponctuelle, consultation, étude de faisabilité, or mission limitée.
---

# Lettre de Mission

A simplified contractual letter for short or limited engagements — it is the written agreement the Code de déontologie requires before any engagement (art. 11), written as a professional letter rather than a numbered-article contract.

## Usage

```
/lettre-mission [client type, mission scope, deliverables, duration, fee]
```

Examples:
```
/lettre-mission Particulier, étude de faisabilité pour surélévation, forfait
/lettre-mission Entreprise, mission de conseil ponctuelle sur un projet existant, temps passé
```

**Not for**: a full multi-phase mission (use `/contrat-moe`), modifying an existing engagement (use `/avenant-contrat`), unpaid-invoice follow-up (use `/mise-en-demeure`). For a public buyer, the engagement is a marché public (even below publicity thresholds): use the buyer's documents.

## Instructions for Claude

### Step 1 — Confirm this is the right document

Appropriate for: short/one-off missions (feasibility study, consultation, diagnostic), missions limited to one or two phases (esquisse alone, for instance), advisory missions, small projects, or a preliminary phase before a full contract. If the mission includes a permis de construire application followed by site supervision, recommend `/contrat-moe` instead.

### Step 2 — Collect the information up front

Ask in one grouped message: **type de client** (particulier / professionnel ou personne morale) and **lieu de signature** (locaux de l'architecte, domicile du client, à distance) ; objet précis de la mission ; livrables ; exclusions ; durée ; rémunération (forfait ou taux horaire + budget estimatif) ; échéancier de paiement ; TVA applicable ou franchise.

Never invent amounts, durations or payment splits — use `[à préciser]`. Note: for a particulier signing off-premises, no payment can be collected during the first 7 days (art. L221-10 C. conso.) and the 14-day withdrawal right applies — see `references/cadre-juridique.md`.

### Step 3 — Build the letter

Read `references/structure-lettre.md` for the 7-paragraph structure (contexte, description de la mission, livrables, calendrier, rémunération, conditions générales condensées, acceptation) with client-type variants.

Read `references/cadre-juridique.md` for the client-type rules (médiation de la consommation, payment terms, insurance, IP).

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Lettre-Mission-[NomClient]-[Date].docx`. Reference: `LM-[AAAA]-[NNN]`. Include the legal disclaimer on the first page and list the insurance certificate as enclosed.

### Step 5 — Report

Confirm the mission scope, fee, payment schedule and remaining `[à préciser]`; remind the user that the letter is binding once signed, should be reread before sending, and that the Ordre des architectes (CNOA) publishes model contracts for comparison.

## Skill integrations

- **`/contrat-moe`** — if the mission later expands into a full multi-phase engagement, move to the full contract rather than stacking lettres de mission.
- **`/facture-acompte`** — the deposit referenced in the letter's payment terms, if one is agreed.

## Reference files

- `references/structure-lettre.md` — the 7-paragraph structure with example phrasing, and a comparison table against the full contract.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
