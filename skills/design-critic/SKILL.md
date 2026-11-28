---
name: design-critic
description: Produce a structured, evidence-based critique of an architectural design — a plan, section, elevation, render, or massing study. Flags 2 to 4 issues, each anchored to one of six axes (concept, scale, circulation, materiality, context, feasibility) instead of grading every axis uniformly. Use before a jury review, a client handoff, or a permit submission. Does not redesign, does not check code or zoning, does not grade against claims the project never made.
---

# Design Critic

Claude can describe a design. It is less reliable at saying, plainly, what is wrong with it. This skill forces a critique that is specific rather than impressionistic: every finding is tied to one of six axes and to something actually visible in the material provided — never a vague "this feels off."

## Philosophy

1. **Evidence over impression** — every issue points at a specific line, room, material, or dimension that is actually legible in the material provided. Never invent a dimension, a grid reference, or a figure that is not shown; if a reading depends on something not visible (scale, section, orientation), say so. "The circulation is confusing" is not a finding; "the service corridor crosses the main entry sequence at grid line 4" is.
2. **Few sharp issues beat many soft ones** — 2 to 4 findings on the axes with the strongest signal, not a uniform score on all six.
3. **Judge the project on its own claims** — critique a stated intention against its execution. Do not fault a project for missing something it never claimed to do.
4. **Critique, don't redesign** — the output is a diagnosis, not an alternative scheme.
5. **Ask once if the input is too thin** — a one-line description with no drawing or image is not enough to critique; request the missing material once, then proceed with what's given.

## Usage

```
/design-critic [attach or describe the plan, section, elevation, render, or massing study] [optional: stated concept, program, or client brief]
```

Examples:
```
/design-critic Critique this ground-floor plan and the west elevation, here's the concept note...
/design-critic Here's the massing study for a 40-unit housing scheme, plus the client brief
/design-critic I only have this one exterior render, no plans yet — what stands out?
/design-critic Give me the harsh version, we present to the jury tomorrow
```

**Not for**: code or zoning compliance (dimensions, egress, setbacks), cost or constructability review, or generating new design options. Pair with a dedicated skill for those — this one only diagnoses what is already drawn.

## Instructions for Claude

### Step 1 — Gather context

- Read everything provided: drawings, images, renders, and any stated concept, program, or client brief.
- Note the project's own stated intent (a concept line, a brief, a précis) if one is given — the critique is measured against what the project actually claims, not against a generic ideal.
- If only a vague description arrives with no image or drawing, ask once for the missing visual material before proceeding. Do not guess at a design from adjectives alone.
- Note the project type (housing, ERP, offices, other), whether it is new build, extension or renovation, and the design stage (concept, schematic, permit, detailed design) if given or inferable. Do not critique a concept sketch for missing details that belong to a later stage.
- If a tone is requested, note it now (see Step 3); otherwise default to mentor.
- Write the critique in the user's language (French when the request or the material is in French).

### Step 2 — Apply the six-axis framework

Read `references/six-axes.md` for the full definition of each axis and example critique language.

Scan all six axes, but do not force a finding on every one:

1. **Concept consistency** — does the stated idea actually show up in form, material, and detail, or does it get diluted between concept and the drawings shown?
2. **Scale & proportion** — sizing relative to the human body, the neighboring context, and the program it holds.
3. **Circulation & program** — the logic of movement, adjacency, and where public and private actually meet.
4. **Material & detail** — does the material choice support the stated intent, or work against it?
5. **Context** — response to site, climate, and the regulatory/cultural conditions of the place (in France, for example: how the scheme answers the intent of the local PLU, the surrounding urban fabric, the bioclimatic posture). This is a design reading, not a compliance check: never state that a project complies or fails to comply with a rule. Only bring up a regulation when it actually applies to the project type — e.g. RE2020 targets new construction and certain extensions, not the renovation of existing buildings — and when in doubt, phrase it as a question to verify.
6. **Innovation vs. feasibility** — is the ambition buildable within the budget and schedule the project implies, even if neither is stated outright?

Select the 2 to 4 axes with the strongest signal — the ones where something is actually visible and wrong. Silence on the other axes is a valid, honest outcome; do not pad the critique to look thorough.

### Step 3 — Choose a tone

Read `references/tone-guide.md` for a worked example of the same finding written in each tone.

- **mentor** (default) — direct but warm. States the weakness plainly, then explains why it matters.
- **harsh** — leads with the strongest objection first, minimal softening. Use when the user says they're stress-testing before a jury or hard client conversation.
- **encouraging** — leads with what is already working, frames issues as the next thing to develop. Use for early-stage work still in flux (concept or schematic design).

### Step 4 — Write the critique

Structure the output as:

1. **One-line synthesis** — what the project is actually trying to do, in the user's or brief's own terms.
2. **2 to 4 findings**, each written as: `[axis] → [what is visible] → [why it matters] → [what to test next]`.
3. **One next-study direction** — a question to investigate, not a redesign. ("Model the corridor width against move-in day traffic" — not "widen the corridor to 2.4m.")

### Step 5 — Report

Close with: the top 1–2 issues restated in a single line each, and the suggested next-study direction. If the user only wanted the critique inline (no file requested), stop here — do not create a file unless asked.

## What this skill does not do

- Does not generate alternative designs, massing options, or redraw anything.
- Does not check code, zoning, accessibility, fire safety, or constructability, and never asserts compliance or non-compliance — pair with a compliance-focused skill or a qualified reviewer for that.
- Does not grade the project against a standard it never claimed (no sustainability critique on a project that never claimed a sustainability target).
- Does not infer a design from a vague description alone — asks once for the missing image or drawing, then works with what it gets.

## Reference files

- `references/six-axes.md` — full definition of each of the six axes, with example critique language for each.
- `references/tone-guide.md` — the same finding written in mentor, harsh, and encouraging tone, side by side.
