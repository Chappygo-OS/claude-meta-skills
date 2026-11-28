---
name: mise-en-demeure
description: Generates a French graduated unpaid-invoice follow-up letter (.docx) for architects — level 1 amicable reminder, level 2 firm reminder, level 3 formal mise en demeure (LRAR, starts statutory interest), level 4 notice of judicial follow-up with the available procedures (injonction de payer, conciliateur, petites créances). Adapts amounts and wording to the client type (particulier/consommateur, professional, public buyer). Use when the user mentions mise en demeure, relance, impayé, facture impayée, recouvrement, or "le client ne paie pas".
---

# Mise en Demeure / Relance Impayés

A graduated 4-level escalation for unpaid invoices. Start at the lowest level that fits the situation and keep a courteous, factual tone — a client relationship is often still ongoing.

## Usage

```
/mise-en-demeure [client type, invoice details, days overdue, prior reminders sent, desired level]
```

Examples:
```
/mise-en-demeure Particulier, facture n° [N°] échue depuis 10 jours, aucune relance — niveau 1
/mise-en-demeure SCI, mise en demeure LRAR du [date] restée sans réponse — niveau 4
```

**Not for**: the invoice itself (use `/facture-situation` or `/facture-solde`) — this skill only handles the follow-up once an invoice is overdue.

## Instructions for Claude

### Step 1 — Collect the information up front

Ask in one grouped message:
- **Type de client** : particulier (consommateur) / professionnel ou personne morale privée / acheteur public — this decides which penalties can be claimed.
- Facture(s) : numéro, date, montant TTC, échéance ; montant déjà réglé éventuel.
- Contrat : date, clause de paiement, taux de pénalité ou d'intérêt prévu.
- Historique des relances (dates, modes) et éventuelle contestation du client (désaccord sur la prestation ≠ simple retard).
- Niveau souhaité et délai accordé.

Never invent amounts, dates, rates or reference numbers — use `[à préciser]`.

### Step 2 — Determine the right level

Read `references/niveaux-relance.md` for the escalation logic and letter templates:

1. **Relance amiable** — shortly after the due date, courteous, email or letter, assumes an oversight.
2. **Relance ferme** — no reply to level 1, firm but non-legal tone, recalls contractual terms, proposes a call or a payment plan.
3. **Mise en demeure** — LRAR, formal demand with a deadline; starts statutory interest (art. 1231-6 and 1344-1 C. civ.) and is the usual prerequisite before going to court.
4. **Suite judiciaire** — last notice announcing the concrete next step, plus a guidance note for the user (not sent to the client) on procedures.

Do not jump levels unless the user explains why (e.g. client openly refuses to pay). If the client **disputes the work**, suggest dialogue, médiation or conciliation ordinale before escalating.

### Step 3 — Calculate what can be claimed (levels 3 and 4)

Read `references/cadre-juridique.md`, section by client type:

- **Professional client**: late-payment penalties due automatically from the due date at the contractual rate (min. 3 × the legal interest rate; if no rate in the contract: ECB rate + 10 points), plus a fixed 40 € recovery indemnity per invoice (art. L441-10, D441-5 C. com.).
- **Consumer client**: no 40 € indemnity, no L441-10 penalties; interest at the legal rate (rate for individuals, published every six months — check the current one) from the date of receipt of the mise en demeure, or a contractual rate if one was agreed. Amicable collection costs cannot be charged to the client.
- **Public buyer**: moratorium interest and the 40 € indemnity are due automatically under the Code de la commande publique; chase the ordonnateur service and, if needed, the comptable public.

```
Intérêts ou pénalités = Montant TTC impayé × Taux annuel × Nombre de jours de retard / 365
Indemnité forfaitaire (client professionnel ou public uniquement) = 40,00 € par facture
```

Show the calculation inputs (rate, start date, days) so the user can check them.

### Step 4 — Build the letter

Use the template for the chosen level in `references/niveaux-relance.md`, with the client-type variant.

### Step 5 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `MiseEnDemeure-[NomClient]-[Date].docx`. For levels 3 and 4, state prominently that the letter must be sent **en lettre recommandée avec accusé de réception (LRAR)** (or by commissaire de justice) and kept with proof of delivery.

### Step 6 — Report

State the level used, the amounts claimed (and their legal basis), the deadline given, remaining `[à préciser]`, and the next level if no payment. Remind the user to reread the letter before sending; for level 4, recommend a lawyer or a commissaire de justice if the amount is significant, and flag the limitation period (2 years against a consumer, 5 years otherwise).

## What this skill does not do

- Does not threaten a procedure the user doesn't actually intend to pursue.
- Does not claim amounts the law excludes for the client type (40 € indemnity or recovery costs against a consumer).
- Does not skip the mise en demeure before a court claim: it is not always a strict legal prerequisite (e.g. injonction de payer), but it starts interest, proves the claim and is expected by judges.

## Skill integrations

- **`/facture-situation`** / **`/facture-solde`** — the unpaid invoice(s) this letter chases.
- **`/contrat-moe`** — persistent non-payment after an unanswered mise en demeure can be contractual grounds for termination (résiliation clause of the contract).

## Reference files

- `references/niveaux-relance.md` — escalation strategy, letter templates for all 4 levels with client-type variants, and the judicial-options guidance note.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
