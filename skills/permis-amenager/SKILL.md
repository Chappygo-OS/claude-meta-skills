---
name: permis-amenager
description: Generates the support documents for a French "Permis d'Aménager" (PA) application — a personalized checklist of required pieces and the PA2 notice de présentation (.docx), including the lot recap table for lotissements. Does not fill CERFA forms or produce plans. Use when the user mentions permis d'aménager, lotissement, PA, or aménagement terrain for a French land development project.
---

# Permis d'Aménager (PA)

Support documents for land development permits — lotissements, campings, public parking areas, and similar projects less common for a freelance architect but occasionally needed (parcel division, small lotissement, land development).

## Usage

```
/permis-amenager [lotissement description: number of lots, common areas, phasing]
```

Examples:
```
/permis-amenager Lotissement de 4 lots, voie commune, notice et checklist
/permis-amenager Permis d'aménager pour un parking public de 60 places
```

**Not for**: filling the CERFA form itself, producing plans, a permis de construire for individual lots (use `/permis-construire`), a déclaration préalable (use `/declaration-prealable`), or a permis de démolir (use `/permis-demolir`).

## Instructions for Claude

### Step 1 — Confirm a PA is required

Read `references/structure-pa.md` for when it applies: lotissements creating voies/espaces communs, camping creation/extension (>6 hébergements or >20 campeurs), public parking (>50 spots), parcs résidentiels de loisirs, sports/motorized-leisure terrains, affouillements/exhaussements >2m and >100m².

### Step 2 — Collect the information

Terrain state (superficie, topographie, végétation, constructions existantes, réseaux), project (nombre de lots, surfaces, destinations, composition d'ensemble, desserte, gestion eaux pluviales), and lot-by-lot data for the recap table.

### Step 3 — Build the requested documents

Read `references/structure-pa.md` for the pièces-à-fournir table (PA1-6, lotissement-specific pieces, conditional pieces) and the PA2 notice de présentation structure (état actuel, projet d'aménagement, insertion environnementale, tableau récapitulatif des lots).

### Step 4 — Generate the files

- Checklist: **.xlsx**.
- Notice de présentation: **.docx**, including the lot recap table.

Naming: `Checklist-PA-[NomProjet].xlsx`, `Notice-PA2-[NomProjet].docx`.

### Step 5 — Report

List which documents were generated and flag missing pieces (plans, études d'impact/hydraulique if thresholds apply) this skill does not produce.

## What this skill does not do

- Does not fill CERFA form 13409*13 (PA sections).
- Does not produce plans (état actuel, projet, réseaux) or specialized studies (impact, hydraulique, sol).

## Reference files

- `references/structure-pa.md` — when a PA applies, pièces-à-fournir tables, and the PA2 notice de présentation structure with the lot recap table.
