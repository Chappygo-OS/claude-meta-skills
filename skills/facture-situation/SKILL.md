---
name: facture-situation
description: Generates a French architect's progress invoice (facture de situation) as a .docx — the most common invoice type mid-mission, based on real cumulative progress by phase, forfait, or hours, with full traceability against every prior invoice. Use when the user mentions facture de situation, situation, avancement, facture intermédiaire, or "note d'honoraires n°X" for an architecture mission.
---

# Facture de Situation

The mid-mission progress invoice — bills the delta between cumulative progress-to-date and everything already invoiced. Traceability against prior invoices is the core of this document; get the arithmetic exactly right.

## Usage

```
/facture-situation [situation number, period, progress by phase/forfait/hours, prior invoices]
```

Examples:
```
/facture-situation Situation n°3, projet Martin, APD à 80%, acompte F-2025-001 et situation n°1 déjà facturés
/facture-situation Facture de situation au temps passé : 24h architecte, 16h dessinateur ce mois
```

**Not for**: the first deposit invoice (use `/facture-acompte`) or the mission-closing invoice (use `/facture-solde`).

## Instructions for Claude

### Step 1 — Collect the information

- Numéro de la situation (ex. Situation n°3)
- Période concernée (ex. "du 01/02/2025 au 28/02/2025" ou "Phase APD")
- Référence du contrat/devis
- Avancement par phase ou prestation (pourcentage réalisé)
- Montants déjà facturés (acompte + situations précédentes) — nécessaire pour calculer le reste à facturer
- Date d'échéance, RIB/IBAN

### Step 2 — Build the progress table

Read `references/structure-facture-situation.md` for the three mode-specific table structures (par phase, forfait global, temps passé) and the cumulative-billing recap block.

### Step 3 — Calculate

Read `references/regles-calcul.md` for the exact formulas:
1. Montant cumulé = montant contractuel × % avancement cumulé
2. À facturer cette situation = montant cumulé − total déjà facturé (toutes factures précédentes)
3. TVA = montant à facturer HT × 0.20 ; TTC = HT + TVA
4. Toujours arrondir au centime, vérifier que TTC = HT + TVA exactement

### Step 4 — Validate before generating

- La somme des "déjà facturé" correspond bien aux factures précédentes
- Le % d'avancement est cohérent (pas de régression par rapport à la situation précédente)
- Le montant à facturer est positif (sinon c'est un avoir, pas une facture de situation)
- Toutes les mentions obligatoires sont présentes (`references/mentions-legales.md`)

### Step 5 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability, or **.xlsx** if the user wants a spreadsheet-style récapitulatif. Number `F-AAAA-NNN`, chronological, no gaps. Name the file `Facture-[F-AAAA-NNN]-[NomClient].docx` (or `Situation-[F-AAAA-NNN]-[NomClient].xlsx`).

### Step 6 — Report

State the amount billed this situation, the cumulative progress, and the running total invoiced-to-date on the mission.

## Skill integrations

- **`/devis-architecte`** — the contract/devis this situation references.
- **`/facture-acompte`** — the deposit deducted from the cumulative total here.
- **`/facture-solde`** — the final invoice closes out everything tracked across situations.

## Reference files

- `references/structure-facture-situation.md` — header, the three billing-mode progress tables, and the cumulative recap block.
- `references/regles-calcul.md` — exact calculation formulas and the pre-generation validation checklist.
- `references/mentions-legales.md` — every mandatory legal mention for devis and factures (shared across the devis-factures family of skills).
