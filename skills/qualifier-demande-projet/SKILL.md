---
name: qualifier-demande-projet
description: "Qualifier une demande de projet reçue par une agence d'architecture ou de maîtrise d'œuvre avant d'y consacrer du temps : programme face au budget annoncé par le client, décideur, calendrier, contraintes du terrain, recours obligatoire ou non à l'architecte, type de client (particulier, professionnel privé, acheteur public), adéquation avec l'agence. Produit une fiche de qualification notée et une décision motivée : rendez-vous, compléments à obtenir, orientation ou refus courtois. Utiliser à la réception d'une demande, avant un premier rendez-vous, ou pour trier un lot de demandes. Ne rédige ni la réponse au client (repondre-demande-entrante), ni la proposition d'honoraires (devis-architecte), et n'invente aucun ratio de coût."
---

# Qualifier une demande de projet

Une agence de maîtrise d'œuvre reçoit surtout des demandes entrantes (site, bouche-à-oreille, prescripteurs, plateformes, acheteurs publics). Toutes ne méritent pas un rendez-vous, et un rendez-vous accordé trop vite coûte du temps non facturé. Ce skill applique une grille de qualification adaptée de BANT et la discipline « qualifier avant de proposer » des auteurs qui écrivent pour les métiers de conseil, pour livrer une fiche et une décision argumentée.

## Ce que produit ce skill

- Une **fiche de qualification** d'une page : faits recueillis, notes sur 8 critères, critères éliminatoires, informations manquantes.
- Une **décision** parmi quatre : *rendez-vous*, *compléments avant décision*, *orientation* (vers un autre professionnel ou une autre forme de mission), *refus courtois* — avec 2 à 4 raisons et la prochaine action.
- Les **questions à poser** pour combler les manques (5 au maximum).
- En mode lot : un **tableau de tri** de plusieurs demandes.
- Format exact : `references/modele-livrable.md`. Longueur : 1 à 2 pages par demande.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Texte ou note de la demande (formulaire, mail, note d'appel, plateforme) | Indispensable | Demander le texte brut |
| Type de client : particulier, professionnel privé (société, SCI, promoteur, association), acheteur public | Indispensable | Le déduire si évident, sinon question n° 1 |
| Nature du projet (neuf, extension, rénovation, aménagement, changement de destination) et surface approximative | Indispensable | Question |
| Budget annoncé par le client (travaux, honoraires, ou enveloppe globale) | Indispensable pour décider | « Non communiqué » — critère noté 0, question prioritaire |
| Décideur(s) et financement (prêt, fonds propres, subvention) | Utile | Hypothèse « décideur non identifié » |
| Calendrier souhaité et échéance qui le justifie | Utile | Question |
| Adresse ou commune du terrain | Utile | « À relever » ; aucune contrainte d'urbanisme supposée |
| Profil de l'agence : missions proposées, zone, types de projets voulus et refusés, charge actuelle, taille minimale de projet | Indispensable pour le critère d'adéquation | Demander une fois ; sinon noter « adéquation non évaluée » |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois. Ne jamais reposer une question à laquelle la demande répond déjà.

## Cadre

Résumé ; détail, grilles et sources : `references/cadre.md`.

- **BANT** (*Budget, Authority, Need, Timeline*) : grille de qualification couramment attribuée à IBM, qui l'utilisait dans ses documents partenaires ; la date d'origine n'est pas établie par une source primaire. Le skill l'adapte au bâtiment en ajoutant quatre critères propres à la maîtrise d'œuvre : contraintes du site, cadre réglementaire (recours à l'architecte, autorisation), type de client, adéquation avec l'agence.
- **Qualifier avant de proposer** : Blair Enns, *The Win Without Pitching Manifesto* (2010), défend l'idée que l'expert choisit ses clients, diagnostique avant de prescrire et sait dire non tôt. David C. Baker, *The Business of Expertise* (2017), montre qu'un positionnement spécialisé rend l'expert moins interchangeable ; s'en servir pour trier les demandes est une application du skill. Attention : le manifeste est d'Enns, pas de Baker ; les deux animent ensemble le podcast *2Bobs*.
- **Devoir de conseil** : le Code de déontologie des architectes (décret n° 80-217, modernisé par le décret n° 2026-568 du 26 juin 2026, en vigueur le 1er juillet 2026) impose d'informer le client dont les disponibilités paraissent manifestement insuffisantes (art. 36, version consolidée au 21 juillet 2026 publiée par le CNOA, architectes.org, consultée le 29/11/2026). Un écart programme/budget se **signale et se discute**, il ne justifie pas à lui seul un refus.

Les grilles de notation sont des outils de ce skill ; elles ne sont attribuées à aucun auteur.

## Procédure

### Étape 1 — Relever les faits sans interpréter
- **Objectif** : séparer ce que le client a écrit de ce que l'on suppose.
- **Actions** : extraire de la demande, mot pour mot quand c'est possible : projet, surface, adresse, budget, délai, qui écrit, au nom de qui, canal d'arrivée, prescripteur éventuel. Marquer chaque fait *déclaré* (par le client) ou *observé* (vérifié : cadastre, PLU, site de l'entreprise cliente).
- **Terminé quand** : la section « Faits » de la fiche est remplie et chaque ligne porte un statut.

### Étape 2 — Déterminer le type de client
- **Objectif** : appliquer les bonnes règles dès le départ.
- **Règles** :
  - Personne physique agissant pour elle-même, hors activité professionnelle → **particulier** (droit de la consommation : information précontractuelle, médiateur, rétractation si contrat hors établissement ou à distance — à traiter au contrat, voir `contrat-moe`).
  - Société, SCI, promoteur, association, commerçant pour ses locaux → **professionnel privé**.
  - Collectivité, établissement public, bailleur social public, État → **acheteur public** : la commande passe par le Code de la commande publique. Ne pas fixer de rendez-vous commercial « comme pour un particulier » : passer à l'étape 2 bis.
- **Terminé quand** : le type est indiqué, ou marqué « à confirmer » avec la question correspondante.

### Étape 2 bis — Acheteur public
- Demander s'il existe une consultation en cours ou prévue, son objet et son montant estimé.
- Pour un petit marché de services, l'acheteur peut contracter sans publicité ni mise en concurrence sous un seuil réglementaire (art. R2122-8 CCP : 60 000 € HT pour les services depuis le 1er avril 2026, décret n° 2025-1386 — vérifier le seuil en vigueur à la date de la demande). Au-delà, procédure formalisée ou adaptée : orienter vers `repondre-marche-public`.
- Décision par défaut : *compléments avant décision* tant que la procédure n'est pas connue.

### Étape 3 — Vérifier le cadre réglementaire
- **Objectif** : savoir si l'architecte est obligatoire et quelle autorisation est probable — sans l'affirmer au client à ce stade.
- **Actions** : appliquer l'arbre de `references/cadre.md` § 4 (loi n° 77-2, art. 3 et 4 ; art. R431-2 C. urb. : dispense pour une personne physique qui construit pour elle-même ≤ 150 m² de surface de plancher, appréciée après travaux pour une extension ; aucune dispense pour une personne morale ; pas d'obligation pour une déclaration préalable).
- **Règles** : ne jamais présenter le recours obligatoire comme un argument de pression ; l'indiquer exactement. Si la surface est proche du seuil ou incertaine → « à vérifier sur plans ». Ne jamais suggérer d'ajuster une surface pour passer sous le seuil.
- **Terminé quand** : la ligne « Cadre réglementaire » indique : autorisation probable, architecte obligatoire / non obligatoire / à vérifier, et la raison.

### Étape 4 — Confronter programme et budget
- **Objectif** : repérer un écart manifeste sans inventer de coût.
- **Actions** : noter le budget tel qu'annoncé (montant, périmètre : travaux seuls ? TTC ? honoraires inclus ?). Pour le comparer, n'utiliser que des références fournies par l'utilisateur (coûts constatés sur ses propres opérations, avec date et lieu) ou une estimation produite par un économiste ou le skill `estimation-financiere-btp`. Sans référence fournie : noter « cohérence non évaluée — à discuter en rendez-vous ».
- **Règles** :
  - Aucun ratio €/m² « habituel » inventé, même présenté comme indicatif.
  - Budget non communiqué → critère Budget à 0 et question prioritaire ; ce n'est pas un motif de refus en soi.
  - Écart manifeste selon les références de l'agence → décision *rendez-vous* ou *compléments* avec point « devoir de conseil : écart à exposer », jamais refus sur ce seul motif.
- **Terminé quand** : la ligne Budget indique le montant déclaré, son périmètre, la référence utilisée (ou son absence) et la conclusion.

### Étape 5 — Noter les 8 critères
- **Objectif** : rendre la décision traçable.
- **Actions** : noter de 0 à 2 avec la grille de `references/cadre.md` § 3 : Besoin, Budget, Décideur, Calendrier, Contraintes du site, Cadre réglementaire, Type de client et parcours d'achat, Adéquation agence. Justifier chaque note en une ligne.
- **Règles** : une note sans justification est invalide. « Inconnu » vaut 0 et génère une question.
- **Terminé quand** : le tableau est rempli et le total /16 calculé.

### Étape 6 — Appliquer les critères éliminatoires puis décider
- **Objectif** : passer de la note à une décision.
- **Actions** : vérifier d'abord les éliminatoires (`references/cadre.md` § 5), puis appliquer la table de décision ci-dessous.
- **Terminé quand** : une seule décision est retenue, avec 2 à 4 raisons et une prochaine action datée par l'utilisateur.

### Étape 7 — Préparer la suite
- *Rendez-vous* → lister les 3 points à approfondir et passer à `preparer-premier-rendez-vous`.
- *Compléments* → rédiger les questions (5 max) ; la réponse au client se fait avec `repondre-demande-entrante`.
- *Orientation* → nommer le type de professionnel ou de mission adapté (ex. maître d'œuvre, architecte d'intérieur, mission de conseil ponctuelle), sans nommer de confrère que l'utilisateur n'a pas cité.
- *Refus courtois* → motif formulé sans jugement sur le client ni dénigrement d'un confrère ; proposer une orientation quand c'est possible.

## Table de décision

| Situation | Décision |
|---|---|
| Un critère éliminatoire est rempli | Refus courtois ou orientation (selon le critère) |
| Acheteur public, procédure inconnue | Compléments avant décision |
| Total ≥ 11/16, aucun critère à 0 sur Besoin et Adéquation | Rendez-vous |
| Total ≥ 11/16 mais Budget ou Décideur à 0 | Rendez-vous **après** 1 à 3 questions préalables (téléphone de 15 min) |
| Total 7 à 10/16 | Compléments avant décision |
| Total ≤ 6/16, Adéquation à 2 | Compléments : la demande est floue, pas forcément mauvaise |
| Total ≤ 6/16, Adéquation ≤ 1 | Orientation ou refus courtois |
| Écart programme/budget manifeste selon les références de l'agence | Ne jamais refuser sur ce seul motif : rendez-vous ou compléments, en exposant l'écart (devoir de conseil) |
| Demande d'« un simple plan pour le permis » par un particulier sous le seuil de 150 m² | Rendez-vous ou orientation selon l'offre de l'agence ; préparer l'objection (`traiter-objections-honoraires`) |
| Demande de prix immédiat sans information | Compléments ; ne pas chiffrer (voir `repondre-demande-entrante`) |

Les seuils 11 et 6 sont des valeurs de départ du skill ; l'utilisateur peut les ajuster et doit le dire dans la fiche.

## Questions bloquantes types (à l'utilisateur)

À poser en un seul message, seulement si la demande ou le contexte n'y répondent pas :
1. Pouvez-vous coller le texte exact de la demande (ou votre note d'appel) ?
2. Le demandeur est-il un particulier, une société / SCI, ou un acheteur public ?
3. Quels projets votre agence veut-elle, et lesquels refuse-t-elle (type, zone, taille minimale) ?
4. Disposez-vous de coûts constatés sur vos propres opérations comparables (année, lieu, nature) ?
5. Quelle est votre charge actuelle : pouvez-vous accepter un nouveau projet dans les trois mois ?

## Erreurs fréquentes à éviter

| Erreur | Correction |
|---|---|
| Refuser parce que « le budget est trop bas » d'après une impression | Exposer l'écart à partir d'une référence citée ; décider sur les autres critères |
| Donner un rendez-vous à toute demande par crainte de perdre un client | Appliquer la table ; une demande floue reçoit d'abord des questions |
| Présenter le seuil de 150 m² comme « vous êtes obligés de prendre un architecte » sans vérifier le statut du demandeur et la surface après travaux | Appliquer l'arbre du cadre, dire « à vérifier sur plans » si besoin |
| Traiter un acheteur public comme un client privé | Étape 2 bis ; aucune offre hors procédure |
| Noter « inconnu » comme 1 « par prudence » | Inconnu = 0 et une question |

## Mode lot

Pour trier plusieurs demandes : remplir une ligne par demande dans le tableau de tri (`references/modele-livrable.md`, § Lot), trier par décision puis par total, et signaler les demandes à traiter dans la journée (calendrier court déclaré par le client, prescripteur important pour l'agence).

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. Le type de client est indiqué (ou « à confirmer » avec la question).
2. Le budget vient du client ; aucun ratio de coût inventé ; la référence de comparaison est citée ou son absence est dite.
3. La règle du recours à l'architecte est énoncée exactement (personne physique / morale, surface de plancher après travaux, permis / déclaration préalable).
4. Chaque note est justifiée ; une seule décision, avec raisons et prochaine action.
5. Aucun dénigrement de confrère, de dessinateur ou d'entreprise dans les motifs.

## Intégrité des données

- Séparer **observé** (source + date), **déclaré** (par le client), **hypothèse**, **recommandation**.
- Vérifier en ligne toute règle d'urbanisme citée (Géoportail de l'urbanisme, PLU de la commune) avec URL et date ; sinon « à relever ».
- Écrire « à relever » plutôt qu'un montant, une surface ou un délai plausible. Ne jamais inventer de source ; une note de bas de page ne légitime pas une donnée inventée.
- La fiche est un document **interne** : elle peut contenir les notes et la charge de l'agence, mais elle ne s'envoie pas au client.
- Données personnelles du demandeur : limitées au nécessaire (voir `repondre-demande-entrante` pour les règles CNIL).
- Qualifier n'est pas répondre : rien n'est envoyé au client par ce skill.

## Limites

- Ne rédige pas la réponse au demandeur : `repondre-demande-entrante`.
- Ne prépare pas le rendez-vous : `preparer-premier-rendez-vous`.
- Ne chiffre pas les honoraires : `devis-architecte`, puis `presenter-proposition-honoraires` ; objections sur le prix : `traiter-objections-honoraires`.
- Ne traite pas une consultation publique : `repondre-marche-public`.
- Demandes venant d'un prescripteur à suivre dans la durée : `developper-prescripteurs`. Analyse du taux de demandes qualifiées sur l'année : `analyser-ventes-agence`.
- Ne remplace ni un avis juridique ni une étude d'urbanisme ; les règles citées sont à revérifier à la date de la demande.
