---
name: devis-architecte
description: Generates a French architect's fee proposal (devis / proposition d'honoraires) as a .docx — forfait global, per-mission-phase (ESQ/APS/APD/PRO/DCE/ACT/VISA/DET/AOR…), and time-and-materials billing modes, combinable. Fee rates, phase weightings, validity and payment schedule come from the user (never assumed). Adapts legal mentions (Code de commerce, CGI, Code des assurances, Code de la consommation) to sole practitioners or firms, private or public clients, B2C or B2B, and includes a client sign-off block. Use when the user mentions devis, proposition d'honoraires, chiffrage mission, or asks "combien facturer" for an architecture mission.
---

# Devis Architecte

A pre-contractual fee proposal for a French architect's mission. It must carry the legally required mentions for the user's situation and becomes binding once the client signs "Bon pour accord". Every fee figure (rate, %, phase split, hourly rate, schedule) is **the architect's own commercial choice** — this skill never supplies one as a standard.

## Usage

```
/devis-architecte [mission description, fee basis, and billing mode]
```

Examples (values supplied by the user):
```
/devis-architecte Mission complète MOE, rénovation maison Martin, travaux estimés 150 000 € HT, honoraires 10 % des travaux répartis par phase
/devis-architecte Devis au temps passé : 40 h architecte à 95 € HT/h, 20 h collaborateur à 55 € HT/h
```

**Not for**: invoicing already-contracted work — once the devis is signed, use `/facture-acompte`, `/facture-situation`, or `/facture-solde`. For a full mission contract, use `/contrat-moe` (the signed devis can be annexed to it).

## Instructions for Claude

**Golden rule**: never invent data. Any missing value appears as `[à préciser]` in the document and is listed in the final report.

### Step 1 — Qualify the issuer and the client (once per conversation)

Read `references/mentions-legales.md` § 0 and ask what you can't infer:
- Issuer: forme d'exercice (EI / micro-entrepreneur / société d'architecture), nom ou dénomination, adresse, SIREN/SIRET, TVA intracom. (or franchise en base), n° d'inscription à l'Ordre, assurance (assureur, n° de contrat, couverture géographique).
- Client type: particulier, professionnel privé, or acheteur public — this changes the mentions (médiateur and possible droit de rétractation for B2C; Chorus Pro and the marché's CCAP for public clients).

### Step 2 — Collect the mission-specific information

Read `references/structure-devis.md` for the full field list. Ask up front, in one grouped question:
- Objet et périmètre (neuf / réhabilitation / extension, surface approximative, mission complète ou partielle, phases incluses).
- Mode de facturation (forfait / par phase / temps passé / combiné).
- **Honoraires**: taux en % du montant des travaux **or** forfait **or** taux horaires — provided by the user. If honoraires en %: montant prévisionnel des travaux HT and whether the fee is re-indexed (at APD, at réception, or not at all — contractual choice).
- **Répartition par phase**: the user's own weightings. If the user has none, you may propose one, labelled "exemple courant, non normatif, à ajuster", and ask them to confirm or modify it — never apply it silently.
- Durée de validité, échéancier de paiement, missions optionnelles — all to ask; no legal default.

### Step 3 — Build the fee table

Use the mode-specific table structures in `references/structure-devis.md`. Modes can combine in one document. Check that phase percentages sum to 100 % and that phase amounts sum exactly to the total (put any rounding cent on the last phase).

### Step 4 — Apply numbering, TVA and legal mentions

- Number: the agency's own devis format if it has one; otherwise propose `D-AAAA-NNN`.
- TVA per `references/mentions-legales.md` § 4: 20 % by default for architect fees; no TVA + mention art. 293 B if the architect is under franchise en base; territoriality if the building is outside metropolitan France.
- Include every mention from `references/mentions-legales.md` §§ 1–2 that applies to this issuer/client profile, and attach/mention the attestation d'assurance.

### Step 5 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Devis-[NUMÉRO]-[NomClient].docx`.

### Step 6 — Report

Confirm total HT/TVA/TTC, validity, payment schedule; list every `[à préciser]` field; remind the user the devis binds only once signed, and that a full MOE mission should be framed by a written contract (`/contrat-moe`).

## Skill integrations

- **`/facture-acompte`** — the natural next document once this devis is signed.
- **`/facture-situation`** / **`/facture-solde`** — reference this devis's number and phase breakdown throughout the mission.
- **`/contrat-moe`** / **`/lettre-mission`** — the written convention required for the engagement; annex the devis.

## Reference files

- `references/structure-devis.md` — field list, the three billing-mode table structures, payment-schedule template, conditions générales checklist.
- `references/mentions-legales.md` — mandatory legal mentions for devis and factures, by issuer and client profile (shared across the devis-factures family of skills).
