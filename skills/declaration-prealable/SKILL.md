---
name: declaration-prealable
description: Generates the support documents for a French "Déclaration Préalable" (DP/DPMI) application — a personalized checklist of required pieces and the DP4 notice descriptive (.docx). Does not fill CERFA forms or produce plans/photos. Use when the user mentions déclaration préalable, DP, DPMI, petits travaux, clôture, or ravalement for a French building project.
---

# Déclaration Préalable (DP / DPMI)

Support documents for smaller projects that only require a Déclaration Préalable rather than a full Permis de Construire — a lighter dossier, but still needs a proper notice and checklist.

## Usage

```
/declaration-prealable [nature des travaux : ravalement, clôture, extension, piscine...]
```

Examples:
```
/declaration-prealable Ravalement de façade, changement de couleur, en zone ABF
/declaration-prealable Extension de 25m² en zone U avec PLU, checklist et notice DP4
```

**Not for**: filling the CERFA form itself, producing plans/photos, a permis de construire (use `/permis-construire` if the project exceeds DP thresholds), a permis de démolir (use `/permis-demolir`), or a permis d'aménager (use `/permis-amenager`).

## Instructions for Claude

### Step 1 — Confirm a DP actually suffices (not a PC)

Read `references/structure-dp.md` for the threshold table (surface, extension size, type of work). If the project exceeds DP thresholds, tell the user and point to `/permis-construire` instead.

### Step 2 — Identify ABF status

Ask if the project is in a zone ABF if not already stated — adds a month to the instruction delay and requires additional pieces (notice détaillée matériaux, palette colorimétrique).

### Step 3 — Collect the information

Nature des travaux, état existant (matériaux, couleurs actuelles), état projeté, common project/regulatory info.

### Step 4 — Build the requested documents

Read `references/structure-dp.md` for the pièces-à-fournir table (DP1-8, conditional pieces) and the DP4 notice structure (état existant, projet, matériaux et couleurs avant/après, insertion), plus the common-case patterns (ravalement, changement de menuiseries, clôture, extension ≤40m², piscine).

### Step 5 — Generate the files

- Checklist: **.xlsx**.
- Notice descriptive: **.docx**.

Naming: `Checklist-DP-[NomProjet].xlsx`, `Notice-DP4-[NomProjet].docx`.

### Step 6 — Report

List which documents were generated and flag missing pieces (plans, photos) this skill does not produce.

## What this skill does not do

- Does not fill CERFA forms 13703 or 13404.
- Does not produce plans, photos, or technical studies.
- Does not handle projects that exceed DP thresholds — redirect to `/permis-construire`.

## Reference files

- `references/structure-dp.md` — DP-vs-PC threshold table, pièces-à-fournir tables, the DP4 notice structure, and common-case patterns.
