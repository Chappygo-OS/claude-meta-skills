---
name: permis-amenager
description: Generates the support documents for a French "Permis d'Aménager" (PA) application — a personalized checklist of required pieces (PA1–PA16) and the PA2 notice de présentation (.docx), including the lot recap table for lotissements. Checks first that a PA (not a DP, PC or PD) is the right procedure. Does not fill CERFA forms or produce plans. Use when the user mentions permis d'aménager, lotissement, PA, or aménagement terrain for a French land development project.
---

# Permis d'Aménager (PA)

Support documents for land development permits — lotissements with voies/espaces communs, campings, parkings ouverts au public, and similar projects. Less common for a freelance architect but occasionally needed (small lotissement, division in a protected sector, landscape-scale earthworks).

## Usage

```
/permis-amenager [project: number of lots, common areas, terrain surface, protection status, phasing]
```

Examples:
```
/permis-amenager Lotissement de [n] lots avec voie commune, notice et checklist
/permis-amenager Permis d'aménager pour une aire de stationnement ouverte au public de [n] places
```

**Not for**: filling the CERFA form itself, producing plans, a permis de construire for individual lots (use `/permis-construire`), a déclaration préalable (use `/declaration-prealable`), or a permis de démolir (use `/permis-demolir`).

## Instructions for Claude

### Step 1 — Ask for the key inputs up front

Collect in one message (only what is missing): nature of the aménagement (lotissement, camping, parking, affouillement/exhaussement…); terrain surface and cadastral references; for a lotissement: maximum number of lots, voies/espaces/équipements communs, maximum surface de plancher, phasing, future management of common areas; for parking/earthworks: number of spaces, height/depth and surface; secteur protégé (SPR, abords MH, site classé) and other constraints (PPR, SIS, Natura 2000, OAP) as read for the parcel on the Géoportail de l'urbanisme; whether constructions or demolitions are included.

### Step 2 — Confirm a PA is required

Read `references/structure-pa.md` ("Quand est-il nécessaire ?" + the Aiguillage table shared with the other urbanisme skills). Typical traps: a lotissement **without** voies/espaces communs and outside protected sectors is a DP (Cerfa 16703); parking of 10–49 spaces is a DP; affouillements/exhaussements > 2 m need a PA only from 2 ha (from 100 m² in protected sectors). If another procedure applies, say so and point to the right skill. For a lotissement on more than 2 500 m² of terrain, state that an architect or paysagiste concepteur is mandatory (R441-4-2).

### Step 3 — Build the requested documents

Read `references/structure-pa.md` for the Cerfa (16297, separate from the PC form), the pièces table (PA1–PA4 always; PA5–PA12 for lotissements; PA13–PA16 by situation), and the PA2 notice structure (état initial + the questions of the official notice + lot recap table using surface de plancher, not SHAB). Tick only the pieces the inputs trigger; mark uncertain ones "à vérifier". Any value not supplied stays as a visible `[à préciser]` — never invent lot surfaces, numbers or PLU rules.

### Step 4 — Generate the files

- Checklist: **.xlsx**.
- Notice de présentation: **.docx**, including the lot recap table.

Naming: `Checklist-PA-[NomProjet].xlsx`, `Notice-PA2-[NomProjet].docx`.

### Step 5 — Report

List which documents were generated, flag missing pieces (plans, étude d'impact or dispense, other studies) this skill does not produce, list every `[à préciser]`, give the délai d'instruction (3 months, plus any majoration notified by the mairie), and remind the user to check PLU/OAP rules on the Géoportail de l'urbanisme and the current Cerfa version on service-public.gouv.fr.

## What this skill does not do

- Does not fill CERFA form 16297.
- Does not produce plans (état actuel, composition d'ensemble, réseaux) or specialized studies (étude d'impact, étude de sols, dossier loi sur l'eau).

## Skill integrations

- **`/permis-construire`** — permits for the constructions on each lot once the PA is granted.
- **`/declaration-prealable`** — lotissements/divisions without common areas, smaller parkings or earthworks.
- **`/permis-demolir`** — demolitions on the terrain (can also be included in the PA).

## Reference files

- `references/structure-pa.md` — when a PA applies (R421-19 to R421-22), aiguillage, pièces-à-fournir tables, and the PA2 notice de présentation structure with the lot recap table.
