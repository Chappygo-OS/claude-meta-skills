# Exemple fictif — analyse des ventes d'une agence d'architecture

> **Exemple fictif.** L'agence, les clients et tous les chiffres sont inventés pour illustrer la méthode. Ils ne décrivent aucune agence réelle et ne constituent ni des moyennes ni des références de marché.

## Entrée fournie par l'utilisateur

« Atelier Vercors Lignes, 3 personnes dont 2 architectes, près de Grenoble. Nous avons l'impression de faire beaucoup de propositions pour peu de signatures, et beaucoup de gens nous disent "trop cher". Voici notre tableur des demandes d'octobre 2025 à septembre 2026. » (64 lignes, dont 3 consultations publiques.)

Questions bloquantes posées (en une fois) :
1. La colonne « source » est-elle remplie à la réception ou après coup ?
2. Les honoraires indiqués sont-ils ceux proposés ou ceux signés ?
3. Avez-vous un objectif de signatures ou d'honoraires pour 2027 ?

Réponses : source remplie à la réception, sauf 2 lignes ; les deux colonnes existent ; objectif : 10 signatures par an sans baisse d'honoraires.

---

## Livrable (extraits)

### Analyse des ventes — Atelier Vercors Lignes — cohorte oct. 2025 – sept. 2026 — extraction du 15/11/2026
**Périmètre** : 61 demandes privées + 3 consultations publiques (entonnoir dédié).
**Valeurs manquantes** : date de première réponse (14), concurrent retenu (9 pertes sur 11), source (2).
**Normalisation** : 2 doublons fusionnés (même client relancé) ; « Houzz », « annuaire en ligne » regroupés en « plateforme ».

### 1. Synthèse
- Goulet principal : propositions → signatures, 7/18 (39 %) des propositions décidées.
- Motif de perte dominant : périmètre (P2), 3 cas dont 2 vérifiés ; « prix » à mission équivalente : 1 cas, déclaré seulement.
- Sources : prescripteurs et anciens clients signent 6 des 7 contrats, mais chaque source compte moins de 10 affaires décidées.
- Décisions : options de mission, filtrage du site, relance, arrêt des remises sans réduction de mission, collecte.
- Limite : effectifs faibles ; aucune conclusion par source n'est définitive.

### 2. Tableau de bord — entonnoir
| Étape | Volume | Sorties | En cours | Taux vers l'étape suivante | Délai médian (min–max) |
|---|---|---|---|---|---|
| E1 Demandes reçues | 61 | Hors cible 16, sans suite 5 | 0 | 40/61 (66 %) | Premier contact : 4 j (0–15), sur 47 demandes |
| E2 Qualifiées | 40 | Abandon client 9 | 5 | 26/35 (74 %) | Demande → RDV : 19 j (5–48) |
| E3 Rendez-vous tenus | 26 | Pas de proposition demandée 5 | 0 | 21/26 (81 %) | RDV → proposition : 12 j (3–30) |
| E4 Propositions envoyées | 21 | Perdues 6, abandon projet 2, sans réponse 3 | 3 | 7/18 (39 %) | Proposition → décision : 24 j (6–61) |
| E5 Signées | 7 | — | — | — | Cycle : 58 j (31–97) |

Taux global : 7/32 (22 %) des demandes qualifiées décidées.

### 3. Par type de client
| Type | Demandes | Qualifiées | Propositions | Signées | Taux de signature | Honoraires signés HT |
|---|---|---|---|---|---|---|
| Particulier | 52 | 33 | 17 | 5 | 5/14 (36 %) | 96 400 € |
| Professionnel privé | 9 | 7 | 4 | 2 | 2/4 — effectif faible | 58 000 € |
| Acheteur public | 3 candidatures | 1 admise à remettre une offre | 1 offre | 0 | 0/1 — effectif faible | — |

### 4. Par source
| Source | Demandes | Propositions décidées | Signées | Taux de signature | Honoraires signés HT | Statut |
|---|---|---|---|---|---|---|
| Site internet | 27 | 7 | 1 | 1/7 — effectif faible | 14 200 € | Observé |
| Prescripteurs (notaire, agents, entreprises) | 14 | 5 | 3 | 3/5 — effectif faible | 71 500 € | Observé |
| Anciens clients, bouche-à-oreille | 12 | 4 | 3 | 3/4 — effectif faible | 68 700 € | Observé |
| Plateformes | 6 | 2 | 0 | 0/2 — effectif faible | 0 € | Observé |
| Inconnue | 2 | 0 | 0 | — | — | À relever |

Lecture : le site apporte 27 demandes sur 61, dont 12 des 16 hors cible. Différence de signature entre sources : à confirmer, aucune source n'atteint 10 affaires décidées.

### 5. Pertes (propositions décidées non signées : 11)
| Code | Motif | Nombre | Vérifié | Commentaire |
|---|---|---|---|---|
| P2 | Périmètre (dessinateur pour le permis seul) | 3 | 2 | Les deux clients interrogés pensaient que « la mission complète » était obligatoire |
| P1 | Prix à mission équivalente | 1 | 0 | Déclaré par le client, équivalence non vérifiée |
| P3 | Confiance / relation | 1 | 0 | |
| P5 | Projet abandonné (financement) | 2 | 0 | Hors perte commerciale stricte |
| P6 | Sans réponse | 3 | 0 | **Hypothèse** : une partie relève de P2 — à tester par entretiens |
| P0 | Non renseigné | 1 | — | |

### 6. Honoraires et mission
| Type de mission | Nature (Maister) | Propositions | Signées | Ratio honoraires/travaux | Remises sans réduction de mission |
|---|---|---|---|---|---|
| Mission complète (ESQ → AOR) | 4 Procedure, 7 Grey Hair, 2 Brains | 13 | 5/11 décidées | médiane 10,8 % (9,5–12,6 %) | 4 (dont 3 signées) |
| Permis seul (ESQ → PC) | Procedure | 8 | 2/7 — effectif faible | forfaits, ratio non pertinent | 0 |

Lecture : l'agence ne propose qu'une formule par demande ; les pertes P2 concernent toutes des propositions de mission complète pour des extensions « Procedure ».

### 7. Décisions
| # | Constat | Cause | Décision | Responsable | Échéance | Indicateur | Skill |
|---|---|---|---|---|---|---|---|
| 1 | 3 pertes P2 sur 11, 2 vérifiées | Vérifiée (2) | Présenter deux options de mission chiffrées, avec ce que chacune exclut, sur les 10 prochaines propositions | Associée A | 01/2027 | Pertes P2 ; signatures / propositions décidées | `presenter-proposition-honoraires` |
| 2 | 12 hors cible sur 27 demandes du site | Observé | Préciser sur la page contact les projets acceptés et le seuil de mission | Associé B | 12/2026 | Part des demandes du site hors cible | `qualifier-demande-projet` |
| 3 | 3 sans réponse + 3 en cours au-delà de 24 j | Observé | Protocole de relance calé sur le délai médian de décision de l'agence (24 j) | Assistante | 12/2026 | Nombre de « sans réponse » | `relancer-devis` |
| 4 | 4 remises sans réduction de mission | Observé | Plus de remise sans retrait d'une prestation explicite | Associés | Immédiat | Remises sans réduction | `traiter-objections-honoraires` |
| 5 | 14 dates de première réponse et 9 concurrents manquants | Observé | Plan de collecte + 6 entretiens gagnés/perdus | Associée A | 03/2027 | Champs manquants < 2 par trimestre | — |

Hypothèse explicitée (décision 1) : présenter deux options réduira les pertes P2 sans baisser les honoraires moyens signés ; elle sera testée sur les 10 prochaines propositions, puis revue.

### 8. Plan de collecte (extrait)
| Champ | Pourquoi | Outil | Qui | Quand |
|---|---|---|---|---|
| Date de première réponse | Délai de premier contact | Tableur | Assistante | À la réponse |
| Concurrent retenu (type) | Distinguer P1 de P2 | Tableur | Associé en charge | À la clôture |
| Nature (Maister) | Lire honoraires et pertes par type | Tableur | Associé en charge | Après le RDV |

### 10. Prochaine revue
Mai 2027, sur la cohorte octobre 2026 – mars 2027.
