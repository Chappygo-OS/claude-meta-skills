---
name: contrat-moe
description: Generates a French architect's full "contrat de maîtrise d'œuvre" (.docx) for a private client — complete ESQ→AOR mission or a partial one — with clauses adapted to the client type (particulier/consommateur, professional) and the project type (new build, renovation, extension, interior fit-out). Points to the Ordre des Architectes' model contracts as the reference. Use when the user mentions contrat, convention de maîtrise d'œuvre, contrat d'architecte, or "signer un contrat" for a France-based architecture mission.
---

# Contrat de Maîtrise d'Œuvre

The full written agreement binding architect and client (required before any engagement — Code de déontologie des architectes, art. 11), article-numbered, covering scope, fees, deadlines, insurance, IP, termination, and dispute resolution.

## Usage

```
/contrat-moe [client type, project type, scope, fee mode, key terms]
```

Examples:
```
/contrat-moe Particulier, maison neuve, mission complète ESQ→AOR, forfait
/contrat-moe SCI, réhabilitation, honoraires en % des travaux, phases ESQ à PRO seulement
```

**Not for**: short/one-off engagements (use `/lettre-mission`), post-signature modifications (use `/avenant-contrat`), unpaid-invoice follow-up (use `/mise-en-demeure`). For a **public client** (commune, État, bailleur social soumis au Code de la commande publique), the contract is a marché public with the buyer's own documents (CCAP, CCAG-MOE): say so and only help fill or check those.

## Instructions for Claude

### Step 1 — Collect the information up front

Reuse issuer info (nom, forme d'exercice, SIRET, TVA ou franchise, n° Ordre, assurance, médiateur de la consommation) if already given. Then ask, in a single grouped message:

1. **Type de client** : particulier (consommateur) / professionnel ou personne morale / public — and **where the contract will be signed** (locaux de l'architecte, domicile du client, à distance).
2. Type de projet, adresse, programme, enveloppe financière annoncée.
3. Phases incluses (mission complète ou partielle) et missions complémentaires.
4. Mode de rémunération et montant ou taux ; échéancier ; délai de paiement ; TVA applicable.
5. Calendrier prévisionnel ; conditions de résiliation souhaitées.

Never invent a value (amount, rate, duration, percentage, policy number, mediator). Anything not provided becomes a visible `[à préciser]` placeholder. Do not apply default percentages or durations.

### Step 2 — Adapt clauses to the client type and project type

Read `references/cadre-juridique.md` for the rules that depend on the client type (consumer mediation, withdrawal right for off-premises contracts, forbidden clauses, payment terms B2C vs B2B, public procurement).

Read `references/adaptations-projet.md` for project-type adaptations (neuf, réhabilitation, extension, aménagement intérieur) and the mandatory-architect check (permis de construire, 150 m² de surface de plancher après travaux for a natural person, always for a legal entity).

### Step 3 — Build the contract

Read `references/structure-contrat.md` for the 11-article structure (objet, étendue de la mission with the phase table, obligations of each party, rémunération, délais, propriété intellectuelle, assurances, résiliation, litiges, dispositions diverses), with client-type variants for Articles 5 and 10.

### Step 4 — Generate the file

Default output is **.docx** using the platform's `docx` skill/capability. Name the file `Contrat-MOE-[NomClient]-[Date].docx`. Include the legal disclaimer on the first page (see `references/cadre-juridique.md`), paraphe markers in the footer of every page, and the insurance certificate listed as an annex.

### Step 5 — Report

Confirm client type, mission scope (phases included), fee basis and amount, and list every remaining `[à préciser]`. Add a short reminder: the text must be reread before signature, the Ordre des architectes (CNOA) publishes model contracts that can serve as a cross-check, and a lawyer should be consulted for unusual stakes.

## Skill integrations

- **`/devis-architecte`** — the fee proposal typically precedes and mirrors this contract's Article 5.
- **`/avenant-contrat`** — any later change to this contract's scope, fees, or deadlines goes through an avenant, never a rewrite.
- **`/mise-en-demeure`** — invoked if the client stops paying under this contract.

## Reference files

- `references/structure-contrat.md` — the 11-article contract structure, with example clause language and client-type variants.
- `references/adaptations-projet.md` — clause adaptations by project type, and the public-client case.
- `references/cadre-juridique.md` — the legal framework behind these documents (shared across the archi-contrats family of skills).
