---
name: devis-architecte
description: Generates a French architect's fee proposal (devis) as a .docx — supports forfait global, per-mission-phase (ESQ/APS/APD/PRO/DCE/ACT/VISA/DET/AOR), and time-and-materials billing modes, combinable. Includes every mandatory legal mention (Code de commerce, CGI) and a client sign-off block. Use when the user mentions devis, proposition d'honoraires, chiffrage mission, or asks "combien facturer" for an architecture mission.
---

# Devis Architecte

A pre-contractual fee proposal for a French architect's mission — must carry every legally required mention and become binding once the client signs "Bon pour accord".

## Usage

```
/devis-architecte [mission description, fee basis, and billing mode]
```

Examples:
```
/devis-architecte Mission complète MOE pour la rénovation Martin, travaux estimés 150 000€, honoraires 10% par phase
/devis-architecte Devis au temps passé : 40h architecte à 95€/h, 20h dessinateur à 55€/h
```

**Not for**: invoicing already-contracted work — once the devis is signed, use `/facture-acompte`, `/facture-situation`, or `/facture-solde` depending on the billing moment.

## Instructions for Claude

### Step 1 — Collect the issuer information (once per conversation)

Reuse if already given earlier: nom/raison sociale, adresse, SIRET, n° TVA intracommunautaire, n° d'inscription à l'Ordre des architectes, assurance décennale (compagnie + n° de police).

### Step 2 — Collect the mission-specific information

Read `references/structure-devis.md` for the full field list and document structure. Key inputs: client info, objet du devis, mode de facturation (forfait / par phase / temps passé / combiné), détail des prestations, montant estimé des travaux (si honoraires en %), durée de validité (défaut 3 mois), conditions de paiement, missions optionnelles.

### Step 3 — Build the fee table

Use the mode-specific table structure in `references/structure-devis.md` (forfait global, by mission phase with the 9 standard French phases, or time-and-materials). Modes can combine in one document.

### Step 4 — Apply numbering and legal mentions

- Number: `D-AAAA-NNN`, chronological. Ask the user for the next number if it can't be inferred from context.
- TVA: 20% (prestations intellectuelles). `TVA = HT × 0.20`, `TTC = HT × 1.20`, round to the cent.
- Include every mandatory mention listed in `references/mentions-legales.md` — devis section.

### Step 5 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Devis-[D-AAAA-NNN]-[NomClient].docx`.

### Step 6 — Report

Confirm the total HT/TVA/TTC, the validity period, and remind the user this becomes binding only once the client signs.

## Skill integrations

- **`/facture-acompte`** — the natural next document once this devis is signed.
- **`/facture-situation`** / **`/facture-solde`** — reference this devis's number and phase breakdown throughout the mission.

## Reference files

- `references/structure-devis.md` — full field list, the three billing-mode table structures, payment schedule example, and mandatory conditions générales.
- `references/mentions-legales.md` — every mandatory legal mention for devis and factures (shared across the devis-factures family of skills).
