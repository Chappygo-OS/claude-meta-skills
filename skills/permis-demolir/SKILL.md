---
name: permis-demolir
description: Generates the support documents for a French "Permis de Démolir" (PD) application — a personalized checklist of required pieces and the PD4 notice de démolition (.docx). Does not fill CERFA forms or produce photos. Use when the user mentions permis de démolir, démolition, or PD for a French building project.
---

# Permis de Démolir (PD)

Support documents for a demolition permit — required when the commune has instituted one, or the building sits in a protected zone.

## Usage

```
/permis-demolir [building to demolish, reason, zone status]
```

Examples:
```
/permis-demolir Démolition d'une annexe vétuste, périmètre monument historique
/permis-demolir PD pour reconstruction, bâtiment de 1960, diagnostic amiante fait
```

**Not for**: filling the CERFA form itself, producing photos, a permis de construire for the reconstruction (use `/permis-construire`), a déclaration préalable (use `/declaration-prealable`), or a permis d'aménager (use `/permis-amenager`).

## Instructions for Claude

### Step 1 — Confirm a PD is required

Read `references/structure-pd.md` for when it's obligatory (commune-instituted, site patrimonial remarquable, abords de monuments historiques, site classé/inscrit, or périmètre PLU de protection du patrimoine). Note: it can be folded into a `/permis-construire` dossier if demolition is followed by reconstruction on the same application.

### Step 2 — Collect the information

Building description (address, cadastral references, approximate construction date, nature, surfaces, height, materials, general state), demolition motives (reconstruction, insalubrité, vétusté), realization conditions (method, waste handling, neighbor precautions, schedule), and diagnostics performed (amiante if pre-1997, plomb if pre-1949, déchets if >1000m²).

### Step 3 — Build the requested documents

Read `references/structure-pd.md` for the pièces-à-fournir table (PD1-4, conditional pieces) and the PD4 notice de démolition structure (4 sections: description du bâtiment, motifs, conditions de réalisation, diagnostics).

### Step 4 — Generate the files

- Checklist: **.xlsx**.
- Notice de démolition: **.docx**.

Naming: `Checklist-PD-[NomProjet].xlsx`, `Notice-PD4-[NomProjet].docx`.

### Step 5 — Report

List which documents were generated, and flag missing pieces (photos, diagnostics not yet performed) this skill does not produce.

## What this skill does not do

- Does not fill CERFA form 13405.
- Does not produce photos or perform diagnostics (amiante, plomb, déchets) — it records their results if already available.

## Reference files

- `references/structure-pd.md` — when a PD is required, pièces-à-fournir tables, and the PD4 notice de démolition structure.
