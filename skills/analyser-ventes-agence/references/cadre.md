# Cadre — analyse des ventes d'une agence de maîtrise d'œuvre

Sources :
- David H. Maister, *Managing the Professional Service Firm*, Free Press, 1993 (recueil d'articles ; réédité ensuite) — typologie *Brains / Grey Hair / Procedure*, et rôles *finders / minders / grinders*. Vérifié via la fiche Wikipédia de l'ouvrage et des résumés publiés (commoncog.com, davidmaister.com), consultés le 29/11/2026. Certaines fiches indiquent une édition de 1997 : citer « 1993 (1re éd.) ».
- Analyse gagnés/perdus : guides de praticiens — Pragmatic Institute, « Eight Best Practices for Win-Loss Analysis » ; Forrester, blog et rapports sur les programmes win/loss ; Clozd, série « Win-Loss 101 » — consultés le 29/11/2026. Ces sources sont des éditeurs ou cabinets qui vendent ce service : leurs conseils sont des usages de praticiens, pas des normes.
- Gestion de pipeline par étapes à critères de sortie : pratique générale de la vente B2B, sans auteur unique ; les définitions ci-dessous sont des **outils de ce skill**.

Résumé avec nos mots ; aucune grille ci-dessous n'est attribuée à ces auteurs.

---

## 1. Étapes de l'entonnoir et critères de sortie (outil du skill)

| Étape | Entre quand… | Sort vers l'étape suivante quand… | Sorties possibles |
|---|---|---|---|
| E1 Demande reçue | Un prospect identifiable a contacté l'agence (formulaire, appel, courriel, prescripteur, plateforme) | La demande est qualifiée (projet, budget, calendrier, décideur compatibles avec la cible) — `qualifier-demande-projet` | Hors cible (refus agence), sans suite |
| E2 Demande qualifiée | Critères de qualification remplis | Un premier rendez-vous (visite, agence, visio) a **eu lieu** | Abandon client, refus agence |
| E3 Rendez-vous tenu | Rendez-vous daté et tenu | Une proposition d'honoraires a été **envoyée** | Pas de proposition demandée, refus agence |
| E4 Proposition envoyée | Proposition datée, mission et honoraires définis | Décision du client | Signée, perdue, abandon du projet, sans réponse |
| E5 Signée | Contrat ou lettre de mission signé (convention écrite préalable, art. 11 du Code de déontologie) | — | — |

Marchés publics : entonnoir séparé — avis repérés → candidatures déposées → admis à remettre une offre (procédures restreintes, concours) → offres remises → attribués.

« En cours » : affaire sans issue à la date d'extraction. Elle compte dans les volumes, pas dans les taux.

## 2. Indicateurs (calculés uniquement sur les données de l'agence)

| Indicateur | Numérateur | Dénominateur |
|---|---|---|
| Taux de qualification | E2 | E1 décidées (qualifiées + hors cible + sans suite) |
| Taux de rendez-vous | E3 | E2 hors en cours |
| Taux de proposition | E4 | E3 hors en cours |
| Taux de signature | E5 | E4 décidées (signées + perdues + abandons + sans réponse) |
| Taux global | E5 | E2 décidées |
| Délai de premier contact | médiane (date 1re réponse − date demande) | demandes avec les deux dates |
| Cycle de vente | médiane (date signature − date demande) | signées |
| Honoraires signés | somme HT | période, par source / type de client |
| Ratio honoraires / travaux | honoraires HT / travaux estimés HT | à mission comparable seulement |

## 3. Règles de calcul (outil du skill)

- Afficher « n/N (x %) ». Si N < 10 : « n/N » seulement + « effectif faible ».
- Comparer deux segments seulement si chacun a N ≥ 10 affaires décidées ; sinon les décrire.
- Délais : médiane et étendue (min–max) ; pas de moyenne seule.
- Cohorte : la période porte sur la date de la demande ; préciser la date d'extraction.
- Ces seuils sont des garde-fous de lecture, pas des tests statistiques ; avec de petits effectifs, une différence peut être due au hasard — le dire.

## 4. Taxonomie des motifs de perte (outil du skill)

| Code | Motif | Exemple | Piège |
|---|---|---|---|
| P1 | Prix à mission équivalente | Confrère retenu pour la même mission complète, moins cher | Ne coder P1 que si l'équivalence est vérifiée |
| P2 | Périmètre | Client parti vers un dessinateur pour le permis seul, un constructeur, une entreprise « clé en main » | Souvent codé à tort « prix » |
| P3 | Confiance / relation | Préférence pour un autre professionnel recommandé, mauvais ressenti au rendez-vous | |
| P4 | Délai / disponibilité | L'agence ne pouvait pas démarrer à temps | |
| P5 | Projet abandonné ou reporté | Financement refusé, achat non conclu, projet non autorisable | Ce n'est pas une perte commerciale au sens strict : à isoler |
| P6 | Sans réponse | Silence après la proposition | Jamais reclassé sans entretien |
| P7 | Refus de l'agence | Hors cible, risque, budget irréaliste (art. 36 : informer si budget manifestement insuffisant) | Décision volontaire, à part |
| P0 | Non renseigné | | À réduire par le plan de collecte |

Chaque perte porte aussi : **déclaré** (motif donné ou noté) ou **vérifié** (entretien).

## 5. Lecture Maister : nature des missions et honoraires

| Type | Problème du client | Ce qu'il achète | Signe dans les données |
|---|---|---|---|
| *Brains* | Inédit, complexe (site contraint, programme atypique) | L'expertise et la créativité | Peu de concurrence directe, sensibilité au prix plus faible |
| *Grey Hair* | Connu, mais l'expérience évite les erreurs (extension en zone protégée, réhabilitation) | L'expérience | Les références comparables pèsent dans la décision |
| *Procedure* | Bien identifié (permis de maison individuelle standard) | L'efficacité, le prix, le délai | Concurrence de dessinateurs et d'offres forfaitaires ; pertes P1/P2 |

Usage : classer les propositions ; comparer taux de signature et ratio honoraires/travaux par type (si N suffisant). Une agence dont le discours est *Brains* et les demandes *Procedure* perd sur P2 : décision de positionnement ou de filtrage, pas de remise.

## 6. Arbre de décision (outil du skill)

1. Le plus grand écart de volume entre deux étapes consécutives (en nombre d'affaires perdues) désigne le goulet.
2. Goulet E1→E2 → ciblage et qualification. E2→E3 → réactivité et prise de rendez-vous. E3→E4 → premier rendez-vous. E4→E5 → proposition, objections, relance.
3. Croiser avec les motifs : P2 dominant → présentation de la mission ; P1 vérifié dominant → valeur puis prix ; P6 dominant → relance et clarté de la proposition ; P5 dominant → qualification financière plus tôt.
4. Si aucune étape n'a N ≥ 10 → décision unique : collecter.
