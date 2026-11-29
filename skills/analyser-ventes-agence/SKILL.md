---
name: analyser-ventes-agence
description: "Analyser les ventes d'une agence d'architecture, d'architecture intérieure ou de maîtrise d'œuvre à partir de SES PROPRES données : entonnoir demandes → rendez-vous → propositions → signatures, taux de transformation calculés uniquement sur ses chiffres, délais, motifs de perte (avec entretiens gagnés/perdus), niveau d'honoraires rapporté à la mission, répartition par type de client et par source (prescripteurs, site, plateformes, marchés publics). Livre un tableau de bord, 3 à 5 décisions et la liste des données à commencer à relever. Utiliser pour un bilan semestriel ou annuel, quand le carnet se vide, quand on « signe peu » sans savoir pourquoi. N'utilise aucun benchmark externe et ne fait pas de prévision comptable."
---

# Analyser les ventes de l'agence

Les agences de maîtrise d'œuvre ont souvent le sentiment de « faire beaucoup de devis pour peu de signatures » sans pouvoir dire à quelle étape elles perdent, pour quels clients ni pourquoi. Ce skill reconstitue l'entonnoir commercial à partir des données de l'agence, calcule ce qui peut l'être honnêtement, recueille les motifs de perte réels et en tire un petit nombre de décisions. Il ne compare jamais l'agence à une « moyenne du secteur » : aucune n'est utilisée.

## Ce que produit ce skill

- Un **tableau de bord** à colonnes fixes : volumes et taux par étape, délais médians, honoraires, ventilés par type de client et par source.
- Une **analyse des pertes** : motifs codés, distinction déclaré / vérifié par entretien.
- Une lecture du **niveau d'honoraires rapporté à la mission** (à partir des propositions de l'agence uniquement).
- **3 à 5 décisions** argumentées, chacune reliée à un chiffre du tableau, avec la donnée qui dira dans 6 mois si elle a marché.
- Un **plan de collecte** : les champs à relever dès maintenant.
- Longueur indicative : 3 à 6 pages. Format exact : `references/modele-livrable.md`.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Liste des demandes sur une période (tableur, CRM, carnet, boîte mail) avec une ligne par demande | Indispensable | Proposer le gabarit de `references/dictionnaire-donnees.md` et une reconstitution à partir des courriels et propositions envoyées |
| Pour chaque demande : date, source, type de client, type de projet, étape atteinte, issue | Indispensable | Colonne « à relever » ; la ligne compte dans les volumes mais pas dans les taux concernés |
| Propositions envoyées : date, mission proposée (phases), honoraires HT, montant de travaux estimé | Indispensable pour l'analyse des honoraires | Analyse des honoraires omise et signalée |
| Date de signature du contrat ou de la lettre de mission | Utile | Taux de signature calculé, délais « à relever » |
| Motifs de perte (déclarés, notes) | Utile | « Non renseigné » ; proposer des entretiens gagnés/perdus |
| Objectifs de l'agence (volume, type de projets, honoraires) | Utile | Décisions formulées sans objectif chiffré ; le demander |
| Capacité de production (personnes, charge) | Utile | Hypothèse explicite |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois. Si les données arrivent sous forme brute (export CRM, liste de courriels), les normaliser d'abord selon `references/dictionnaire-donnees.md` et montrer à l'utilisateur les règles de normalisation appliquées.

## Cadre

Trois apports (détails : `references/cadre.md`) :

1. **Définition des étapes de l'entonnoir avec critères de sortie** — pratique courante de gestion de pipeline : une affaire ne change d'étape que sur un fait vérifiable (rendez-vous tenu, proposition envoyée, contrat signé). Les définitions précises sont un outil de ce skill, alignées sur la série (`qualifier-demande-projet`, `preparer-premier-rendez-vous`, `presenter-proposition-honoraires`).
2. **Analyse gagnés/perdus (*win/loss analysis*)** — pratique issue du marketing produit et de la vente B2B : interroger les clients signés et perdus peu après la décision, avec des questions ouvertes, pour remplacer les motifs supposés par des motifs observés. Les guides de praticiens (Pragmatic Institute, Forrester, Clozd) recommandent un entretien proche de la décision et un interlocuteur perçu comme neutre ; ce sont des recommandations de praticiens, pas des résultats de recherche.
3. **David Maister, *Managing the Professional Service Firm*** (Free Press, 1993) — distinction des missions *Brains* (problème inédit, forte part de temps senior), *Grey Hair* (problème connu où l'expérience compte) et *Procedure* (problème bien identifié, méthode éprouvée). Ce skill l'utilise pour lire le mix de projets et le niveau d'honoraires : une agence qui vend des missions « Procedure » au prix « Brains », ou l'inverse, le voit dans ses chiffres.

## Procédure

### Étape 1 — Normaliser les données
- **Objectif** : une ligne par demande, des champs comparables.
- **Actions** : appliquer `references/dictionnaire-donnees.md` : types de client (particulier / professionnel privé / acheteur public), sources, types de projet, étapes, issues, motifs. Dédoublonner (même client, même projet). Isoler les marchés publics dans un entonnoir distinct.
- **Règles** : ne jamais compléter une valeur manquante par déduction ; marquer « à relever ». Toute règle de recodage est listée dans le livrable.
- **Terminé quand** : le jeu de données compte N lignes, avec le nombre de valeurs manquantes par champ.

### Étape 2 — Reconstituer l'entonnoir
- **Objectif** : savoir combien d'affaires atteignent chaque étape.
- **Actions** : compter par étape : demandes reçues → demandes qualifiées → premiers rendez-vous tenus → propositions envoyées → signatures ; plus les sorties (refusée par l'agence, abandon client, perdue, sans réponse, en cours).
- **Règles** : raisonner par **cohorte** (demandes reçues pendant la période) et exclure des taux les affaires encore « en cours » ; les montrer à part. Une affaire passe une étape seulement si le fait de sortie est daté.
- **Terminé quand** : le tableau des volumes par étape est rempli, affaires en cours séparées.

### Étape 3 — Calculer les taux et les délais
- **Objectif** : localiser les pertes.
- **Actions** : taux d'étape à étape (ex. propositions signées / propositions décidées) et taux global (signatures / demandes qualifiées). Délais **médians** : demande → premier contact, demande → rendez-vous, rendez-vous → proposition, proposition → décision.
- **Règles de calcul** (`references/cadre.md`, section 3) : afficher toujours le nombre à côté du pourcentage (« 6/14 ») ; effectif inférieur à 10 → afficher le ratio sans pourcentage et le mention « effectif faible » ; ne comparer deux segments que si chacun compte au moins 10 affaires décidées. Médiane plutôt que moyenne pour les délais. Aucune comparaison avec un taux « du secteur ».
- **Terminé quand** : chaque taux a son numérateur, son dénominateur et sa période.

### Étape 4 — Ventiler par type de client et par source
- **Objectif** : voir quelles demandes valent la peine.
- **Actions** : refaire volumes et taux pour particulier / professionnel privé / acheteur public, et par source (prescripteur nommé ou famille, site, plateforme, bouche-à-oreille, ancien client, marché public). Ajouter les honoraires signés par source.
- **Règles** : si une source apporte beaucoup de demandes mais peu de signatures, regarder les motifs avant de conclure ; une source avec moins de 10 affaires décidées reste « à suivre ».
- **Terminé quand** : le tableau croisé est rempli et les sources « inconnues » sont comptées.

### Étape 5 — Analyser les pertes
- **Objectif** : remplacer « trop cher » par des motifs précis.
- **Actions** : coder chaque perte avec la taxonomie de `references/cadre.md` (section 4) ; distinguer motif **déclaré** (par le client ou noté par l'agence) et motif **vérifié** (entretien). Proposer 5 à 10 entretiens gagnés/perdus avec `references/guide-entretiens.md`.
- **Règles** : « prix » n'est retenu comme motif principal que si la mission comparée était équivalente ; sinon coder « périmètre » (le client a choisi un dessinateur pour le seul permis, une entreprise avec conception intégrée…). « Sans réponse » reste une catégorie à part, jamais reclassée en « prix ». Les entretiens avec des particuliers sont des traitements de données personnelles : information, accord pour la prise de notes, pas d'enregistrement sans accord, résultats anonymisés.
- **Terminé quand** : le tableau des motifs est rempli avec la part déclarée et vérifiée, et la liste des entretiens à mener existe.

### Étape 6 — Lire les honoraires rapportés à la mission
- **Objectif** : savoir si l'agence se perd sur le prix, sur le périmètre ou sur la façon de présenter la mission.
- **Actions** : pour chaque proposition, noter la mission (phases proposées, ex. ESQ → AOR, ou permis seul), les honoraires HT, le montant de travaux estimé, le mode (pourcentage ou forfait). Calculer le ratio honoraires / travaux **à mission comparable** uniquement. Classer les projets *Brains / Grey Hair / Procedure* (Maister).
- **Règles** : comparer les propositions de l'agence entre elles, jamais à un barème externe. Une remise accordée sans réduction de mission est signalée (`traiter-objections-honoraires`). Moins de 5 propositions par type de mission → description qualitative seulement.
- **Terminé quand** : le tableau honoraires × mission × issue est rempli et les écarts notables sont décrits.

### Étape 7 — Décider (3 à 5 décisions)
- **Objectif** : transformer l'analyse en actions.
- **Actions** : pour chaque décision : constat chiffré (avec n), cause probable (déclarée / vérifiée / hypothèse), action, responsable, échéance, indicateur de suivi. Utiliser l'arbre de décision de `references/cadre.md` (section 5).
- **Règles** : une décision par goulet d'étranglement ; pas plus de 5 ; une décision fondée sur un effectif faible est formulée comme un test, pas comme une conclusion.
- **Terminé quand** : chaque décision renvoie à une ligne du tableau de bord.

### Étape 8 — Plan de collecte
- **Objectif** : que la prochaine analyse soit plus solide.
- **Actions** : lister les champs manquants à relever dès maintenant, l'outil, la personne, le moment de saisie (ex. « source » à la première réponse, « motif » à la clôture).
- **Terminé quand** : chaque champ « à relever » du tableau de bord a son propriétaire et son moment de saisie.

### Mode sans données structurées
Si l'agence n'a aucun suivi : ne pas produire de taux. Reconstituer ce qui est sûr (propositions envoyées et contrats signés sur 12 mois, à partir des documents), livrer le dictionnaire de données comme gabarit, prévoir 5 entretiens gagnés/perdus, et fixer une revue à 6 mois. Le livrable est alors un « état des lieux + plan de collecte », annoncé comme tel en tête.

### Mode suivi (revue périodique)
Si une analyse précédente existe : reprendre ses décisions, comparer chaque indicateur de suivi à sa valeur de départ (mêmes définitions, même méthode de cohorte), dire ce qui a été appliqué ou non, puis seulement ajouter de nouvelles décisions. Ne pas conclure à un effet si l'effectif reste faible.

## Questions bloquantes types

À adapter et à poser en un seul message, seulement si les données n'y répondent pas :
1. Sous quelle forme sont vos demandes (tableur, CRM, boîte mail) et sur quelle période ?
2. La source de chaque demande est-elle notée à la réception, après coup, ou pas du tout ?
3. Les honoraires disponibles sont-ils ceux proposés, ceux signés, ou les deux ?
4. Avez-vous noté pourquoi vous perdez des affaires, et par qui ?
5. Quel objectif l'agence se fixe-t-elle (nombre de projets, type, honoraires) ?

## Erreurs à éviter

- Calculer un taux de signature sur toutes les propositions, y compris celles encore en attente : le taux paraît plus bas qu'il n'est.
- Comparer « 2 sur 3 » à « 5 sur 12 » en pourcentages et en tirer une décision d'investissement.
- Conclure « trop cher » sur la base des seuls messages de refus.
- Mélanger particuliers, professionnels et marchés publics dans un même taux.
- Ajouter une « moyenne du secteur » trouvée sur un blog pour donner du relief au tableau.

## Règles de décision essentielles

| Constat (données de l'agence) | Piste de décision |
|---|---|
| Beaucoup de demandes non qualifiées | Filtrer plus tôt : `qualifier-demande-projet`, page de contact plus explicite |
| Délai de premier contact long et pertes « sans réponse » | Organisation de réponse : `repondre-demande-entrante` |
| Rendez-vous tenus mais peu de propositions demandées | Travailler le premier rendez-vous : `preparer-premier-rendez-vous` |
| Propositions perdues sur « périmètre » | Présenter la mission complète et ses options : `presenter-proposition-honoraires` |
| Pertes « prix » à mission équivalente vérifiée | Revoir la justification de valeur, puis le prix : `traiter-objections-honoraires` |
| Propositions sans décision au-delà du délai médian | Relance structurée : `relancer-devis` |
| Une source signe nettement mieux (n ≥ 10 par source) | Investir : `developper-prescripteurs`, `valoriser-references` |
| Marchés publics : candidatures nombreuses, peu retenues | Analyse dédiée : `repondre-marche-public` |
| Effectifs trop faibles partout | Pas de conclusion ; plan de collecte prioritaire, revue à 6 mois |

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. Chaque taux affiche numérateur, dénominateur et période ; aucun pourcentage sur un effectif inférieur à 10.
2. Aucun benchmark, taux « moyen » ou barème externe ; seules les données de l'agence.
3. Les affaires en cours sont exclues des taux et montrées à part.
4. Chaque motif de perte indique s'il est déclaré ou vérifié ; « sans réponse » n'est pas reclassé.
5. 3 à 5 décisions, chacune reliée à un chiffre et à un indicateur de suivi.

## Intégrité des données

- Séparer **observé** (donnée de l'agence, période), **déclaré** (par l'utilisateur ou ses clients), **hypothèse**, **recommandation**.
- Vérifier en ligne toute entité nommée et tout chiffre déterminant externe ; noter URL et date.
- Écrire « à relever » plutôt qu'un chiffre plausible. Jamais de source, de citation client ou de chiffre inventé ; une note de bas de page ne légitime pas une donnée inventée.
- Ce tableau de bord est interne : honoraires, marges et données personnelles des clients ne sortent pas de l'agence ; anonymiser les noms de clients dans le livrable.
- Préparer n'est pas envoyer : aucun entretien n'est sollicité, aucun outil modifié sans accord.

## Limites

- Pas de prévision de chiffre d'affaires ni de comptabilité ; pas de calcul de rentabilité par projet sans les temps passés.
- Pas de benchmark externe : si l'utilisateur en veut un, demander une source publiée et datée, et l'indiquer avec son périmètre.
- Les décisions renvoient aux skills de la série : `qualifier-demande-projet`, `repondre-demande-entrante`, `preparer-premier-rendez-vous`, `presenter-proposition-honoraires`, `traiter-objections-honoraires`, `relancer-devis`, `developper-prescripteurs`, `repondre-marche-public`, `valoriser-references`.
- Pour le parcours client hors vente (avant la demande, après la livraison) : `analyser-parcours-client` (série marketing).
