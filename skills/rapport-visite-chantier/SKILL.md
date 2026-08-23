---
name: rapport-visite-chantier
description: Generates a French "Rapport de Visite de Chantier" (construction-site visit report) as a .docx — a lighter document than the weekly CR, used for one-off site visits between scheduled meetings (progress checks, verifying a specific reserve, investigating a problem). Use when the user mentions "rapport de visite", "visite de chantier", "note de visite", or "constat de chantier".
---

# Rapport de Visite de Chantier

A shorter, more targeted document than the weekly `/cr-chantier` — written after an individual site visit rather than a collective meeting, focused on what was checked and what needs to happen next.

## Usage

```
/rapport-visite-chantier [what you observed during the visit, and why you went]
```

Examples:
```
/rapport-visite-chantier Passé sur le chantier Martin ce matin pour vérifier la réserve n°3 sur l'étanchéité, toujours pas résolue
/rapport-visite-chantier Visite de contrôle avancement, projet Lilas, le lot électricité a commencé
```

**Not for**: the weekly site meeting (use `/cr-chantier`), the formal handover of finished work (use `/pv-reception`), or the standing table of open reserves (use `/suivi-reserves`).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-rapport-visite.md` for the full field list and structure before generating anything.

Establish the purpose of the visit up front (progress check, verifying a prior reserve, investigating a specific problem) — it shapes what the rest of the report should focus on.

### Step 2 — Structure the record

Follow the 7-section structure in `references/structure-rapport-visite.md`. Keep the tone less formal than a CR — this documents one visit, not a decision-making meeting — but keep every observation and action just as precise and verifiable.

Do not include a formal "decisions" section like the CR does; this uses "actions to take" instead, since no collective meeting occurred.

### Step 3 — Generate the file

Default output is **.docx**, using the platform's `docx` skill/capability.

Name the file `RV-[AAAA-MM-JJ]-[NomProjet].docx`.

### Step 4 — Report

Summarize what was checked, flag anything that needs escalation to the next `/cr-chantier` or a new entry in `/suivi-reserves`.

## Skill integrations

- **`/cr-chantier`** — the weekly meeting where recurring points from this visit typically get formally decided.
- **`/suivi-reserves`** — if the visit confirms or opens a reserve, log it there.

## Reference files

- `references/structure-rapport-visite.md` — full field list, the 7-section structure, and what distinguishes it from the weekly CR.
