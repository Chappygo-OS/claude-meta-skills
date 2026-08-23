---
name: contrat-moe
description: Generates a French architect's full "contrat de maîtrise d'œuvre" (.docx) — either following the Ordre des Architectes' model structure or a custom one, covering the complete ESQ→AOR mission or a partial one. Adapts clauses to project type (new build, renovation, extension, interior fit-out). Use when the user mentions contrat, convention de maîtrise d'œuvre, contrat d'architecte, or "signer un contrat" for a France-based architecture mission.
---

# Contrat de Maîtrise d'Œuvre

The full contractual agreement binding architect and client — 15-20 pages, article-numbered, covering scope, fees, deadlines, insurance, IP, termination, and dispute resolution.

## Usage

```
/contrat-moe [project type, scope, fee mode, key terms]
```

Examples:
```
/contrat-moe Mission complète ESQ→AOR pour construction neuve, forfait 15000€, mode Ordre
/contrat-moe Contrat pour réhabilitation, honoraires 10% du montant travaux, missions ESQ à PRO seulement
```

**Not for**: short/one-off engagements (use `/lettre-mission`), post-signature modifications (use `/avenant-contrat`), or unpaid-invoice follow-up (use `/mise-en-demeure`).

## Instructions for Claude

### Step 1 — Collect the information

Reuse issuer info (nom, SIRET, TVA, N° Ordre, assurances) if already given. Then collect: type de mission (complète ou partielle — préciser les phases), mode de rémunération (forfait / % travaux / temps passé / mixte), taux ou montant, montant prévisionnel des travaux, calendrier prévisionnel, missions complémentaires (OPC, relevé, étude thermique...), contrat type Ordre ou personnalisé, and standard client/project info.

### Step 2 — Identify the project type and adapt clauses

Read `references/adaptations-projet.md` — the clause set differs for construction neuve, réhabilitation/rénovation, extension, and aménagement intérieur (e.g. réhabilitation needs a clause on hidden pre-existing defects; extension needs a threshold check on mandatory architect recourse).

### Step 3 — Build the contract

Read `references/structure-contrat.md` for the full 11-article structure (objet, étendue de la mission with the phase table, obligations, rémunération, délais, propriété intellectuelle, assurances, résiliation, litiges, dispositions diverses) and the mandatory legal disclaimer.

Read `references/cadre-juridique.md` for the legal basis behind each clause (loi 77-2, Code civil, Code de déontologie, etc.) — use it to ground clauses correctly, not to reproduce verbatim in the contract.

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Contrat-MOE-[NomClient]-[Date].docx`. Include the mandatory legal disclaimer on the first page (see `references/structure-contrat.md`) and paraphe markers in the footer of every page.

### Step 5 — Report

Confirm the mission scope (phases included), the fee basis and amount, and remind the user this is a professional template, not a lawyer-validated legal instrument.

## Skill integrations

- **`/devis-architecte`** — the fee proposal typically precedes and mirrors this contract's Article 5.
- **`/avenant-contrat`** — any later change to this contract's scope, fees, or deadlines goes through an avenant, never a rewrite.
- **`/mise-en-demeure`** — invoked if the client stops paying under this contract.

## Reference files

- `references/structure-contrat.md` — the full 11-article contract structure, with example clause language for each.
- `references/adaptations-projet.md` — clause adaptations by project type (neuf, réhabilitation, extension, aménagement intérieur).
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
