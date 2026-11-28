---
name: declaration-prealable
description: Generates the support documents for a French "Déclaration Préalable" (DP) application — a personalized checklist of required pieces (DP1–DP11) and a notice descriptive (.docx, mandatory as piece DP11 in secteur protégé). Checks first that a DP (not a PC, PA or PD) is the right procedure. Does not fill CERFA forms or produce plans/photos. Use when the user mentions déclaration préalable, DP, DPMI, petits travaux, extension, piscine, clôture, or ravalement for a French building project.
---

# Déclaration Préalable (DP)

Support documents for smaller projects that only require a Déclaration Préalable rather than a full Permis de Construire — a lighter dossier, but still needs a proper checklist and, often, a notice.

## Usage

```
/declaration-prealable [nature des travaux : ravalement, clôture, extension, piscine..., surfaces, secteur protégé ou non]
```

Examples:
```
/declaration-prealable Ravalement de façade avec changement de couleur, en abords de monument historique
/declaration-prealable Extension de [surface] m² en zone U d'un PLU, checklist et notice
```

**Not for**: filling the CERFA form itself, producing plans/photos, a permis de construire (use `/permis-construire` if the project exceeds DP thresholds), a permis de démolir (use `/permis-demolir`), or a permis d'aménager (use `/permis-amenager`).

## Instructions for Claude

### Step 1 — Ask for the key inputs up front

Collect in one message (only what is missing):
- **Nature des travaux** (extension, abri, piscine, modification de façade, menuiseries, clôture, ravalement, changement de destination, division…).
- **Surfaces**: emprise au sol and surface de plancher **existantes** and **créées**; total after works; height.
- **Zone du PLU/PLUi** (zone U or not) as read for the parcel on the Géoportail de l'urbanisme — never assume it.
- **Secteur protégé**: SPR, abords de monument historique, site classé/inscrit, immeuble protégé par le PLU; and whether the commune has made clôtures or ravalement subject to DP by délibération.
- **État existant** (materials, colours) and **état projeté**.

### Step 2 — Confirm a DP actually applies

Use the "Aiguillage" table in `references/structure-dp.md` (shared with the three other urbanisme skills). Typical traps: the 40 m² threshold applies only to **extensions in zone U** of a PLU; an extension that brings the total above 150 m² needs a PC with an architect; clôtures and ravalement need a DP only in protected sectors or where the commune decided so; a lotissement with voies/espaces communs needs a PA. If no formality or another procedure applies, say so and point to the right skill.

### Step 3 — Identify the secteur-protégé consequences

In SPR / abords MH / site classé: délai porté en principe à 2 mois, avis de l'ABF, more paper copies, and the notice becomes mandatory as **DP11** (matériaux et modalités d'exécution).

### Step 4 — Build the requested documents

Read `references/structure-dp.md` for the Cerfa (16702 for constructions/travaux, 16703 for aménagements — they replaced 13703/13404), the DP1–DP11 pieces with the condition triggering each one, the notice structure, and the common-case patterns. Tick only the pieces the inputs trigger. Any value not supplied by the user stays as a visible `[à préciser]` placeholder — never invent surfaces, colours or PLU rules.

### Step 5 — Generate the files

- Checklist: **.xlsx**.
- Notice descriptive: **.docx**.

Naming: `Checklist-DP-[NomProjet].xlsx`, `Notice-DP-[NomProjet].docx` (`Notice-DP11-[NomProjet].docx` when it serves as piece DP11).

### Step 6 — Report

List which documents were generated, flag missing pieces (plans, photos) this skill does not produce, list every `[à préciser]`, give the délai d'instruction, and remind the user to check the PLU rules for the parcel on the Géoportail de l'urbanisme and the current Cerfa version on service-public.gouv.fr. The non-opposition is valid 3 years (prorogeable 2 × 1 year) and must be displayed on site (2-month third-party appeal period).

## What this skill does not do

- Does not fill CERFA forms 16702 or 16703 (formerly 13703 / 13404).
- Does not produce plans, photos, or technical studies.
- Does not handle projects that exceed DP thresholds — redirect to `/permis-construire` or `/permis-amenager`.

## Skill integrations

- **`/permis-construire`** — when the Aiguillage table shows the project needs a PC.
- **`/permis-amenager`** — lotissement with voies/espaces communs or in a protected sector.
- **`/permis-demolir`** — demolition subject to permit.

## Reference files

- `references/structure-dp.md` — aiguillage DP/PC/PA/PD, regulatory frame (Cerfa, délais, validity, recours), pièces-à-fournir table with triggers, the DP notice structure, and common-case patterns.
