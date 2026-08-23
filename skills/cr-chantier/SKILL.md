---
name: cr-chantier
description: Generates a French "Compte Rendu de Réunion de Chantier" (weekly construction-site meeting minutes) as a professional .docx — attendees, per-lot progress, decisions taken, observations/reserves, next-step planning. Use when the user mentions "compte rendu", "CR de chantier", "réunion de chantier", "CR n°X", or pastes raw meeting notes to structure. Output stands as the reference record unless contested in writing within 8 days — get the structure right.
---

# CR de Chantier

The weekly site-meeting minutes are the architect's (maître d'œuvre) central record of a construction project. Written after every site meeting, in French, and legally significant: it stands unless contested in writing within 8 days of receipt.

## Usage

```
/cr-chantier [raw meeting notes, or dictated recap of the site visit]
```

Examples:
```
/cr-chantier J'ai eu ma réunion de chantier aujourd'hui pour le projet Martin, 8 rue du Port à Brest. Étaient présents...
/cr-chantier CR n°15, projet Réhabilitation Lilas, gros œuvre à 60%...
```

**Not for**: one-off site visits outside a scheduled meeting (use `/rapport-visite-chantier`), the formal handover of finished work (use `/pv-reception`), or the standing table of open defects (use `/suivi-reserves`).

## Instructions for Claude

### Step 1 — Collect the information

Read `references/structure-cr.md` for the full list of fields to collect and the exact document structure before generating anything.

Do not ask everything at once — be conversational and group questions sensibly. If project information (name, site address, maître d'ouvrage, maître d'œuvre, permit number) was already given earlier in the conversation, reuse it without asking again.

### Step 2 — Structure the record

Restructure whatever the user gives you — raw notes, a dictated recap, a rough list — into the 8-section structure in `references/structure-cr.md`: header/identification, attendance, per-lot progress, decisions taken, observations and reserves, forward planning, photo references, and distribution list.

If information for a section is missing and the user hasn't given it, leave an explicit placeholder rather than inventing it, and flag what's outstanding after generating.

### Step 3 — Generate the file

Default output is **.docx**, using the platform's `docx` skill/capability. If the user asks for `.pdf`, use the `pdf` capability instead.

Name the file `CR-[AAAA-MM-JJ]-[NomProjet].docx` (e.g. `CR-2025-03-15-Rehabilitation-Lilas.docx`).

Close with the mandatory legal mention: *"Ce compte rendu fait foi s'il n'est pas contesté par écrit dans un délai de 8 jours suivant sa réception."*

### Step 4 — Report

Summarize which lots were covered, how many decisions and reserves were logged, and flag any placeholder fields still needing input.

## Skill integrations

- **`/rapport-visite-chantier`** — for an intermediate site visit outside the weekly meeting cadence.
- **`/suivi-reserves`** — reserves logged in section 5 of the CR feed into the standing reserves tracker; hand off the reserve descriptions when the user wants them tracked centrally.
- **`/pv-reception`** — once all lots are complete, the final CR precedes the formal reception.

## Reference files

- `references/structure-cr.md` — full field list, the 8-section document structure, and a worked example (raw input → expected output).
