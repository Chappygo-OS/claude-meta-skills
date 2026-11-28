---
name: permis-construire
description: Generates the support documents for a French "Permis de Construire" (PC/PCMI) application — a personalized checklist of required pieces (.xlsx), the PCMI4/PC4 notice descriptive (.docx), and a bordereau de dépôt (.docx). Checks first that a PC (not a DP, PA or PD) is the right procedure. Does not fill CERFA forms or produce plans/photos. Use when the user mentions permis de construire, PC, PCMI, dossier PC, or "monter un PC" for a French building project.
---

# Permis de Construire (PC / PCMI)

Support documents for a Permis de Construire application — the checklist and notice that go alongside the CERFA form and plans, not the CERFA itself.

## Usage

```
/permis-construire [project description, surfaces, secteur protégé or not, which support documents needed]
```

Examples:
```
/permis-construire PC pour une maison individuelle neuve à [commune], fais-moi la checklist et la notice
/permis-construire Dossier PC en abords de monument historique, rénovation-extension
```

**Not for**: filling the CERFA form itself, producing plans/photos/technical studies, a déclaration préalable (use `/declaration-prealable`), a permis de démolir on its own (use `/permis-demolir`), or a permis d'aménager (use `/permis-amenager`).

## Instructions for Claude

### Step 1 — Ask for the key inputs up front

Before drafting anything, collect (ask in one message, only for what the user has not given):
- **Nature des travaux**: construction neuve, extension, surélévation, changement de destination, démolition associée ?
- **Surfaces**: surface de plancher et emprise au sol **existantes** et **créées** (definitions R111-22 / R420-1 in the reference).
- **Hauteur** of the project.
- **Zone du PLU/PLUi** (or carte communale / RNU) — the user must read it for the parcel on the Géoportail de l'urbanisme; never assume a zone or its rules.
- **Secteur protégé**: site patrimonial remarquable, abords de monument historique, site classé/inscrit, immeuble protégé par le PLU (ABF consulted?).
- **Risques**: PPR imposing a study, zone sismique, ERP, project on/over the public domain.
- **Demandeur**: personne physique or morale, architect involved (and Ordre number).

### Step 2 — Confirm the procedure and the dossier type

Use the "Aiguillage" table in `references/structure-pc.md` (shared with the three other urbanisme skills). If the project falls under DP, PA or a stand-alone PD, say so and point to the right skill. Otherwise choose **PCMI** (Cerfa 13406, maison individuelle et/ou annexes) or **PC** (Cerfa 13409, autres constructions), and state whether an architect is mandatory (150 m² rule, R431-2). Remind the user to check the current Cerfa version on service-public.gouv.fr.

### Step 3 — Build the requested documents

Read `references/structure-pc.md` for the official pièces list (PCMI1–PCMI8 / PC1–PC8 plus conditional pieces such as the RE2020 attestation PCMI14-2 / PC16-1-1, PPR attestation, secteur-protégé notice complémentaire), the PCMI4/PC4 notice structure (R431-8: état initial + the six questions), and the bordereau structure. Tick only the conditional pieces that the inputs actually trigger; mark uncertain ones "à vérifier".

Any value the user has not supplied (surfaces, heights, materials, PLU rules, cadastral references) stays as a visible `[à préciser]` placeholder. Never invent project data or reuse figures from an example.

### Step 4 — Generate the files

- Checklist: **.xlsx** (platform `xlsx` skill).
- Notice descriptive: **.docx** (platform `docx` skill).
- Bordereau de dépôt: **.docx**.

Naming: `Checklist-PC-[NomProjet].xlsx`, `Notice-PCMI4-[NomProjet].docx` (or `Notice-PC4-…` for a PC), `Bordereau-depot-PC-[NomProjet].docx`.

### Step 5 — Report

List which support documents were generated, flag the pieces this skill does not produce (plans, photos, attestations, studies), list every `[à préciser]` left to fill, give the applicable délai d'instruction (with any majoration), and remind the user that: these are support documents, not the CERFA; PLU rules must be checked for the parcel on the Géoportail de l'urbanisme; the permit is valid 3 years (prorogeable 2 × 1 year) and must be displayed on site (2-month third-party appeal period).

## What this skill does not do

- Does not fill CERFA forms 13406 or 13409.
- Does not produce plans (plan de situation, plan de masse, coupes, façades), photos, or technical studies (étude de sol, RE2020 calculation and attestation).
- Does not determine the PLU zone or its rules — it structures the information the user provides.

## Skill integrations

- **`/devis-architecte`** — a PC dossier often follows the signed devis/contract for the mission phase covering it.
- **`/permis-demolir`** — demolition followed by reconstruction: the demolition can be included in the PC (pieces PCMI19 / PC27) or filed separately.
- **`/declaration-prealable`** / **`/permis-amenager`** — redirect here when the Aiguillage table says the project is not a PC.

## Reference files

- `references/structure-pc.md` — aiguillage DP/PC/PA/PD, regulatory frame (Cerfa, délais, validity, recours), full pièces-à-fournir tables (standard, conditional, secteur protégé), the PCMI4/PC4 notice structure, and the bordereau de dépôt format.
