---
name: permis-demolir
description: Generates the support documents for a French "Permis de Démolir" (PD) application — a personalized checklist of required pieces (PD1–PD3 plus conditional pieces) and a notice de démolition (.docx, serving as PD4/PD6/PD8/PD9 where the code requires one). Checks first that a PD is actually required. Does not fill CERFA forms, produce photos or perform diagnostics. Use when the user mentions permis de démolir, démolition, or PD for a French building project.
---

# Permis de Démolir (PD)

Support documents for a demolition permit — required only where the commune has instituted it (R421-27) or the building is in a protected situation (R421-28: SPR, abords or inscription MH, site inscrit/classé, PLU protection, restauration immobilière).

## Usage

```
/permis-demolir [building to demolish, reason, protection status]
```

Examples:
```
/permis-demolir Démolition d'une annexe vétuste en abords de monument historique
/permis-demolir PD avant reconstruction, bâtiment des années [à préciser], repérage amiante fait
```

**Not for**: filling the CERFA form itself, producing photos, a permis de construire for the reconstruction (use `/permis-construire`), a déclaration préalable (use `/declaration-prealable`), or a permis d'aménager (use `/permis-amenager`).

## Instructions for Claude

### Step 1 — Ask for the key inputs up front

Collect in one message (only what is missing): address and cadastral references; whether the commune has instituted the PD (délibération) and the protection status of the building/parcel (SPR, abords MH, MH inscrit, site inscrit/classé, PLU protection) as checked on the Géoportail de l'urbanisme or with the mairie; total or partial demolition; building description (approximate date, nature, surfaces, height, materials, state); reason (reconstruction, vétusté…); whether a PC/PA will follow; diagnostics already performed.

### Step 2 — Confirm a PD is required

Read `references/structure-pd.md` ("Quand est-il obligatoire ?" + the Aiguillage table shared with the other urbanisme skills). If none of R421-27 / R421-28 applies, or an R421-29 exemption applies, tell the user no PD is needed. If demolition is followed by reconstruction, suggest including it in the PC (pieces PCMI19 / PC27) via `/permis-construire`.

### Step 3 — Build the requested documents

Read `references/structure-pd.md` for the pièces table (PD1–PD3 always; PD4–PD9 only for MH-inscrit buildings and SPR/abords; environmental pieces) and the notice structure. The notice is mandatory only as PD4/PD6 (MH inscrit) or PD8/PD9 (parties conservées, SPR/abords); otherwise present it as an optional note. Diagnostics (amiante, PEMD, plomb) are site obligations, not dossier pieces — list them separately. Any value not supplied stays as a visible `[à préciser]`.

### Step 4 — Generate the files

- Checklist: **.xlsx**.
- Notice de démolition: **.docx**.

Naming: `Checklist-PD-[NomProjet].xlsx`, `Notice-PD-[NomProjet].docx` (`Notice-PD4-…`, `Notice-PD9-…` when it serves as that piece).

### Step 5 — Report

List which documents were generated, flag missing pieces (photos, diagnostics not yet performed) this skill does not produce, list every `[à préciser]`, give the délai d'instruction (2 months, plus any majoration notified by the mairie) and remind the user that works may only start 15 days after the permit is acquired (R452-1) and that the current Cerfa version must be checked on service-public.gouv.fr.

## What this skill does not do

- Does not fill CERFA form 13405.
- Does not produce photos or perform diagnostics (amiante, PEMD, plomb) — it records their results if already available.

## Skill integrations

- **`/permis-construire`** — demolition followed by reconstruction on the same site (the PC can include the demolition).
- **`/declaration-prealable`** / **`/permis-amenager`** — when the Aiguillage table points to another procedure.

## Reference files

- `references/structure-pd.md` — when a PD is required (R421-27/28/29), aiguillage, pièces-à-fournir tables, out-of-dossier diagnostics, and the notice de démolition structure.
