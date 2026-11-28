---
name: facture-solde
description: Generates a French architect's final invoice (facture de solde) as a .docx — closes out a mission by reconciling the definitive fee (initial amount + signed avenants + any adjustment the contract provides for) against every prior invoice (acompte + situations), and states the remaining balance due. Adapts legal mentions to the user's profile; flags that public contracts close through the décompte général (CCAG-MOE 2021) via Chorus Pro. Use when the user mentions facture de solde, solde, facture finale, dernière facture, or clôture mission.
---

# Facture de Solde

The last invoice on a mission — reconciles the definitive fee against everything already billed and states what is left to pay. Get the reconciliation arithmetic right; this document formally closes the billing for the mission.

## Usage

```
/facture-solde [contract reference, completion date, final amount, list of prior invoices]
```

Examples (values supplied by the user):
```
/facture-solde Solde du projet Martin, réception le 20/06/2026, honoraires réajustés au coût définitif des travaux comme prévu au contrat, 3 factures précédentes
/facture-solde Facture de solde, avenant n°1 signé pour mission OPC complémentaire de 2 000 € HT
```

**Not for**: the deposit invoice (use `/facture-acompte`) or a mid-mission progress invoice (use `/facture-situation`).

## Instructions for Claude

**Golden rule**: never invent data — missing values appear as `[à préciser]` and are listed in the final report.

### Step 1 — Collect the information

- Référence du contrat/devis and montant contractuel initial HT (by phase if applicable).
- Date de réception des travaux, or date d'achèvement of the mission if it ends earlier (partial mission, résiliation).
- **Every prior invoice** on the mission: numéro, date, type, montant HT (acompte, situations, avoirs).
- Signed **avenants** (numéro, date, objet, montant HT).
- **Fee adjustment**: only if the contract provides one (e.g. fee re-indexed on the definitive works cost, or forfait arrêté à l'APD). Ask for the contractual clause; never apply an adjustment by default.
- Numéro de facture (next in the agency's series), date d'échéance, RIB/IBAN; issuer and client profile (`references/mentions-legales.md` § 0).

**Public client**: the closing step is the **projet de décompte final** then the **décompte général** (CCAG-MOE 2021 art. 11.7–11.8, or the CCAG/CCAP of the marché), submitted through Chorus Pro, with the avance fully recovered. Prepare the figures in that frame and ask for the CCAP terms rather than producing a private-style "facture de solde".

### Step 2 — Build the reconciliation

Read `references/structure-facture-solde.md` for the mission recap table, the adjustments section, the full invoicing history table, and the balance calculation.

### Step 3 — Calculate and validate

Apply `references/regles-calcul.md`. Before generating:
- Every prior invoice is listed and its HT amount checked.
- Every change to the initial amount is justified (signed avenant or contractual adjustment clause).
- The balance is positive — if negative, it is a trop-facturé: issue an **avoir**, not a facture de solde.
- Déjà facturé + solde = montant total définitif, to the cent.

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Facture-[NUMÉRO]-[NomClient].docx`. Include the visible mention **"FACTURE DE SOLDE — DERNIÈRE FACTURE DE LA MISSION"** and the closing clause from `references/structure-facture-solde.md` (adapt or drop it if the user does not want it). Mind the e-invoicing calendar (`references/mentions-legales.md` § 7).

### Step 5 — Report

State the final balance (HT/TVA/TTC) due, confirm the mission total reconciles, list any invoices still unpaid (the solde is computed on amounts invoiced, not on amounts received), list the `[à préciser]` fields, and remind the user that no further invoice should be issued without a new signed avenant.

## Skill integrations

- **`/devis-architecte`** — the original contracted amount this solde reconciles against.
- **`/facture-acompte`** / **`/facture-situation`** — every prior invoice on the mission must appear in this invoice's history table.
- **`/avenant-contrat`** — the source of any change to the contracted amount.
- **`/mise-en-demeure`** — if the solde (or earlier invoices) remain unpaid.

## Reference files

- `references/structure-facture-solde.md` — mission recap, adjustments section, invoicing history table, balance calculation, closing clause.
- `references/regles-calcul.md` — exact formulas and the pre-generation validation checklist.
- `references/mentions-legales.md` — mandatory legal mentions for devis and factures, by issuer and client profile (shared across the devis-factures family of skills).
