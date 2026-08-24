---
name: permis-construire
description: Generates the support documents for a French "Permis de Construire" (PC/PCMI) application — a personalized checklist of required pieces (.xlsx), the PCMI4/PC notice descriptive (.docx), and a bordereau de dépôt (.docx). Does not fill CERFA forms or produce plans/photos. Use when the user mentions permis de construire, PC, PCMI, dossier PC, or "monter un PC" for a French building project.
---

# Permis de Construire (PC / PCMI)

Support documents for a Permis de Construire application — the checklist and notice that go alongside the CERFA form and plans, not the CERFA itself.

## Usage

```
/permis-construire [project description, zone ABF or not, which support documents needed]
```

Examples:
```
/permis-construire PC pour maison individuelle à Brest, fais-moi la checklist et la notice
/permis-construire Dossier PC en zone ABF, projet de rénovation-extension
```

**Not for**: filling the CERFA form itself, producing plans/photos/technical studies, a déclaration préalable (use `/declaration-prealable`), a permis de démolir (use `/permis-demolir`), or a permis d'aménager (use `/permis-amenager`).

## Instructions for Claude

### Step 1 — Identify the dossier type and ABF status

PCMI (CERFA 13406*13, maison individuelle) or PC (CERFA 13409*13, autre). Always ask if the project is in a zone ABF (site patrimonial remarquable, abords de monument historique, site classé/inscrit) if not already stated — it changes the checklist and adds a month to instruction delay.

### Step 2 — Collect the information

Common project info (nature du projet, adresse, références cadastrales, surfaces, hauteur, destination), regulatory info (zone PLU, règles CES/hauteur/reculs, zone de risque), and demandeur info (nom, qualité, architecte si applicable).

### Step 3 — Build the requested documents

Read `references/structure-pc.md` for the full pièces-à-fournir table (PCMI1-8, plus conditional pieces), the PCMI4 notice descriptive structure (6 sections: terrain, projet, insertion, matériaux/couleurs, abords, conformité PLU), and the bordereau de dépôt structure.

### Step 4 — Generate the files

- Checklist: **.xlsx** (platform `xlsx` skill).
- Notice descriptive: **.docx** (platform `docx` skill).
- Bordereau de dépôt: **.docx**.

Naming: `Checklist-PC-[NomProjet].xlsx`, `Notice-PCMI4-[NomProjet].docx`, `Bordereau-depot-PC-[NomProjet].docx`.

### Step 5 — Report

List which support documents were generated, flag any missing pieces the checklist surfaced (plans, photos, technical studies this skill does not produce), and remind the user these are support documents, not the CERFA form itself.

## What this skill does not do

- Does not fill CERFA forms 13406 or 13409.
- Does not produce plans (plan de situation, plan masse, coupes, façades), photos, or technical studies (étude de sol, RE2020 calculation).

## Skill integrations

- **`/devis-architecte`** — a PC dossier often follows the signed devis/contract for the mission phase covering it.

## Reference files

- `references/structure-pc.md` — full pièces-à-fournir tables (standard, conditional, ABF), the PCMI4 notice structure, and the bordereau de dépôt format.
