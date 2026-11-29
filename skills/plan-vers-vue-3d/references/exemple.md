# Exemple fictif — maison de plain-pied « Les Aulnes »

> **Exemple fictif.** Projet, agence et client inventés. Aucune image réelle de tiers.

## Demande
Une architecte d'une agence de deux personnes envoie le plan RDC (export PDF) d'une maison de plain-pied de 104 m² et demande « une axonométrie pour que les clients comprennent les espaces, rendez-vous jeudi ». Elle travaille dans Gemini.

## 1. Fiche de cadrage
| Élément | Contenu | Statut |
|---|---|---|
| Base | Plan RDC, traits noirs, cartouche en bas à droite (nom des clients visible) | Observé |
| Finalité | Client (rendez-vous) → risque moyen | Déclaré |
| Vue | Axonométrie 45° depuis le sud-est, toit retiré | Recommandation |
| Figés | Emprise en L, 6 pièces, ouvertures, pas d'étage | Observé |
| Libres | Sols, lumière ; mobilier en passe 3 | Déclaré |
| Hypothèses | Hauteur sous plafond 2,50 m ; toiture non représentée | Hypothèse |
| À relever | Largeur exacte de la baie du séjour (cote illisible sur l'export) | À relever |

Action préalable : cartouche rogné (nom des clients) avant envoi à Gemini.

## 2. Inventaire validé
- Emprise : plan en L, aile longue est-ouest, aile courte au nord-est.
- 6 pièces : séjour-cuisine au sud ; entrée au centre ; 2 chambres au nord ; salle d'eau entre les chambres ; cellier dans l'aile courte.
- Ouvertures : sud 3 (dont 1 baie coulissante), est 1, nord 2, ouest 1. Porte d'entrée à l'est.
- Niveaux : 1.

## 3. Prompts
Passe 1 (Nano Banana) : gabarit « volume brut » de `prompts.md`, avec l'inventaire ci-dessus.
Passe 2 : sols (parquet chêne clair, carrelage gris clair en salle d'eau et cellier).
Passe 3 : mobilier simple (canapé, table, lits), style maquette.

## 4. Journal de contrôle
| Image | Pièces | Cloisons | Emprise | Ouvertures | Texte | Écart | Action |
|---|---|---|---|---|---|---|---|
| P1-a | 6 | OK | L conservé | Sud **4** | Aucun | Baie ajoutée en façade sud, à côté de la baie coulissante | Correction ciblée |
| P1-b | 6 | OK | OK | S3 E1 N2 O1 | Aucun | Aucun | Validée |
| P2 | 6 | OK | OK | OK | Aucun | Teinte du parquet plus foncée que demandé (mineur) | Acceptée, notée |
| P3 | 6 | **cloison ajoutée** entre séjour et cuisine | OK | OK | Aucun | Cloison inventée | Correction ciblée → P3-b validée |

Prompt de correction P1 :
```
Dans l'image précédente, la façade sud compte 4 ouvertures au lieu de 3. Supprime uniquement la fenêtre ajoutée à droite de la baie coulissante et remplace-la par un mur plein. Ne change rien d'autre.
[Bloc « à conserver strictement » recopié]
```

## 5. Mentions et message client
Sur l'image : « Image d'intention, non contractuelle — ne vaut pas plan. » Pas de mention IA sur l'image : axonométrie stylisée, montrée en rendez-vous, non diffusée (choix prudent à revoir si elle est publiée).

Message : « Voici une vue en volume pour vous aider à visualiser les espaces. Elle a été produite avec un outil d'IA à partir de notre plan ; les dimensions et finitions de référence restent celles des plans cotés. »

## 6. Archivage
Dossier projet / Images IA / 2026-11-26 : plan source rogné, 5 prompts, versions P1-a à P3-b.
