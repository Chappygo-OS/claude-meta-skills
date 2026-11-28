---
name: pv-reception
description: Generates the French reception documents for completed construction work as a .docx — "Procès-Verbal de Réception des Travaux" (private works) or, for public works under CCAG-Travaux 2021, the "PV des opérations préalables à la réception" plus the maître d'ouvrage's reception decision — with or without reserves. Reception (art. 1792-6 Code civil) is pronounced by the maître d'ouvrage, contradictorily with the entreprise, and is the starting point of the statutory warranties (parfait achèvement 1 year, bon fonctionnement at least 2 years, décennale 10 years). Use when the user mentions "PV de réception", "réception des travaux", "réception avec/sans réserves", "OPR", or "levée des réserves à la réception". Precision in the wording matters — this is not a casual report.
---

# PV de Réception des Travaux

Reception is the act by which the **maître d'ouvrage** declares that he accepts the work, with or without reserves (art. 1792-6 Code civil). It is pronounced contradictorily with the entreprise; the maître d'œuvre (architect) organises the OPR and advises, but **does not pronounce the reception**. The reception date starts the statutory warranties: get that date and the reserves list exactly right.

## Usage

```
/pv-reception [details of the OPR visit, the lots reviewed, and any defects noted]
```

Examples:
```
/pv-reception Réception sans réserves, marché privé, tous lots, OPR le [date]
/pv-reception Marché public, OPR du [date] lot 03 étanchéité : réserve sur le relevé en acrotère, délai proposé 30 jours
```

**Not for**: routine progress meetings (use `/cr-chantier`) or the ongoing tracker of open reserves after reception (use `/suivi-reserves`, which this skill's reserves table feeds into).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-pv.md` for the full field list, both document variants and the exact clauses before generating anything.

Confirm explicitly with the user, in one grouped question:
1. **Public or private marché** — this decides the document: public (CCAG-Travaux 2021) → *PV des OPR* signed by the maître d'œuvre and the titulaire, then a *décision de réception* by the maître d'ouvrage; private → *PV de réception* signed by the maître d'ouvrage and the entreprise.
2. **Outcome**: without reserves / with reserves / refusal / partial reception (by lot or tranche, only if the marché allows it).
3. **OPR date** and **proposed reception date** (they can differ). The reception date is the trigger for the warranties — never guess it; leave `[à préciser]` if not given.
4. Lots and companies concerned, and the reserves (precise description, location, lot, délai de levée).
5. Whether the marché provides a **retenue de garantie** (to mention it correctly).

If project information was already given earlier in the conversation, reuse it.

### Step 2 — Structure the record

Follow the structure in `references/structure-pv.md`: object and contractual framework, parties, per-lot findings, reserves table, reception decision clause, warranty reminder, signatures, distribution.

Use the exact clauses given in the reference file for the reception decision — do not paraphrase freely, it is the operative clause. Never invent reserves, dates, lot numbers or companies: use `[à préciser]`.

Number reserves `R-[n°]` (continuous across lots) and, if a reserve comes from a CR observation, note its origin (`OBS-xx-yy`) so the chain CR → PV → suivi stays traceable.

### Step 3 — Generate the file

Default output is **.docx**, using the platform's `docx` skill/capability, formatted for signature.

Name the file `PV-Reception-[AAAA-MM-JJ]-[NomProjet].docx` (for public works, the OPR PV may be named `PV-OPR-[AAAA-MM-JJ]-[NomProjet].docx` and the decision `Decision-Reception-[AAAA-MM-JJ]-[NomProjet].docx`).

### Step 4 — Report

State clearly: the reception date used (or that it is still `[à préciser]`), the resulting end dates of the warranties (computed from that date), the number of reserves and their délais, and the next formal step:
- private: each party keeps a signed copy; sending by recommandé avec AR (or remise contre récépissé) is recommended to prove the date, not legally required;
- public: the maître d'ouvrage must notify its decision to the titulaire within 30 days of the OPR PV date (CCAG-Travaux 2021, art. 41.3).

Remind the user that the legal points are general guidance and that the marché documents (CCAP/CCAG/NF P 03-001 if referenced) prevail where they differ.

## What this skill does not do

- Does not decide whether the work merits reception — that decision belongs to the maître d'ouvrage, advised by the maître d'œuvre.
- Does not track reserves after this point — pass them to `/suivi-reserves`.
- Is not legal advice; for a disputed reception (refusal, judicial or tacit reception), refer the user to a lawyer.

## Skill integrations

- **`/cr-chantier`** — the CR history documents the run-up to the OPR; open observations should be checked at the OPR.
- **`/suivi-reserves`** — hand off the reserves table (source = "PV de réception du [date]") and the reception date to seed the tracker.

## Reference files

- `references/structure-pv.md` — field list, private vs public variants, the exact decision clauses, the statutory warranty reminder, retenue de garantie, and the délai de levée rules.
