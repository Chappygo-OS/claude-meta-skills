---
name: pv-reception
description: Generates a French "Procès-Verbal de Réception des Travaux" (formal handover of completed construction work) as a .docx — with or without reserves. This is a legally binding document that triggers the statutory warranties (parfait achèvement 1 year, biennale 2 years, décennale 10 years) under articles 1792 and following of the Code civil. Use when the user mentions "PV de réception", "réception des travaux", "réception avec/sans réserves", or "OPR". Precision in the wording matters — this is not a casual report.
---

# PV de Réception des Travaux

The reception PV formally records the completion of construction work and starts the clock on France's statutory construction warranties. Get the reception date and the reserves list exactly right — both have direct legal consequences.

## Usage

```
/pv-reception [details of the OPR site visit, the lots reviewed, and any defects noted]
```

Examples:
```
/pv-reception Réception sans réserves du projet Martin, tous les lots terminés le 12 mars
/pv-reception OPR du 3 avril, projet Lilas — réserve sur l'étanchéité du balcon lot 4, délai 30 jours
```

**Not for**: routine progress meetings (use `/cr-chantier`) or the ongoing tracker of open reserves after reception (use `/suivi-reserves`, which this skill's reserves table should feed into).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-pv.md` for the full field list and document structure before generating anything.

Confirm explicitly with the user: the reception type (with reserves / without reserves / partial by lot), the OPR date, and — if different — the effective reception date. This date is the trigger for the legal warranties; do not guess it.

### Step 2 — Structure the record

Follow the structure in `references/structure-pv.md`: object, parties present, per-lot findings, reserves table (if any), the formal reception decision, the mandatory warranty reminder, and signature blocks.

Use the exact legal phrasing given in the reference file for the reception decision (with reserves / without reserves / refusal) — do not paraphrase this section freely, it is the legally operative clause.

### Step 3 — Generate the file

Default output is **.docx**, using the platform's `docx` skill/capability, formatted for signature (signature blocks for maître d'ouvrage, maître d'œuvre, and each entreprise concerned).

Name the file `PV-Reception-[AAAA-MM-JJ]-[NomProjet].docx`.

### Step 4 — Report

State clearly: the reception date used (and therefore when each warranty period ends), whether reserves were recorded, and remind the user this document should be sent by recommandé avec AR (registered mail with acknowledgment of receipt).

## What this skill does not do

- Does not decide whether the work actually merits reception — that judgment call stays with the maître d'œuvre and maître d'ouvrage.
- Does not track reserves after this point — pass them to `/suivi-reserves` for ongoing follow-up.

## Skill integrations

- **`/cr-chantier`** — the CR history for the project typically documents the run-up to this reception.
- **`/suivi-reserves`** — hand off the reserves table from Step 2 to seed the standing tracker.

## Reference files

- `references/structure-pv.md` — full field list, document structure, the exact legal phrasing for each reception outcome, and the statutory warranty reminder text.
