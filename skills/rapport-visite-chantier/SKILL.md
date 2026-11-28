---
name: rapport-visite-chantier
description: Generates a French "Rapport de Visite de Chantier" (construction-site visit report) as a .docx — a lighter document than the meeting CR, used for one-off site visits between scheduled meetings (progress checks, verifying an observation or a reserve, investigating a problem). Works for any project type, new build or renovation, public or private works. Use when the user mentions "rapport de visite", "visite de chantier", "note de visite", or "constat de chantier".
---

# Rapport de Visite de Chantier

A shorter, more targeted document than `/cr-chantier` — written after an individual site visit rather than a collective meeting, focused on what was checked and what needs to happen next. It is a unilateral record by its author (usually the maître d'œuvre): useful as evidence, but it is not contradictory and takes no decision binding the parties.

## Usage

```
/rapport-visite-chantier [what you observed during the visit, and why you went]
```

Examples:
```
/rapport-visite-chantier Passé sur le chantier ce matin pour vérifier l'observation OBS-12-03 sur l'étanchéité, toujours pas reprise
/rapport-visite-chantier Visite de contrôle de l'avancement, le lot électricité a commencé ses saignées au R+1
```

**Not for**: the site meeting (use `/cr-chantier`), the OPR or the formal reception (use `/pv-reception`), or the standing table of open reserves/observations (use `/suivi-reserves`).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-rapport-visite.md` for the full field list and structure before generating anything.

Establish the purpose of the visit up front (progress check, verification of an earlier observation or reserve, investigation of a problem, visit requested by a third party) — it shapes what the report should focus on. Ask in one grouped question for whatever is missing among: project identification, date, purpose, who was on site. Reuse anything already given in the conversation.

### Step 2 — Structure the record

Follow the 7-section structure in `references/structure-rapport-visite.md`. Keep the tone less formal than a CR, but keep every observation and action precise and verifiable.

Rules:
- No formal "decisions" section: a single visit decides nothing collectively — use "actions à entreprendre" and flag what must go to the next CR.
- Use the same identifiers as the other chantier skills: new observations `OBS-RV[AAAAMMJJ]-[n°]`; when checking an existing item, quote its number (`OBS-12-03`, `R-04`) and its new status.
- Never invent lots, companies, percentages or dates; use `[à préciser]`.
- If a non-conformity requires the entreprise to act, remind the user that the report alone is not a formal instruction: notify the entreprise in writing (ordre de service in public works, written notice/mise en demeure in private works) per the marché.

### Step 3 — Generate the file

Default output is **.docx**, using the platform's `docx` skill/capability.

Name the file `RV-[AAAA-MM-JJ]-[NomProjet].docx`.

### Step 4 — Report

Summarize what was checked, list remaining `[à préciser]` fields, and flag anything that needs escalation to the next `/cr-chantier`, an update in `/suivi-reserves`, or a schedule update in `/planning-chantier`.

## Skill integrations

- **`/cr-chantier`** — the meeting where points raised during the visit get formally discussed and decided.
- **`/suivi-reserves`** — if the visit opens, progresses or clears an observation or reserve, update it there.
- **`/planning-chantier`** — a delay or a completed lot observed on site updates the schedule.

## Reference files

- `references/structure-rapport-visite.md` — field list, the 7-section structure, and what distinguishes it from the CR.
