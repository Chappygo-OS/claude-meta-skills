# Exemple fictif — programme prescripteurs d'une agence d'architecture

> **Exemple fictif.** L'agence, les personnes, les structures et les chiffres sont inventés pour illustrer la méthode. Ils ne décrivent aucune entreprise réelle et ne constituent pas des références de marché.

## Entrée fournie par l'utilisateur

« Atelier Pradelle, SARL d'architecture, deux architectes inscrits à l'Ordre, près d'Angers. Nous faisons surtout des extensions et rénovations de maisons pour des particuliers, entre 80 000 et 300 000 € de travaux. Presque tout vient du bouche-à-oreille et d'un menuisier qui nous envoie des clients. Il nous propose 3 % sur les chantiers qu'il obtient grâce à nous. On veut d'autres sources. »

Questions bloquantes posées (en une fois) :
1. Sur vos 20 derniers projets signés, savez-vous qui vous a recommandés ?
2. Avez-vous un lien personnel ou financier avec une entreprise du bâtiment ?
3. Combien d'heures par mois pouvez-vous consacrer à ce réseau ?

Réponses : 20 projets sur 2025–2026 : 9 anciens clients, 6 le menuisier, 2 un notaire, 3 inconnus. Aucun lien déclaré. 4 heures par mois.

---

## Livrable (extraits)

### Programme prescripteurs — Atelier Pradelle — novembre 2026
**Structure** : SARL d'architecture inscrite. **Zone** : agglomération d'Angers. **Temps** : 4 h/mois (déclaré).

### 1. Synthèse
- Sources : 6 signatures sur 20 viennent d'une seule entreprise (30 %) — dépendance modérée, et relation à assainir.
- Familles prioritaires : notaires, agents immobiliers spécialisés dans l'ancien, anciens clients.
- Exclu : la proposition de 3 % du menuisier (voir section 4).
- 5 prescripteurs A.
- Prochaine action : appel au notaire déjà prescripteur avant le 15 décembre.

### 2. D'où viennent les projets aujourd'hui
| Source | Demandes | Signatures | Période | Statut |
|---|---|---|---|---|
| Anciens clients | à relever | 9 | 2025–2026 | Déclaré |
| Menuisier (entreprise) | à relever | 6 | 2025–2026 | Déclaré |
| Notaire | à relever | 2 | 2025–2026 | Déclaré |
| Inconnue | à relever | 3 | 2025–2026 | Déclaré |

Le nombre de demandes par source n'est pas suivi : à relever dès maintenant (`analyser-ventes-agence`).

### 4. Contrôle d'indépendance
| Prescripteur | Flux d'argent ? | Lien d'intérêt ? | Risque d'avis biaisé ? | Statut | Condition |
|---|---|---|---|---|---|
| Menuisier — offre de 3 % | Oui, reçu par l'agence | Non déclaré | Oui : l'agence analyserait les devis d'une entreprise qui la paie | **Exclu tel quel** | Refuser la commission (art. 3, 8, 13, 46) ; la relation peut continuer sans contrepartie si ses offres restent mises en concurrence et jugées objectivement |
| Notaires | Non | Non | Faible | Compatible | Respect du secret sur les dossiers |
| Agents immobiliers | Non | Non | Faible | Compatible | Aucune promesse de faisabilité sans étude |

Message de réponse au menuisier : adapté du modèle 7 de `messages-types.md`.

### 5. Priorisation (extrait)
| Prescripteur | Famille | Vol. | Préc. | Adéq. | Rel. | Coût | Indép. | Score | Classe |
|---|---|---|---|---|---|---|---|---|---|
| Étude notariale déjà prescriptrice | Notaire | 2 | 3 | 3 | 3 | 2 | OK | 13 | A |
| Agence immobilière spécialisée maisons anciennes (à identifier) | Agent | 2 | 3 | 3 | 0 | 2 | OK | 10 | B → A si rencontre |
| Anciens clients satisfaits (9) | Ancien client | 1 | 3 | 3 | 3 | 3 | OK | 13 | A |
| Menuisier, sans commission | Entreprise | 2 | 1 | 2 | 3 | 3 | Sous conditions | 11 | A |
| Courtier en crédit local | Banque/courtier | 2 | 2 | 2 | 0 | 2 | OK | 8 | B |

Hypothèse explicitée : le volume des agents immobiliers est estimé à partir du nombre de maisons anciennes en vente qu'ils affichent ; à confirmer en rendez-vous.

### 6. Échange de valeur (extrait)
| Famille | Gain pour le prescripteur | Gain pour son client | Preuve | Exclu |
|---|---|---|---|---|
| Notaire | Un architecte assuré à citer sur les questions de travaux et d'autorisation | Contrat écrit, réponse rapide | Attestation d'assurance, 3 réalisations publiables | Partage d'honoraires |
| Agent immobilier | Premier avis prudent sous 72 h sur le potentiel d'un bien (délai que l'agence s'engage à tenir) | Achat mieux éclairé | Fiche « 5 questions avant d'acheter une maison à agrandir » | Garantie de constructibilité ; commission |

### 8. Rythme
A : un contact utile toutes les 6 à 8 semaines (choix de l'agence pour tenir 4 h/mois). B : un par trimestre.

### 10. Déontologie et RGPD
- Articles appliqués : 3, 8, 13, 14, 15, 18–19, 46 (version consolidée au 21/07/2026).
- À vérifier auprès du conseil régional de l'Ordre : aucun point ouvert, la commission étant refusée.
- Fiche de suivi : coordonnées professionnelles uniquement ; mention d'opposition dans le premier courriel ; revue de conservation 3 ans après le dernier contact émanant du prescripteur (référentiel CNIL 2021).

### 11. À relever
Demandes par source depuis janvier 2025 (agence) ; nom des agences immobilières spécialisées dans l'ancien (à vérifier sur leurs sites) ; accord des anciens clients pour être cités comme références (`valoriser-references`).
