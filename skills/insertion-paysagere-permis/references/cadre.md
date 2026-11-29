# Cadre — insertion paysagère de permis assistée par IA

État au 29/11/2026. Chaque fait est suivi de sa source. Ce qui n'a pas pu être vérifié est marqué « à vérifier ». Ce document n'est pas un avis juridique.

## 1. Ce que demande le texte

| Pièce | Contenu exigé | Source |
|---|---|---|
| PCMI6 / PC6 / DP6 | « un document graphique permettant d'apprécier l'insertion du projet de construction par rapport aux constructions avoisinantes et aux paysages, son impact visuel ainsi que le traitement des accès et du terrain » | Art. R*431-10 c) C. urb., en vigueur depuis le 01/10/2007, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006820087 (consulté le 29/11/2026) |
| PCMI7 / PC7 / DP7 | Photographie situant le terrain dans l'environnement proche | Art. R*431-10 d) |
| PCMI8 / PC8 / DP8 | Photographie situant le terrain dans le paysage lointain (sauf impossibilité justifiée) | Art. R*431-10 d) |
| Points de vue | « Les points et angles des prises de vue sont reportés sur le plan de situation et le plan de masse » | Art. R*431-10 d) |

- La notice du Cerfa 51434 (version #12) cite trois techniques pour PCMI6/DP6 : **photomontage** (assemblage de photographies du site existant et d'une image de synthèse ou d'un croquis du projet), **perspective**, **axonométrie**. Pour PCMI7/PCMI8 et DP7/DP8, elle exige « une photographie et non une photocopie de la photographie originale ».
- DP6 à DP8 sont demandées si le projet crée ou modifie une construction **visible depuis l'espace public**, ou en SPR / abords de monument historique (notice 51434 ; repris dans `declaration-prealable`, `references/structure-dp.md`).
- Une recherche a signalé une modification de R431-10 par un décret d'avril 2026 ; la page Légifrance consultée n'en montre aucune. **À vérifier** sur Légifrance au moment du dépôt.

## 2. Une image IA est-elle admissible ?

- **PC6/DP6** : le code n'impose aucune technique ; rien n'interdit une image assistée par IA. Ce qui compte est sa **fonction** : permettre d'apprécier **fidèlement** l'insertion. Aucune décision de justice propre aux insertions IA n'a été trouvée au 29/11/2026.
- **PC7/PC8** : le texte exige des documents **photographiques**. Une image générée ou « améliorée » (voisins ou pylône retirés, végétation ajoutée) présentée comme photo du site ne répond pas à l'exigence et représente faussement l'existant. Pratique sûre : vraies photos, au plus une correction d'exposition. *(Analyse du texte, sans jurisprudence spécifique.)*

## 3. Risques

| Risque | Règle | Source |
|---|---|---|
| Annulation sur recours d'un tiers | Un dossier incomplet ou inexact n'entraîne l'illégalité que si l'erreur a été « de nature à fausser l'appréciation portée par l'autorité administrative » | CE, 10 oct. 2022, n° 452955, pt 12 |
| Fraude | Une simple imprécision du document d'insertion n'est pas une fraude ; la fraude suppose une manœuvre destinée à tromper ; elle permet le retrait du permis à tout moment | CE, 5 févr. 2018, n° 407149 |
| Disciplinaire | Intégrité et transparence (art. 12), appréciation erronée de ses moyens (art. 35) — Code de déontologie, version consolidée CNOA du 21/07/2026 | architectes.org |
| Pénal | Fausse déclaration pour obtenir une autorisation (C. pén. art. 441-6) | **À vérifier** (non vérifié dans le benchmark) |

Conséquence pratique : une image **délibérément flatteuse** (voisin effacé, hauteur réduite, écran d'arbres inventé) pour contourner une règle du PLU ou un avis ABF glisse de l'imprécision vers la fraude.

Exemples de contentieux cités par des sources secondaires (non relus sur la décision) : TA Orléans, déc. 2025 (absence de document graphique → annulation) ; CAA Douai, 24 oct. 2013, n° 12DA01399 (document montrant une petite partie du projet) ; à l'inverse TA Nantes, juill. 2026, rejet du moyen tiré d'un document « tronqué ».

## 4. Grille d'aiguillage A / B / C

| Classe | Travaux typiques | Rôle de l'IA | Condition |
|---|---|---|---|
| **A — IA admissible** | Couleur d'enduit ou de bardage ; matériau de couverture **sans changement de pente ni de hauteur** ; menuiseries de mêmes dimensions ; volets ; végétation prévue au plan de masse ou à la notice ; suppression d'un élément que le projet **démolit** | Modification localisée + recomposition | Liste de conservation, contrôle de passe, recomposition vérifiée |
| **B — IA pour le fondu seulement** | Petite annexe (abri, carport, pergola) **sans enjeu** de hauteur, d'implantation ni de prospect ; clôture simple | Volume placé à la main d'après les cotes ; IA pour ombres, raccord au sol, matière | Deux repères mesurés ; contrôle de hauteur sur repères |
| **C — Photomontage manuel** | Construction neuve, extension, surélévation, modification de silhouette ou de pente, annexe dont la hauteur ou l'implantation est réglementairement en jeu, projet en secteur protégé où l'ABF juge la volumétrie | Aucune génération du projet ; IA au mieux pour relire les légendes | Maquette 3D ou façades cotées, caméra calée sur les repères |

Règles de décision :
- Doute entre deux classes → choisir la plus prudente.
- Une règle du PLU (hauteur, prospect, aspect) est **le motif probable d'un recours** → classe C pour l'élément concerné.
- « Suppression » ne vise jamais le contexte : un voisin, un poteau, un arbre existant que le projet ne supprime pas restent sur l'image.
- construires.fr (mis à jour le 31/10/2026) juge l'IA utile pour les petites modifications et peu fiable pour les nouveaux volumes ou extensions (proportions, angles de toit, perspective) ; il signale des erreurs de hauteur de 15 à 30 % et indique qu'une erreur d'environ 20 % peut conduire à un refus ou à une demande de pièces (source unique, à prendre comme ordre de grandeur rapporté, pas comme norme).

## 5. Faits outils utiles (benchmark du 29/11/2026)

| Fait | Source |
|---|---|
| ChatGPT Images 2.6 (04/11/2026), disponible sur toutes les formules ; outil **Sélection** dans l'éditeur, dont les zones « ne sont pas toujours précises » et dont l'édition peut déborder | openai.com/index/introducing-images-2-6 ; help.openai.com/en/articles/11084440 |
| ChatGPT : annotations (markup) sur zones avec 2.6, commentaires sur image et Sketch depuis 2.5, images de référence réutilisables | openai.com (2.5 et 2.6) ; testingcatalog.com (05/11/2026) |
| Guide OpenAI : dire ce qui change **et** ce qui reste ; répéter les invariants à chaque tour ; pour des pixels identiques, **recomposer** l'édition validée sur l'original | developers.openai.com, guide image-prompting (consulté le 29/11/2026) |
| Nano Banana 2.1 (06/10/2026) : édition plus proche de l'original, édition par masque améliorée, jusqu'à 14 images d'entrée ; la sortie garde par défaut la taille et le ratio de l'entrée | aistudio.google.com (docs, oct. 2026) ; workspaceupdates.googleblog.com (nov. 2026) |
| NB 2.1 : cohérence entrée/sortie « pas toujours parfaite », confusion gauche/droite possible, suivi partiel des masques | archivinci.com, citant la fiche modèle Google (30/10/2026) |
| Les deux modèles comptent mal les éléments répétés (proxy du nombre de baies) | fal.ai (06/05/2026) |
| ChatGPT a mieux traité les éditions en perspective (raccourcis) dans un test ; NB Pro a déformé une base à conserver | desktoparchitect.com (13/06/2026) |
| Images OpenAI : C2PA + SynthID, pas de filigrane visible ; Google : SynthID + C2PA, filigrane visible désactivable depuis août 2026 sauf obligation légale | help.openai.com/en/articles/8912793 ; techrepublic.com (août 2026) |

Aucun test indépendant d'insertion de permis avec NB 2.1 ou GPT-Image-2.6 n'existe au 29/11/2026 : les recommandations ci-dessous restent prudentes.

## 6. Choix de l'outil pour une insertion de classe A

| Situation | Outil conseillé | Pourquoi |
|---|---|---|
| Modification en perspective marquée (façade en biais, toiture vue en raccourci) | ChatGPT Images 2.6, outil Sélection ou annotations | Meilleur sur les raccourcis dans le test cité |
| Photo à garder intacte avec plusieurs références (échantillon d'enduit, tuile) | Nano Banana 2.1 | Références numérotées, ratio conservé |
| Dans tous les cas | Recomposition sur la photo d'origine | Aucun des deux ne garantit des pixels identiques |

## 7. Bonnes pratiques de fond (synthèse bench-3 et construires.fr)

1. Partir des **vraies photos PC7/PC8**, même point de vue, même focale, points reportés sur les plans.
2. Projet **géométriquement fidèle** aux plans PC2 à PC5 et aux matériaux de la notice PC4.
3. L'IA peut traiter l'**ambiance** de la zone modifiée (raccord de lumière, matière), jamais le **contexte existant** ni les **volumes**.
4. Conserver les fichiers de travail (maquette, prompts, versions) pour démontrer la fidélité en cas de litige.
5. Pas de végétation à maturité si la notice ne dit pas quand et à quelle hauteur elle sera plantée.
6. Hauteur vérifiée sur un repère connu **mesuré** (construires.fr cite une porte de 2,00 m comme repère) ; date, adresse, orientation, nom du demandeur et impression A4 lisible sont des pratiques recommandées par la même source.
7. Pas d'image Street View (conditions d'utilisation, selon construires.fr — à vérifier sur les conditions de Google au moment de l'usage).
8. Un plan de masse généré par IA n'est pas valable (construires.fr, plan-masse-permis-construire-ia).
