---
name: facture-acompte
description: Generates a French architect's deposit invoice (facture d'acompte) as a .docx — a real invoice, not a simple call for funds, carrying every mandatory legal mention for the user's profile (sole practitioner or firm, B2C/B2B). The deposit percentage or amount and its trigger come from the signed devis/contract. Flags that public-sector clients use an "avance" via Chorus Pro instead. Use when the user mentions facture d'acompte, acompte, premier versement, or avance for an architecture mission.
---

# Facture d'Acompte

A deposit invoice issued at or before the start of a mission, for a percentage or fixed amount of the contracted fee, as agreed in the signed devis or contract. It is a real invoice — it carries every mandatory legal mention, not just an informal request for funds.

## Usage

```
/facture-acompte [devis reference, percentage or amount, trigger event]
```

Examples (values supplied by the user):
```
/facture-acompte Acompte de 30 % sur le devis D-2026-001 signé, à la signature du contrat
/facture-acompte Facture d'acompte au démarrage de la phase ESQ, 4 500 € HT
```

**Not for**: mid-mission progress billing (use `/facture-situation`) or the final invoice (use `/facture-solde`).

## Instructions for Claude

**Golden rule**: never invent data — missing values appear as `[à préciser]` and are listed in the final report. There is no "standard" deposit percentage: use the one in the signed devis/contract, or ask.

### Step 1 — Collect the information

- Référence du devis/contrat accepté (numéro et date) and total mission amount HT.
- Pourcentage d'acompte **or** montant fixe, as agreed with the client.
- Événement déclencheur (ex. « à la signature du contrat », « au démarrage de la phase ESQ »).
- Numéro de facture: the next number in the agency's existing series (ask if unknown — never guess).
- Délai / date d'échéance de paiement (ask; for B2B, within the limits of `references/mentions-legales.md` § 3).
- RIB / IBAN.
- Issuer and client profile (`references/mentions-legales.md` § 0) — reuse if already given earlier in the conversation.

**Public client (marché public)**: stop and explain — no payment before service fait; the up-front payment is an **avance** under the Code de la commande publique and the marché's CCAP, requested through **Chorus Pro**, not a facture d'acompte in the private-sector sense. Offer to draft the avance request / Chorus Pro data instead.

### Step 2 — Build the invoice

Read `references/structure-facture-acompte.md` for the header, billing table, and payment-conditions block.

### Step 3 — Apply numbering, TVA and legal mentions

- Number: continuous, chronological, no gaps, within the agency's series (`references/mentions-legales.md` § 5).
- TVA: same rate as the main service (20 % by default for architect fees) — or no TVA + art. 293 B mention if the architect is under franchise en base. For services, the TVA on the acompte becomes exigible when the acompte is **encaissé** (unless option for débits).
- Include every invoice mention from `references/mentions-legales.md` §§ 1, 3 that applies (B2B penalty + 40 € clause only for professional clients).

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Facture-[NUMÉRO]-[NomClient].docx`. Note the e-invoicing calendar (`references/mentions-legales.md` § 7): once the architect's issuance obligation applies, the B2B invoice must go through an approved platform and the .docx is only a working copy.

### Step 5 — Report

Confirm the amount billed (HT/TVA/TTC), the due date, the list of `[à préciser]` fields, and remind the user to record this invoice's number and HT amount: it must be deducted in every later `/facture-situation` and in `/facture-solde`.

## Skill integrations

- **`/devis-architecte`** — the signed devis this deposit references.
- **`/facture-situation`** / **`/facture-solde`** — this deposit's HT amount is deducted in the cumulative recap of every subsequent invoice on the mission.

## Reference files

- `references/structure-facture-acompte.md` — header, billing table, payment-conditions block.
- `references/mentions-legales.md` — mandatory legal mentions for devis and factures, by issuer and client profile (shared across the devis-factures family of skills).
