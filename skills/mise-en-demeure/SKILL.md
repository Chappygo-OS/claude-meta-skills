---
name: mise-en-demeure
description: Generates a French graduated unpaid-invoice follow-up letter (.docx) for architects — level 1 amicable reminder, level 2 formal mise en demeure (LRAR, triggers late-payment interest), or level 3 pre-litigation notice. Calculates late-payment penalties per Code de commerce. Use when the user mentions mise en demeure, relance, impayé, facture impayée, recouvrement, or "le client ne paie pas".
---

# Mise en Demeure / Relance Impayés

A graduated 3-level escalation for unpaid invoices. Always start at the lowest level appropriate to the situation — don't jump straight to pre-litigation language for a first reminder.

## Usage

```
/mise-en-demeure [invoice details, days overdue, prior reminders sent, desired level]
```

Examples:
```
/mise-en-demeure Facture F-2025-004, échue depuis 10 jours, aucune relance envoyée — niveau 1
/mise-en-demeure Facture F-2025-004, mise en demeure du 1er mars restée sans réponse — niveau 3
```

**Not for**: the invoice itself (use `/facture-situation` or `/facture-solde`) — this skill only handles the follow-up once an invoice is already overdue.

## Instructions for Claude

### Step 1 — Determine the right level

Read `references/niveaux-relance.md` for the full escalation logic:

- **Niveau 1 — Relance amiable**: 7-15 days overdue, courteous tone, email or simple letter.
- **Niveau 2 — Mise en demeure formelle**: 15-30 days overdue (or after an unanswered niveau 1), firm/formal/legal tone, sent LRAR (recommandé avec AR) — this is what legally triggers late-payment interest (art. 1231-6 Code civil).
- **Niveau 3 — Pré-contentieux**: 30+ days after an unanswered mise en demeure, very formal, mentions judicial procedure, sent LRAR.

Never skip straight to a harsher level than the situation calls for.

### Step 2 — Collect the information

Facture(s) concernée(s) (numéro, date, montant, échéance), montant total dû (capital + pénalités éventuelles), historique des relances précédentes (dates, modes), niveau de relance souhaité, délai accordé pour le paiement (généralement 8 ou 15 jours).

### Step 3 — Calculate penalties (niveau 2 and 3 only)

```
Pénalités de retard = Montant TTC × (Taux annuel / 365) × Nombre de jours de retard
Indemnité forfaitaire = 40,00 € (fixe, par facture impayée)
```

Legal minimum rate is 3 × the ECB rate; in practice, the contractual rate is often set between 10% and 15% annual.

### Step 4 — Build the letter

Read `references/niveaux-relance.md` for the exact letter structure and phrasing at each level.

### Step 5 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `MiseEnDemeure-[NomClient]-[Date].docx`. For niveau 2 and 3, note prominently that the letter must be sent **LRAR (lettre recommandée avec accusé de réception)**.

### Step 6 — Report

State the level used, the amount claimed (with penalties if applicable), and the deadline given. For niveau 3, remind the user to consult a lawyer before engaging actual judicial proceedings if amounts are significant.

## What this skill does not do

- Does not threaten a procedure the user doesn't actually intend to pursue.
- Does not skip niveau 2 (mise en demeure) before any judicial step — it's a required legal prerequisite.

## Skill integrations

- **`/facture-situation`** / **`/facture-solde`** — the unpaid invoice(s) this letter chases.
- **`/contrat-moe`** — persistent non-payment after an unanswered mise en demeure is contractual grounds for termination (Article 9 of the contract).

## Reference files

- `references/niveaux-relance.md` — full escalation strategy, exact letter templates for all 3 levels, and the penalty calculation formula.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
