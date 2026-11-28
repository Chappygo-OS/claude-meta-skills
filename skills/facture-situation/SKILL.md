---
name: facture-situation
description: Generates a French architect's progress invoice (facture de situation) as a .docx (or .xlsx recap) — the usual mid-mission invoice, based on real cumulative progress by phase, forfait, or hours, net of every prior invoice (acompte + earlier situations) with full traceability. Adapts legal mentions to the user's profile (B2C/B2B; public clients via Chorus Pro and the marché's CCAP). Use when the user mentions facture de situation, situation, avancement, facture intermédiaire, or "note d'honoraires n°X" for an architecture mission.
---

# Facture de Situation

The mid-mission progress invoice — bills the difference between the cumulative fee earned to date and everything already invoiced (deposit included). Traceability against prior invoices is the core of this document; get the arithmetic exactly right.

## Usage

```
/facture-situation [situation number, period, progress by phase/forfait/hours, prior invoices]
```

Examples (values supplied by the user):
```
/facture-situation Situation n°2, projet Martin, APD à 80 %, acompte F-2026-001 et situation n°1 F-2026-004 déjà facturés
/facture-situation Facture de situation au temps passé : 24 h architecte, 16 h collaborateur ce mois, taux du devis D-2026-003
```

**Not for**: the first deposit invoice (use `/facture-acompte`) or the mission-closing invoice (use `/facture-solde`).

## Instructions for Claude

**Golden rule**: never invent data — missing values appear as `[à préciser]` and are listed in the final report. Phase amounts, hourly rates and progress percentages come from the user's contract and own assessment.

### Step 1 — Collect the information

- Numéro de la situation and numéro de facture (next in the agency's series — ask if unknown).
- Période concernée (ex. « du 01/02/2026 au 28/02/2026 » ou « Phase APD »).
- Référence du contrat/devis, with the contractual amount per phase (or forfait, or hourly rates).
- Avancement **cumulé** par phase ou prestation (% réalisé à date), or hours for the period (time-and-materials).
- **Every prior invoice** on the mission: numéro, date, type, montant HT (acompte, situations, any avoir).
- How the contract deducts the acompte, if stated (default rule: global cumulative deduction — see `references/regles-calcul.md`).
- Date d'échéance, RIB/IBAN; issuer and client profile (`references/mentions-legales.md` § 0) — reuse if already given.

**Public client**: the document is a *demande de paiement d'acompte* submitted through Chorus Pro, following the marché's CCAP and the CCAG it refers to (CCAG-MOE 2021 art. 11: monthly acomptes stating the cumulative amount since the start; CCAG-PI 2021 for some study contracts). The avance is recovered (remboursée) according to the CCAP, not deducted like a private deposit. Ask for the CCAP terms rather than assuming.

### Step 2 — Build the progress table

Read `references/structure-facture-situation.md` for the three mode-specific tables (par phase, forfait global, temps passé) and the cumulative-billing recap block.

### Step 3 — Calculate

Apply `references/regles-calcul.md` exactly:
1. Montant cumulé acquis = Σ (montant contractuel de la phase × % avancement cumulé), each line rounded to the cent.
2. Net HT de la situation = montant cumulé acquis − total HT déjà facturé (acompte + situations précédentes − avoirs).
3. TVA = arrondi(net HT × taux, 2) — or none under franchise en base; TTC = HT + TVA.

### Step 4 — Validate before generating

Run the checklist in `references/regles-calcul.md` (sum of prior invoices, no regression of progress, positive net amount, mentions). If the net amount is zero or negative because the deposit is not yet absorbed, **do not issue an invoice or an avoir** — tell the user nothing is due yet.

### Step 5 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability, or **.xlsx** if the user wants a spreadsheet-style recap. Name the file `Facture-[NUMÉRO]-[NomClient].docx` (or `Situation-[NUMÉRO]-[NomClient].xlsx`). Mind the e-invoicing calendar (`references/mentions-legales.md` § 7).

### Step 6 — Report

State the net amount billed this situation (HT/TVA/TTC), the cumulative progress, the running total invoiced to date on the mission, the remaining amount to invoice, and the `[à préciser]` fields.

## Skill integrations

- **`/devis-architecte`** — the contract/devis this situation references.
- **`/facture-acompte`** — the deposit deducted in the cumulative recap here.
- **`/facture-solde`** — the final invoice closes out everything tracked across situations.

## Reference files

- `references/structure-facture-situation.md` — header, the three billing-mode progress tables, and the cumulative recap block.
- `references/regles-calcul.md` — exact calculation formulas and the pre-generation validation checklist.
- `references/mentions-legales.md` — mandatory legal mentions for devis and factures, by issuer and client profile (shared across the devis-factures family of skills).
