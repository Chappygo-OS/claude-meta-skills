---
name: relancer-devis
description: "Construire le plan de relance d'une proposition d'honoraires ou d'un devis de maîtrise d'œuvre resté sans réponse : cadence décidée avec l'utilisateur, chaque message apporte quelque chose d'utile au client (réponse à une question, information sur le projet, échéance réelle), règle de sortie, puis message de clôture du dossier. Vérifie la base légale des messages (relance liée à la demande du client vs prospection soumise aux règles CNIL) et distingue la relance commerciale d'une relance d'impayé ou d'une mise en demeure. Utiliser quand un devis envoyé n'a pas de réponse, à l'approche de sa date de validité, ou pour fixer une règle de relance d'agence. N'envoie rien, ne rédige pas le devis (devis-architecte), ne traite pas les factures impayées (mise-en-demeure)."
---

# Relancer un devis sans réponse

Un devis sans réponse n'est ni un refus ni un accord : c'est une décision en suspens. Relancer n'est pas insister ; c'est aider le client à décider, puis accepter sa réponse, y compris « non ». Ce skill construit une suite courte de messages dont chacun sert le client, s'arrête à une règle de sortie fixée d'avance et se termine par un message qui ferme proprement le dossier.

## Ce que produit ce skill

- Un **diagnostic** du devis en suspens : ce qui a été convenu à la remise (date de décision, prochain contact), validité, décideurs, objections connues.
- Un **plan de relance** : 2 à 4 contacts, dates choisies par l'utilisateur, canal, objet, apport de chaque message, condition d'arrêt.
- Les **messages rédigés** (courriel, script d'appel ou de message vocal), courts, en vouvoiement.
- Un **message de clôture** du dossier et la note de suivi interne (motif, durée de conservation des données).
- Longueur indicative : 1 à 3 pages. Format exact : `references/modele-livrable.md`.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Type de client : particulier, professionnel privé, acheteur public | Indispensable | Poser la question : base légale et ton changent ; acheteur public → voir étape 2 |
| Nature du document : devis non signé, ou facture émise | Indispensable | Si facture impayée → ce skill s'arrête, utiliser `mise-en-demeure` |
| Date d'envoi du devis, date de validité, date de décision annoncée par le client | Indispensable | Demander ; sans date convenue, la proposer à l'utilisateur, ne pas l'inventer |
| Ce qui a été dit à la remise (objections, décideurs, accord pour être recontacté) | Indispensable | « À relever » ; hypothèse « aucun accord de recontact » |
| Échanges depuis l'envoi (accusés de lecture exclus) | Utile | Hypothèse « aucun échange » |
| Cadence et nombre de relances que l'agence accepte | Indispensable | Proposer une structure, faire décider l'utilisateur ; aucun délai « idéal » présenté comme norme |
| Informations utiles disponibles (réponse à une question, contrainte de calendrier réelle, disponibilité de l'agence, évolution réglementaire vérifiée) | Utile | Lister ce qui manque ; ne jamais fabriquer d'urgence |
| Origine de l'adresse et mentions d'information fournies au client | Utile | Vérifier à l'étape 2 |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois.

## Cadre

Résumé avec nos mots ; détails dans `references/cadre.md`, règles dans `references/regles-relance.md`.

- **Chaque message apporte une valeur** : une relance qui dit seulement « avez-vous pu regarder ? » ne donne au client aucune raison de répondre. Chaque contact apporte une information, une réponse à une objection connue, une option, ou une échéance **réelle** (validité du devis, date de dépôt, disponibilité de l'agence).
- **Weiss, *Million Dollar Consulting Proposals* (2011)** : la proposition résume un accord déjà obtenu ; si le client ne répond pas, c'est souvent que l'accord conceptuel (objectifs, indicateurs, valeur) ou le bon décideur manquait. La relance cherche d'abord ce chaînon manquant.
- **Chris Voss, *Never Split the Difference* (2016)** : la question qui invite un « non » sûr. Voss recommande, pour relancer une affaire bloquée ou constater qu'elle est terminée, un message très court du type « Avez-vous renoncé à ce projet ? ». Usage ici : message de dernier recours, poli, jamais culpabilisant.
- **Fisher & Ury, *Getting to Yes* (1981)** : connaître sa meilleure solution de rechange (MESORE) ; c'est elle qui fixe la règle de sortie et évite d'acheter la réponse par une remise.
- **Droit** : une relance portant sur le devis que la personne a demandé se rattache aux mesures précontractuelles prises à sa demande (RGPD art. 6.1.b, selon le référentiel CNIL sur la gestion des activités commerciales) ; tout contenu promotionnel au-delà de ce devis relève des règles de prospection (CPCE art. L34-5 et fiche CNIL). Interprétation à revérifier : `references/regles-relance.md`.

## Procédure

### Étape 1 — Faire le point sur le devis
- **Objectif** : savoir ce qui a été convenu et ce qui manque.
- **Actions** : reconstituer la chronologie (remise, envoi, date de décision annoncée, échanges) ; identifier l'hypothèse la plus probable du silence avec la grille de `references/cadre.md` § 2 (décideur absent, objection non dite, timing, comparaison en cours, projet abandonné, simple oubli).
- **Règles** : document = facture émise et non payée → **arrêt**, `mise-en-demeure`. Validité dépassée → toute relance propose de réactualiser le devis, jamais de le « maintenir » implicitement.
- **Terminé quand** : la chronologie et l'hypothèse principale sont écrites, marquées déclaré / hypothèse.

### Étape 2 — Vérifier le cadre des messages
- **Objectif** : envoyer des messages licites et adaptés.
- **Actions** : appliquer l'arbre de `references/regles-relance.md` § 3 : relance liée au devis demandé (pas de promotion ajoutée) ; ou prospection (newsletter, autre offre) → base CNIL selon particulier / professionnel. Vérifier l'identification de l'expéditeur et la possibilité pour le client de dire qu'il ne souhaite plus être relancé.
- **Règles** : un message de relance ne contient ni autre offre, ni lien vers une lettre d'information, sauf base de prospection vérifiée. Si le client a demandé à ne plus être contacté → plus aucun message, note interne seulement. Acheteur public → pas de relance commerciale sur une offre déposée en procédure : suivre le règlement de la consultation (`repondre-marche-public`).
- **Terminé quand** : la base retenue et ses limites figurent dans le plan.

### Étape 3 — Fixer cadence et règle de sortie avec l'utilisateur
- **Objectif** : un plan décidé, pas une insistance improvisée.
- **Actions** : proposer la structure de `references/cadre.md` § 3 (premier contact à la date de décision convenue, puis contact apportant une information, puis question de dernier recours, puis clôture) ; faire choisir à l'utilisateur dates, canal et nombre maximal de contacts.
- **Règles** : ancrer le premier contact sur la date convenue avec le client quand elle existe. Aucun intervalle « optimal » présenté comme norme : les délais sont ceux de l'agence. Le nombre maximal de contacts sans réponse est fixé avant le premier envoi ; il ne s'allonge pas en cours de route.
- **Terminé quand** : le plan indique pour chaque contact la date, le canal, l'apport et la condition d'arrêt.

### Étape 4 — Rédiger les messages
- **Objectif** : des messages courts, utiles, faciles à répondre.
- **Actions** : partir des modèles de `references/cadre.md` § 4 ; chaque message : objet clair, un seul apport, une seule question, une sortie facile (« si le projet est en pause, dites-le-moi simplement »).
- **Règles** : moins de 120 mots par courriel. Vouvoiement. Interdits : fausse urgence ou fausse rareté, faux « Re: », reproche, remise non demandée, menace, pièces jointes répétées sans changement. Toute échéance citée est réelle et vérifiable (date de validité du devis, date de dépôt, planning de l'agence). Une objection connue se traite par une réponse de `traiter-objections-honoraires`, pas par une baisse de prix.
- **Terminé quand** : chaque message passe la grille « apport / question / sortie » de la checklist.

### Étape 5 — Préparer la clôture et le suivi
- **Objectif** : fermer le dossier proprement et appliquer la règle de conservation.
- **Actions** : rédiger le message de clôture (remerciement, dossier clos, porte ouverte sans relance future) ; préparer la note interne : motif présumé, enseignement pour `analyser-ventes-agence`, date de fin de conservation des données du prospect.
- **Règles** : le message de clôture n'est envoyé qu'une fois atteint le nombre maximal de contacts fixé à l'étape 3. Après clôture, plus de relance sur ce devis. Conservation : la CNIL admet en principe trois ans à compter de la collecte ou du dernier contact émanant du prospect pour la prospection (l'ouverture d'un courriel n'est pas un contact) — voir `references/regles-relance.md` § 4.
- **Terminé quand** : le message de clôture et la note interne sont rédigés.

## Questions bloquantes types

À adapter et à poser en un seul message, seulement si le brief n'y répond pas :
1. S'agit-il d'un devis non signé ou d'une facture émise ?
2. Type de client : particulier, professionnel privé, acheteur public ?
3. Qu'avait dit le client à la remise : date de décision, accord pour être recontacté, décideurs, questions restées ouvertes ?
4. Combien de contacts au maximum acceptez-vous, à quelles dates et par quel canal ?
5. Quelles informations réelles pouvez-vous apporter (validité du devis, disponibilité, réponse à une question) ?

## Modes d'utilisation

### Mode devis unique (par défaut)
Un devis en suspens : livrable complet (point, cadre, plan, messages, clôture).

### Mode règle d'agence
L'agence veut une règle commune : produire une politique d'une page (nombre maximal de contacts, ancrage sur la date convenue, apports possibles par type de cause, message de clôture type, règle de conservation), validée par l'utilisateur ; les délais restent les siens.

### Mode reprise après réponse
Le client a répondu : « oui » → préparer la suite (`devis-architecte` réactualisé si besoin, `contrat-moe` ou `lettre-mission`, règles client particulier) ; « pas maintenant » → noter la date de reprise et arrêter le plan ; « non » → message de remerciement, question facultative sur ce qui a manqué, clôture ; objection → `traiter-objections-honoraires`.

## Erreurs fréquentes à éviter

- Relancer avant la date de décision que le client a lui-même fixée.
- Écrire trois fois « je me permets de revenir vers vous » sans rien apporter.
- Proposer une remise pour obtenir une réponse.
- Glisser une lettre d'information ou une autre offre dans la relance sans base de prospection.
- Ne jamais clore : le dossier reste ouvert indéfiniment et les données sont conservées sans limite.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Facture émise impayée | Hors périmètre : `mise-en-demeure` |
| Date de décision convenue avec le client | Premier contact à cette date, pas avant |
| Aucune date convenue | L'utilisateur fixe la date ; l'oubli est noté pour `presenter-proposition-honoraires` |
| Validité du devis dépassée | Proposer une réactualisation (nouveau devis via `devis-architecte`) |
| Objection connue non levée | Message qui y répond avec une preuve (`traiter-objections-honoraires`) |
| Le client répond « pas maintenant » | Demander quand reprendre contact ; arrêter le plan ; noter la date |
| Le client répond « non » | Remercier, demander (facultatif) ce qui a manqué, clore |
| Le client demande de ne plus être contacté | Arrêt immédiat ; aucune clôture supplémentaire |
| Nombre maximal de contacts atteint | Message de clôture, puis plus rien |
| Envie d'ajouter une offre ou une newsletter | Seulement avec une base de prospection vérifiée |

## Fichiers de référence et moment de lecture

| Fichier | À lire |
|---|---|
| `references/cadre.md` | Étapes 1, 3 et 4 (causes du silence, structure du plan, modèles de messages) |
| `references/regles-relance.md` | Étapes 1, 2 et 5 (relance vs mise en demeure, base CNIL, conservation) |
| `references/modele-livrable.md` | Avant de rédiger le livrable |
| `references/exemple.md` | Pour calibrer le niveau de détail |
| `references/checklist.md` | Avant livraison |

## Livrable

Suivre `references/modele-livrable.md`. Exemple fictif complet : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. Le document relancé est un devis non signé ; une facture impayée est renvoyée vers `mise-en-demeure`.
2. Cadence et nombre maximal de contacts décidés par l'utilisateur, fixés avant le premier envoi.
3. Chaque message a un apport identifiable, une seule question et une sortie facile ; aucune fausse urgence.
4. La base des messages est écrite (relance précontractuelle vs prospection) ; aucun contenu promotionnel sans base vérifiée.
5. Un message de clôture et une règle de conservation des données sont prévus.

## Intégrité des données

- Séparer dans le livrable : **observé** (source + date), **déclaré** (par l'utilisateur ou le client), **hypothèse**, **recommandation**.
- Vérifier en ligne toute entité nommée et toute règle ou tout chiffre déterminant ; noter URL et date.
- Écrire « à relever » plutôt qu'une date ou un fait plausible. Jamais d'échéance, de témoignage ou de source inventés ; une note de bas de page ne légitime pas une donnée inventée.
- Garder hors des messages les données internes (marge, prix plancher, notes personnelles sur le client).
- Préparer n'est pas envoyer : ce skill ne programme ni n'envoie aucun message.

## Limites

- Pas d'automatisation ni de séquence marketing (`creer-sequences-email-marketing`).
- Factures impayées, mise en demeure, recouvrement : `mise-en-demeure`.
- Préparer la remise du devis : `presenter-proposition-honoraires` ; objections : `traiter-objections-honoraires` ; document : `devis-architecte`.
- Analyse des devis perdus sur une période : `analyser-ventes-agence`. Marchés publics : `repondre-marche-public`.
- Pas un avis juridique : les règles citées sont à revérifier à la date d'usage.
