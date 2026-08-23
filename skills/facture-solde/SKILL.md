---
name: facture-solde
description: Generates a French architect's final invoice (facture de solde) as a .docx — closes out a mission, reconciling the full contracted amount (plus any avenant adjustments) against every prior invoice, and states the remaining balance due. Use when the user mentions facture de solde, solde, facture finale, dernière facture, or clôture mission.
---

# Facture de Solde

The last invoice on a mission — reconciles the definitive contracted amount against everything already billed, and states what's left to pay. Get the reconciliation arithmetic right; this document formally closes the billing relationship for the mission.

## Usage

```
/facture-solde [contract reference, completion date, final amount, list of prior invoices]
```

Examples:
```
/facture-solde Solde du projet Martin, réception le 20/06, montant définitif 16 200€ (honoraires 10% sur travaux réévalués), 3 factures précédentes
/facture-solde Facture de solde, avenant n°1 signé pour mission OPC complémentaire 2000€
```

**Not for**: the deposit invoice (use `/facture-acompte`) or a mid-mission progress invoice (use `/facture-situation`).

## Instructions for Claude

### Step 1 — Collect the information

- Référence du contrat/devis
- Date de réception des travaux (ou date d'achèvement de la mission)
- Montant contractuel total HT
- Liste de toutes les factures précédentes (acompte + situations) avec leurs montants HT
- Ajustements éventuels (avenants, travaux supplémentaires, régularisation si honoraires en % du montant définitif des travaux)
- Date d'échéance, RIB/IBAN

### Step 2 — Build the reconciliation

Read `references/structure-facture-solde.md` for the mission recap table, the adjustments section (avenants, montant travaux définitif vs. prévisionnel), the full invoicing history table, and the balance calculation.

### Step 3 — Calculate and validate

Read `references/regles-calcul.md`. Before generating:
- Toutes les factures précédentes sont listées et leurs montants vérifiés
- Le montant définitif est justifié (avenant ou ajustement du montant des travaux)
- Le solde est positif — s'il est négatif, c'est un trop-perçu : générer un avoir, pas une facture de solde
- La somme (déjà facturé + solde) = montant total définitif

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Number `F-AAAA-NNN`, chronological, no gaps. Name the file `Facture-[F-AAAA-NNN]-[NomClient].docx`. Include the visible mention **"FACTURE DE SOLDE — DERNIÈRE FACTURE DE LA MISSION"** and the closing clause from `references/structure-facture-solde.md`.

### Step 5 — Report

State the final balance TTC due, confirm the mission total reconciles, and remind the user no further invoice will be issued absent a new signed avenant.

## Skill integrations

- **`/devis-architecte`** — the original contracted amount this solde reconciles against.
- **`/facture-acompte`** / **`/facture-situation`** — every prior invoice on the mission must appear in this invoice's history table.

## Reference files

- `references/structure-facture-solde.md` — mission recap, adjustments section, invoicing history table, balance calculation, and closing clause.
- `references/regles-calcul.md` — exact formulas and the pre-generation validation checklist.
- `references/mentions-legales.md` — every mandatory legal mention for devis and factures (shared across the devis-factures family of skills).
