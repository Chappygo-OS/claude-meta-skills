# Règles applicables aux relances de devis — repères vérifiés

**Pas un avis juridique.** Sources consultées le 2026-11-29 ; revérifier avant usage. Cohérent avec `creer-sequences-email-marketing/references/regles-cnil.md` et les skills `devis-architecte`, `contrat-moe`, `mise-en-demeure`.

## 1. Relance commerciale, relance d'impayé, mise en demeure

| | Relance de devis (ce skill) | Relance d'impayé | Mise en demeure |
|---|---|---|---|
| Situation | Devis ou proposition **non signé** | Facture émise, échue, non payée | Facture impayée après relances |
| Obligation du destinataire | Aucune : un devis n'engage qu'une fois signé (« bon pour accord ») | Payer selon le contrat | Payer ; la mise en demeure fait courir des effets juridiques (ex. intérêts au taux légal pour un particulier, C. civ. art. 1231-6) |
| Ton | Service, décision libre | Courtois, factuel | Formel, LRAR |
| Skill | `relancer-devis` | `mise-en-demeure` (niveaux 1–2) | `mise-en-demeure` (niveaux 3–4) |

Cas limite : travaux ou études **commencés sans devis signé** à la demande orale du client → ce n'est plus une relance commerciale ; rappeler que le Code de déontologie exige une convention écrite préalable (art. 11, version consolidée au 21 juillet 2026 publiée par le CNOA, architectes.org, consultée le 29/11/2026) et orienter vers `lettre-mission` / `contrat-moe`, voire un conseil juridique.

## 2. Base légale des messages (RGPD / CNIL)

- **Relance sur le devis demandé** : le traitement des coordonnées pour établir et suivre un devis que la personne a demandé peut reposer sur l'**exécution de mesures précontractuelles prises à sa demande** (RGPD art. 6.1.b), base que mentionne le référentiel CNIL relatif à la gestion des activités commerciales. Condition : le message porte sur **ce** devis, sans promotion d'autres offres. Interprétation : la CNIL n'a pas, à notre connaissance, de fiche dédiée à la relance de devis ; à revérifier.
- **Tout contenu promotionnel en plus** (newsletter, autre offre, invitation commerciale) = **prospection** : règles de l'article L34-5 du CPCE et de la fiche CNIL « La prospection commerciale par courrier électronique » :
  - **Particulier** : consentement préalable, sauf exception « client existant » (coordonnées recueillies à l'occasion d'une vente ou prestation, produits ou services analogues, opposition offerte) — un prospect qui a seulement demandé un devis n'est **pas** un client existant au sens de cette exception (à vérifier selon les faits : pas de vente ni de prestation).
  - **Professionnel** (adresse nominative) : information et possibilité de s'opposer, message en rapport avec sa profession.
- **Dans tous les cas** : expéditeur identifiable ; possibilité simple de demander à ne plus être contacté ; respect immédiat de cette demande.
- Sources : https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique ; référentiel CNIL « gestion des activités commerciales » (cnil.fr, PDF) ; CPCE art. L34-5 (legifrance.gouv.fr).

## 3. Arbre de décision

```
Le document est-il une facture émise ?
├── Oui → STOP : mise-en-demeure.
└── Non (devis / proposition non signé)
    ├── Acheteur public, offre déposée en procédure ? → pas de relance commerciale ; règlement de la consultation.
    ├── Le client a demandé à ne plus être contacté ? → STOP, note interne.
    └── Le message porte-t-il uniquement sur ce devis ?
        ├── Oui → relance précontractuelle : expéditeur identifié + sortie facile.
        └── Non (offre ou contenu promotionnel ajouté) → prospection :
            ├── Particulier → consentement prouvable, sinon retirer la partie promotionnelle.
            └── Professionnel → information + opposition + lien avec sa profession.
```

## 4. Conservation des données du prospect

- Selon la CNIL, les données d'un prospect utilisées pour la prospection commerciale peuvent être conservées **trois ans à compter de leur collecte ou du dernier contact émanant du prospect** (ex. réponse, clic) ; la simple ouverture d'un courriel ne compte pas comme contact. Au terme, recontacter pour savoir s'il souhaite continuer, sinon supprimer ou archiver selon les règles applicables. Source : cnil.fr (guide pratique « Les durées de conservation » ; sanction CALOGA rappelant ce point), consulté le 2026-11-29.
- Note interne de clôture : date du dernier contact émanant du prospect et date de fin de conservation calculée.

## 5. Validité et réactualisation du devis

- La durée de validité est un choix de l'agence, écrite sur le devis (aucune durée légale par défaut : voir `devis-architecte/references/mentions-legales.md` § 2).
- Validité dépassée : proposer un devis réactualisé (nouveau numéro) plutôt que d'accepter tacitement l'ancien.
- Rappeler une date de validité **réelle** est un apport légitime ; l'inventer ou l'avancer pour presser est une fausse urgence.

## 6. Client particulier — rappels si la relance aboutit
Si le client accepte : convention écrite (devis + contrat), médiateur de la consommation `[à préciser]`, et, si la signature a lieu hors établissement ou à distance, information sur la rétractation de 14 jours et formulaire (C. conso. L221-18), aucun paiement avant 7 jours en hors établissement (L221-10). Applicabilité exacte à vérifier selon le cas.
