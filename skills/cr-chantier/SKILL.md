---
name: cr-chantier
description: Generates a French "Compte Rendu de Réunion de Chantier" (construction-site meeting minutes) as a professional .docx — attendees, per-lot progress, decisions taken, observations/non-conformities, next-step planning. Works for any project type (housing, ERP, tertiary, individual house, new build or renovation, public or private works). Use when the user mentions "compte rendu", "CR de chantier", "réunion de chantier", "CR n°X", or pastes raw meeting notes to structure. Missing information is shown as visible placeholders, never invented.
---

# CR de Chantier

The site-meeting minutes are the maître d'œuvre's (or OPC's) central written record of a construction project. Written in French after each site meeting (often weekly, but the cadence is set by the contract). It is evidence of what was observed and decided; its exact contractual weight depends on the marché documents (CCAP, CCAG-Travaux 2021 for public works, NF P 03-001 if the private marché refers to it) — see `references/structure-cr.md`.

## Usage

```
/cr-chantier [raw meeting notes, or dictated recap of the site meeting]
```

Examples:
```
/cr-chantier Réunion de chantier n°12 ce matin, projet [nom], présents : MOE, lot 02 gros œuvre, lot 05 plâtrerie...
/cr-chantier CR n°15, réhabilitation de bureaux, curage terminé, reprise des planchers en cours...
```

**Not for**: one-off site visits outside a scheduled meeting (use `/rapport-visite-chantier`), the OPR or the formal reception (use `/pv-reception`), or the standing table of open reserves/observations (use `/suivi-reserves`).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-cr.md` for the full list of fields to collect and the exact document structure before generating anything.

Ask up front, in one short grouped question, only what is missing and cannot be inferred:
- project identification (name, site address, maître d'ouvrage, maître d'œuvre);
- meeting number and date;
- **public or private marché**, and whether the marché documents set a contestation period for CRs (to word the closing mention — never assume one).

If project information was already given earlier in the conversation, reuse it without asking again. The progress details can come from the raw notes.

### Step 2 — Structure the record

Restructure whatever the user gives you — raw notes, a dictated recap, a rough list — into the 8-section structure in `references/structure-cr.md`: identification, attendance, per-lot progress, decisions taken, observations and non-conformities, forward planning, photo references, and distribution list.

Rules:
- Use the lots, companies and names **exactly as the user gives them**. Never add lots, percentages, dates or companies that were not stated.
- If information for a section is missing, write the visible placeholder `[à préciser]` rather than inventing it, and list what is outstanding after generating.
- Before reception, defects noted in a CR are **observations / non-conformités**, not "réserves" in the legal sense (réserves are formulated at reception, art. 1792-6 Code civil). Number them `OBS-[n° CR]-[n°]` so `/suivi-reserves` can track them.
- Carry forward open items from the previous CR if the user provides it (status: soldé / en cours / non traité).

### Step 3 — Generate the file

Default output is **.docx**, using the platform's `docx` skill/capability. If the user asks for `.pdf`, use the `pdf` capability instead.

Name the file `CR-[AAAA-MM-JJ]-[NomProjet].docx` (e.g. `CR-2026-03-12-Extension-Ecole.docx`).

Close with the contestation mention chosen in Step 1 (wording options in `references/structure-cr.md`). Do not present it as a legal rule: no statute sets a general deadline for contesting a CR.

### Step 4 — Report

Summarize which lots were covered, how many decisions and observations were logged, and list every `[à préciser]` placeholder still needing input.

## Skill integrations

- **`/rapport-visite-chantier`** — for an intermediate site visit outside the meeting cadence.
- **`/suivi-reserves`** — observations logged in section 5 can be handed over to the tracker (source = "CR n°X").
- **`/planning-chantier`** — per-lot progress and delays reported here are the input for recalculating the schedule.
- **`/pv-reception`** — once the works are complete, the last CRs precede the OPR and the reception.

## Reference files

- `references/structure-cr.md` — field list, the 8-section document structure, closing-mention options, and a worked example.
