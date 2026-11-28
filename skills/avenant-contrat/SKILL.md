---
name: avenant-contrat
description: Generates a French architect's "avenant" (.docx) — a formal amendment, signed by both parties, to an existing contrat de maîtrise d'œuvre or lettre de mission, covering scope extensions, fee changes, program changes, delay adjustments, or newly discovered site conditions. Always references the original contract explicitly and flags public-procurement limits when the client is a public buyer. Use when the user mentions avenant, modifier le contrat, extension de mission, supplément d'honoraires, or prolongation.
---

# Avenant au Contrat

A formal amendment to an existing engagement — never a silent renegotiation. A contract can only be modified with both parties' consent (art. 1193 Code civil): every avenant explicitly references the original contract and states exactly what changes, with its financial and schedule impact.

## Usage

```
/avenant-contrat [original contract reference, what's changing, why]
```

Examples:
```
/avenant-contrat Avenant n°1 au contrat du [date], ajout d'une mission d'étude thermique
/avenant-contrat Démolition a révélé une charpente à reprendre, avenant pour études complémentaires
```

**Not for**: the original engagement (use `/contrat-moe` or `/lettre-mission`) or unpaid-invoice follow-up (use `/mise-en-demeure`).

## Instructions for Claude

### Step 1 — Collect the information up front

Ask in one grouped message: type de document initial (contrat ou lettre de mission), date et référence, **type de client** (particulier / professionnel / acheteur public), numéro de l'avenant (séquentiel — n°1, n°2...), objet et justification de la modification, clauses modifiées (ancien vs. nouveau texte), impact financier (ou absence d'impact), impact sur les délais, TVA applicable.

Never invent amounts, dates or percentages — use `[à préciser]`.

### Step 2 — Check the client-type constraints

- **Particulier / professionnel privé**: freedom of contract, but both parties must sign; with a consumer, do not slip in new clauses that would be abusive (e.g. disproportionate penalties).
- **Acheteur public**: the avenant is a "modification du marché" governed by the Code de la commande publique (art. R2194-1 to R2194-9 — à vérifier) — it cannot change the nature of the contract, and increases are capped depending on the legal ground invoked. Tell the user the buyer must validate the legal basis and the signing authority, and use the buyer's template if one exists. In public MOE contracts the fee is usually made final by avenant after the APD (check the marché's CCAP).

### Step 3 — Build the amendment

Read `references/structure-avenant.md` for the 6-article structure (objet, rappel du contexte, modifications apportées as a before/after table, incidence financière, incidence sur les délais, dispositions inchangées) and example phrasing for common triggers.

Read `references/cadre-juridique.md` for the shared legal framework.

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Avenant-[N]-[NomClient]-[Date].docx`.

### Step 5 — Report

Confirm what changed, the new total contract amount, any delay impact, and remaining `[à préciser]`. Remind the user: get this signed **before** performing the additional work it covers, reread it before signature; the Ordre des architectes (CNOA) publishes an avenant model for comparison.

## What this skill does not do

- Does not rewrite the original contract — every unmodified clause stays in force as-is (state this explicitly in the closing article).
- Does not skip numbering — avenants are sequential and each must be self-contained (understandable without re-reading the original contract).

## Skill integrations

- **`/contrat-moe`** / **`/lettre-mission`** — the original engagement this avenant modifies.
- **`/facture-situation`** — a fee-changing avenant changes the contractual total used in progress-invoice calculations.

## Reference files

- `references/structure-avenant.md` — the 6-article structure, before/after modification table, and financial-impact block.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
