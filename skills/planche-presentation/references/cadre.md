# Cadre — planche de présentation

État au 29/11/2026. Faits sourcés et datés ; le reste est « à vérifier ».

## 1. Hiérarchie de lecture

Principes de composition éprouvés (pas un barème chiffré) :
1. **Une image dominante** qui porte l'idée du projet.
2. **Un titre** et un sous-titre qui disent le parti en une phrase.
3. **Trois idées clés** au plus, chacune liée à une pièce visible (schéma, vue, détail).
4. **Pièces graphiques exactes** (plan masse, plans, coupe) : issues du dessin, à une échelle indiquée.
5. **Légendes courtes** sous chaque image ; même typographie, mêmes marges partout.
6. **Série cohérente** : même lumière, même saison, même traitement d'image sur toutes les vues.

## 2. Ce que l'IA fait bien, ce qu'elle fait mal

| Tâche | Fiabilité | Source |
|---|---|---|
| Image principale d'ambiance | Bonne, à contrôler (géométrie) | Benchmark marché, cas 8 (29/11/2026) |
| Maquette de planche avec texte | ChatGPT jugé meilleur sur les planches | desktoparchitect.com (13/06/2026) |
| Mise en page, logique, suivi d'instructions | GPT gagnant dans un comparatif Images 2.5 vs Nano Banana 2 ; NB2 gagnant en réalisme et lettrage dense | decrypt.co (12/09/2026) |
| Texte exact | « Peut rester imprécis » ; vérifier chaque libellé et chiffre | developers.openai.com, guide images (consulté le 29/11/2026) |
| Texte dense | Nano Banana Pro recommandé par Google ; générer le texte d'abord, puis l'image qui le contient | aistudio.google.com/docs/image-generation (consulté le 29/11/2026) |
| Série cohérente | NB 2.1 : jusqu'à 14 références (10 objets, 4 personnages), formats 16:9 et 21:9 jusqu'à 4K ; ChatGPT 2.6 : images de référence réutilisables, cohérence « variable » | aistudio docs (oct. 2026) ; openai.com Images 2.6 (04/11/2026) |
| Pièces techniques | Plausibles mais pas à l'échelle | MeltFlex (21/10/2026) |
| Effets parasites | Légendes non demandées ; logos repris des références | MeltFlex (21/10/2026) |

## 3. Règles d'écriture du texte dans un prompt (guide OpenAI, résumé)

- Texte entre guillemets, nombre d'occurrences (« exactement une fois »), position, typographie.
- « Aucun autre texte, aucun filigrane. »
- Épeler les mots rares lettre par lettre ; qualité moyenne ou haute pour les petits textes.
- Vérifier chaque libellé et chaque chiffre.

Google : générer d'abord le texte, puis demander l'image qui le contient ; Nano Banana Pro pour un texte détaillé.

## 4. Résolution nécessaire

Pixels nécessaires = dimension en mm ÷ 25,4 × résolution d'impression (ppp). Exemple : zone hero de 500 mm de large imprimée à 150 ppp → 500 ÷ 25,4 × 150 ≈ 2 953 px.

Limites des outils (benchmark modèles, 29/11/2026) :
- **ChatGPT / GPT-Image-2.6** (API) : côté le plus long ≤ 3 840 px, ratios de 1:3 à 3:1 ; au-delà d'environ 2 560 × 1 440 px, la sortie est dite « expérimentale ». Dans l'application ChatGPT, la résolution obtenue est **à vérifier** sur le fichier téléchargé.
- **Nano Banana 2.1** : sorties 1K, 2K ou 4K ; plus grand format 4K en 16:9 = 5 504 × 3 072 px ; ratios dont 2:3, 3:4, 4:5, 16:9, 21:9.
- Le règlement fixe le format et parfois la résolution des fichiers : il prime. Si la sortie est insuffisante, réduire la zone ou utiliser un agrandissement, puis recontrôler les détails (baies, garde-corps) qui peuvent être réinventés.

## 5. Concours : règlement, anonymat, IA

- **Anonymat** : en concours de maîtrise d'œuvre public, « le jury examine les plans et projets présentés de manière anonyme » ; l'anonymat peut être levé après le procès-verbal du jury (Code de la commande publique, art. R2162-18 ; texte lu sur code-commande-publique.com le 29/11/2026, **à confirmer sur Légifrance**). Concours privés : le règlement fixe les règles.
- **Ce qui rompt l'anonymat** (règle pratique) : nom, logo, signature graphique, cartouche, adresse, image déjà publiée sous le nom de l'agence, métadonnées d'auteur du fichier.
- **IA** : aucun règlement français qui interdit ou autorise explicitement l'IA n'a été trouvé (benchmark marché, 29/11/2026) ; un concours canadien (CAPA, 10/12/2025) exclut les images retouchées par IA générative. Lire chaque règlement ; poser la question pendant la période de questions s'il est muet.
- Les fichiers générés portent des marques de provenance : C2PA + SynthID (OpenAI) ; SynthID + C2PA (Google) (benchmark modèles). Un jury ou un organisateur peut donc détecter l'origine IA.

## 6. Pastiche et droit d'auteur

- **Code de déontologie** (consolidé CNOA 21/07/2026), art. 24 : contrefaçon d'une œuvre architecturale interdite.
- **Rapport CSPLA** (09/07/2026) : un « style-empreinte » d'auteur peut être protégé, un style de tendance reste libre ; les prompts « à la manière de [architecte célèbre] » sont risqués quand ils reprennent des éléments expressifs identifiables ; le parasitisme reste possible.
- **Rapport CNOA IA** (mai 2026, via presse) : une image générée peut reproduire des traits d'œuvres existantes ; archiver les prompts protège en cas d'accusation de plagiat.
- Règle du skill : décrire des qualités (« façade en briques claires à joints minces, socle en retrait, lumière rasante »), jamais un nom d'architecte vivant ou un bâtiment identifiable.

## 7. Transparence et client

- Rapport CNOA (mai 2026) : informer le client quand l'outil intervient, garder le contrôle effectif, pouvoir expliquer ce qui a été demandé, gardé, rejeté.
- AI Act art. 50(4) (applicable depuis le 02/08/2026) : mention pour une image réaliste susceptible de passer pour authentique ; les lignes directrices (§122) excluent du régime allégé « artistique » les contenus purement informatifs ou commerciaux. Interprétation à confirmer.
- Code de déontologie art. 36 : donner au client les explications nécessaires à la compréhension des prestations.
