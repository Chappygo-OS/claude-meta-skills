---
name: repondre-demande-entrante
description: "Rédiger une réponse rapide et juste à une demande entrante reçue par une agence d'architecture ou de maîtrise d'œuvre (formulaire du site, note d'appel téléphonique, courriel, plateforme de mise en relation, recommandation) : accusé de réception personnalisé, reformulation, 3 à 5 questions qui qualifient, explication de la façon dont les honoraires sont établis sans donner de prix avant d'avoir compris le projet, proposition d'une prochaine étape. Modèles par canal et par type de client (particulier, professionnel privé, acheteur public) et règles CNIL pour enregistrer le contact. Ne qualifie pas en profondeur (qualifier-demande-projet) et ne chiffre pas (devis-architecte)."
---

# Répondre à une demande entrante

La première réponse à une demande de projet fixe le ton de la relation : elle montre que l'agence a lu, qu'elle sait de quoi elle parle et qu'elle ne vend pas au mètre. Ce skill produit une réponse prête à relire, adaptée au canal et au type de client, qui pose les bonnes questions, explique comment les honoraires seront établis sans avancer de chiffre prématuré, et propose une étape suivante concrète. Il rappelle aussi ce que l'agence a le droit de faire du contact.

## Ce que produit ce skill

- Une **réponse prête à relire** (courriel, message de plateforme, script de rappel téléphonique ou SMS de confirmation), 80 à 220 mots selon le canal.
- Une **variante courte** si le canal l'impose (plateforme limitée, SMS).
- Une **note d'enregistrement du contact** : données à garder, base légale, durée de conservation, mention d'information, ce qui est interdit ensuite (relances commerciales sans consentement, etc.).
- Format exact : `references/modele-livrable.md` ; modèles de départ par canal : `references/modeles-par-canal.md`.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Texte de la demande, ou note de l'appel | Indispensable | Demander le texte brut |
| Canal (formulaire, courriel, téléphone, plateforme, prescripteur, acheteur public) | Indispensable | Le déduire ; sinon demander |
| Type de client | Indispensable | Le déduire de la demande ; sinon question dans la réponse |
| Profil de l'agence : signataire, missions proposées, zone, disponibilités de rendez-vous, mode de premier contact (appel, visio, visite, rendez-vous à l'agence ; gratuit ou payant) | Indispensable | Demander une fois ; à défaut, laisser `[à préciser]` visible |
| Fiche de `qualifier-demande-projet` | Utile | Faire une qualification rapide (étape 2) |
| Mode de calcul des honoraires de l'agence (pourcentage, forfait, mission par phase) | Utile | Expliquer la logique sans chiffre |
| Politique de conservation et mentions d'information de l'agence | Utile | Proposer la mention type de `references/regles-cnil.md` |

Poser au maximum 3 questions bloquantes à l'utilisateur, en une fois. Ne pas retarder la réponse pour des informations non indispensables : laisser `[à préciser]`.

## Cadre

Résumé ; détail et sources : `references/cadre.md`.

- **Diagnostiquer avant de prescrire** — Blair Enns, *The Win Without Pitching Manifesto* (2010) : l'expert ne donne ni solution ni prix avant d'avoir compris le problème ; il le dit avec assurance plutôt que de s'en excuser.
- **Questions de situation et de problème** — Neil Rackham, *SPIN Selling* (1988) : à l'écrit, on se limite à quelques questions de situation (faits) et de problème (difficultés), les questions d'implication et de besoin étant réservées à l'échange de vive voix (`preparer-premier-rendez-vous`).
- **Confiance** — Maister, Green & Galford, *The Trusted Advisor* (2000) : la confiance se construit par la crédibilité, la fiabilité, la proximité, et se perd par l'impression que le conseiller pense d'abord à lui. Une réponse rapide, précise et centrée sur le projet du client travaille ces quatre dimensions.
- **Données personnelles** — RGPD et doctrine CNIL : répondre à une demande se fonde sur les mesures précontractuelles prises à la demande de la personne ; la prospection ultérieure obéit à d'autres règles. Détail : `references/regles-cnil.md`.

Ces auteurs sont résumés avec les mots du skill ; le skill ne revendique aucune affiliation.

## Procédure

### Étape 1 — Identifier canal, type de client et demande réelle
- **Actions** : relever le canal, le type de client, ce qui est demandé explicitement (rendez-vous, prix, avis, simple renseignement) et implicitement (urgence, inquiétude, comparaison de devis).
- **Règle** : acheteur public avec consultation en cours → ne pas rédiger de réponse commerciale ; répondre dans le cadre de la consultation (questions via le profil d'acheteur, délais du règlement) et passer à `repondre-marche-public`.
- **Terminé quand** : une ligne résume « qui demande quoi, par quel canal, avec quelle échéance ».

### Étape 2 — Qualification minimale
- **Actions** : si aucune fiche `qualifier-demande-projet` n'existe, repérer les manques sur 5 points : besoin, budget, décideur, calendrier, adresse. Vérifier les critères éliminatoires (signature de plans établis par un autre, travail gratuit exigé, hors zone ou hors compétence).
- **Règles** : critère éliminatoire → réponse de **refus courtois** ou d'**orientation** (modèles dédiés). Demande très incomplète → réponse de **questions** sans rendez-vous immédiat. Sinon → réponse avec **proposition de rendez-vous** et 2 à 3 questions préalables.
- **Terminé quand** : le type de réponse est choisi parmi : rendez-vous / questions / orientation / refus courtois.

### Étape 3 — Choisir les questions (3 à 5)
- **Objectif** : obtenir les informations qui changent la suite, sans transformer la réponse en questionnaire.
- **Actions** : choisir dans la banque de `references/cadre.md` § 4, par ordre de priorité : ce qui manque pour décider (budget et périmètre, décideurs, échéance), puis ce qui prépare le rendez-vous (adresse, plans existants, photos).
- **Règles** : 5 questions au maximum par écrit, 3 au maximum au téléphone en fin d'appel ; une question par ligne ; pas de question à laquelle la demande répond déjà ; questions ouvertes sur le projet, fermées sur les faits.
- **Terminé quand** : chaque question a une raison (ce qu'elle permet de décider).

### Étape 4 — Traiter la question du prix
- **Objectif** : répondre honnêtement sans chiffrer un projet inconnu.
- **Règles de décision** :
  - Le client demande « combien coûte un architecte ? » → expliquer **comment** les honoraires sont établis (étendue de la mission, complexité, montant des travaux, forfait ou pourcentage selon la pratique de l'agence), dire que la proposition écrite suit le premier échange et qu'elle détaille chaque phase.
  - L'agence fournit une **grille publique** (tarif d'un premier rendez-vous, d'une visite-conseil, d'une étude de faisabilité) → la citer exactement.
  - Projet suffisamment défini **et** fourchette fournie par l'utilisateur pour ce type de projet → elle peut être donnée, présentée comme indicative et liée à une mission décrite.
  - Sinon → aucun chiffre, aucun pourcentage « habituel ».
- **Terminé quand** : la réponse au prix tient en 2 à 4 phrases, sans chiffre non fourni par l'utilisateur.

### Étape 5 — Rédiger la réponse
- **Structure** (adapter la longueur au canal, `references/modeles-par-canal.md`) :
  1. Remerciement et **reformulation** précise du projet (preuve de lecture).
  2. Une phrase de **crédibilité** factuelle et vérifiable (type de projets réalisés, connaissance de la commune) — seulement si l'utilisateur l'a fournie.
  3. Les **questions**.
  4. Le **prix** : la logique (étape 4).
  5. La **prochaine étape** : un choix fermé (deux créneaux, ou « appel de 15 minutes cette semaine ou la suivante »), et ce qui se passera ensuite.
  6. Signature complète ; mention d'information sur les données si elle n'a pas été donnée au moment de la collecte.
- **Règles de ton** : vouvoiement ; phrases courtes ; aucune formule de pression (« places limitées ») ; aucun dénigrement (dessinateur, constructeur, confrère, plateforme) ; ne pas promettre de délai d'autorisation ni de coût de travaux.
- **Terminé quand** : la réponse respecte la longueur du canal et contient une seule prochaine étape claire.

### Étape 6 — Adapter au type de client
| Type | Adaptations |
|---|---|
| Particulier | Vocabulaire courant (expliquer « esquisse », « permis », « surface de plancher ») ; inclure les deux décideurs ; si l'architecte est obligatoire, le dire exactement (voir `qualifier-demande-projet`) ; ne rien faire signer à domicile lors du premier contact (droit de rétractation hors établissement, à traiter au contrat) |
| Professionnel privé | Vocabulaire de projet (programme, enveloppe, planning, exploitation) ; demander qui décide et qui signe ; proposer une réunion avec les décideurs |
| Acheteur public | Hors consultation : rester factuel, demander l'objet, le montant estimé et la procédure envisagée ; jamais de proposition informelle qui contournerait la procédure |
| Recommandé par un prescripteur | Citer le prescripteur avec son accord ; le tenir informé seulement si le client l'accepte (voir `developper-prescripteurs`) |

### Étape 7 — Enregistrer le contact correctement
- **Actions** : remplir la note d'enregistrement (`references/modele-livrable.md` § 3) avec les règles de `references/regles-cnil.md`.
- **Règles clés** : conserver uniquement les données utiles au projet ; durée de conservation d'un prospect non client : 3 ans à compter de la collecte ou du dernier contact **émanant du prospect** (une ouverture de courriel ne compte pas) ; pas d'inscription d'un particulier à une lettre d'information sans consentement (il n'est pas encore client) ; pas de démarchage téléphonique d'un consommateur sans consentement préalable (régime en vigueur depuis le 11 août 2026) — rappeler un demandeur qui l'a demandé n'est pas du démarchage.
- **Terminé quand** : la note indique base légale, durée, mention d'information donnée ou à donner, et usages interdits.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| « Combien ça coûte ? » sans information | Logique des honoraires + questions ; aucun chiffre |
| Demande de plans ou d'esquisse gratuits « pour comparer » | Refus courtois de la gratuité ; proposer une première étape définie (rendez-vous, visite-conseil ou étude courte, rémunérée si c'est la politique de l'agence) |
| « Juste signer le permis » de plans faits par un tiers | Refus courtois : l'architecte ne signe que ce qu'il a établi |
| Hors zone ou hors compétence | Orientation sans nommer de confrère non cité par l'utilisateur |
| Acheteur public avec consultation en cours | Pas de réponse commerciale ; `repondre-marche-public` |
| Plateforme de mise en relation | Respecter les règles et délais de la plateforme ; ne transférer hors plateforme que si ses conditions le permettent |
| Demande urgente (échéance déclarée courte) | Proposer un appel plutôt qu'un échange écrit long |
| Client agressif ou irréaliste | Rester factuel ; une question de clarification, ou orientation |

## Questions bloquantes types (à l'utilisateur)

À poser en un seul message, seulement si le contexte n'y répond pas :
1. Quel premier rendez-vous proposez-vous (agence, visite, visio, appel) et est-il gratuit ou payant ?
2. Quels créneaux puis-je proposer ?
3. Avez-vous une grille publique pour une première étape, ou dois-je n'expliquer que la logique des honoraires ?

## Erreurs fréquentes à éviter

| Erreur | Correction |
|---|---|
| Répondre par un paragraphe de présentation de l'agence | Commencer par la reformulation du projet |
| Donner un pourcentage « habituel » pour rassurer | Expliquer la logique ; chiffrer seulement avec une grille de l'agence |
| Envoyer un questionnaire de 10 questions | 3 à 5 questions ; le reste en rendez-vous |
| « N'hésitez pas à revenir vers nous » | Une prochaine étape datée à choix fermé |
| Ajouter le contact à la lettre d'information de l'agence | Consentement préalable pour un particulier ; voir `references/regles-cnil.md` |
| Promettre « le permis passera sans problème » | Aucune promesse ; vérification annoncée |

## Mode urgence et mode lot

- **Urgence** (échéance courte déclarée, prescripteur important) : produire d'abord la variante courte ou le script d'appel, puis le courriel complet.
- **Lot** : pour plusieurs demandes, produire une synthèse interne par demande puis les messages dans l'ordre de priorité de `qualifier-demande-projet` (mode lot).

## Livrable

`references/modele-livrable.md` (structure) et `references/modeles-par-canal.md` (modèles). Exemple fictif complet : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. La reformulation prouve que la demande a été lue (au moins deux éléments propres au projet).
2. Aucun prix, pourcentage ou coût de travaux qui ne vienne de l'utilisateur.
3. 5 questions au maximum, chacune utile à la décision ; une seule prochaine étape.
4. Aucun dénigrement, aucune pression, aucune promesse de délai d'autorisation.
5. La note d'enregistrement du contact respecte `references/regles-cnil.md`.

## Intégrité des données

- Séparer **déclaré** (par le demandeur), **observé** (vérifié, source + date), **hypothèse**, **recommandation**.
- Ne citer de référence de l'agence (projet réalisé, distinction) que si l'utilisateur l'a fournie ; vérifier en ligne toute entité nommée.
- Écrire `[à préciser]` plutôt qu'un créneau, un tarif ou un nom plausible. Jamais de source inventée.
- Notes internes (qualification, appréciation du client) hors du message envoyé.
- Préparer n'est pas envoyer : la réponse est livrée à relire ; rien n'est envoyé ni publié par le skill.

## Limites

- Qualification détaillée et décision motivée : `qualifier-demande-projet`.
- Préparation du rendez-vous et guide de questions : `preparer-premier-rendez-vous`.
- Proposition d'honoraires : `devis-architecte`, présentation : `presenter-proposition-honoraires`, objections : `traiter-objections-honoraires`, relances : `relancer-devis`.
- Consultations publiques : `repondre-marche-public`. Prescripteurs : `developper-prescripteurs`. Mise en avant des réalisations : `valoriser-references`.
- Séquences de courriels marketing : skill marketing `creer-sequences-email-marketing`.
- Ne constitue pas un avis juridique ; les règles CNIL et consommation sont à revérifier à la date d'usage.
