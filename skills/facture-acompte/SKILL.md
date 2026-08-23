---
name: facture-acompte
description: Generates a French architect's deposit invoice (facture d'acompte) as a .docx — a real invoice, not a simple call for funds, carrying every mandatory legal mention. Typically 30% of the total mission fee, billed at contract signature. Use when the user mentions facture d'acompte, acompte, premier versement, or avance for an architecture mission.
---

# Facture d'Acompte

A deposit invoice issued before or at the start of a mission, for a percentage of the total contracted amount. This is a real invoice — it carries every mandatory legal mention, not just an informal request for funds.

## Usage

```
/facture-acompte [devis reference, percentage or amount, trigger event]
```

Examples:
```
/facture-acompte Acompte 30% sur le devis D-2025-001 signé, à la signature du contrat
/facture-acompte Facture d'acompte au démarrage de la phase ESQ, 4500€ HT
```

**Not for**: mid-mission progress billing (use `/facture-situation`) or the final invoice (use `/facture-solde`).

## Instructions for Claude

### Step 1 — Collect the information

- Référence du devis accepté (numéro et date)
- Pourcentage d'acompte (ou montant fixe)
- Événement déclencheur (ex. "à la signature du contrat", "au démarrage de la phase ESQ")
- Date d'échéance de paiement
- RIB / IBAN de l'architecte

Reuse issuer information (nom, SIRET, TVA, N° Ordre, assurance décennale) if already given earlier in the conversation.

### Step 2 — Build the invoice

Read `references/structure-facture-acompte.md` for the exact header, billing table, and payment-conditions block.

### Step 3 — Apply numbering and legal mentions

- Number: `F-AAAA-NNN`, chronological, **no gaps** — this is a legal requirement.
- The deposit is subject to TVA at the same rate as the main service (20%).
- Include every mandatory invoice mention from `references/mentions-legales.md`.

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Facture-[F-AAAA-NNN]-[NomClient].docx`.

### Step 5 — Report

Confirm the amount billed, the due date, and remind the user this deposit will be deducted from later situation/solde invoices.

## Skill integrations

- **`/devis-architecte`** — the signed devis this deposit references.
- **`/facture-situation`** / **`/facture-solde`** — this deposit's amount must be tracked and deducted in every subsequent invoice on the mission.

## Reference files

- `references/structure-facture-acompte.md` — header, billing table, payment-conditions block.
- `references/mentions-legales.md` — every mandatory legal mention for devis and factures (shared across the devis-factures family of skills).
