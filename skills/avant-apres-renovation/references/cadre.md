# Cadre — avant/après de rénovation par IA

État des sources au 29/11/2026. Relever le nom du modèle tel que l'outil l'affiche.

## 1. Principe d'équité de l'avant/après

Un avant/après compare deux états **du même bâtiment, vu de la même façon**. Il est honnête si et seulement si :
1. l'« avant » est la photo réelle, non retouchée (sauf recadrage ou exposition appliqués à l'identique aux deux images) ;
2. l'« après » ne diffère de l'« avant » que par les travaux listés ;
3. le contexte (voisins, rue, végétation, réseaux), le ciel, la lumière et la saison sont identiques ;
4. les éléments disgracieux hors travaux restent visibles.

Pourquoi : face à un particulier, une présentation de nature à induire en erreur sur les caractéristiques essentielles du bien est une pratique commerciale trompeuse (C. consom. art. L121-1 et L121-2, Légifrance, consulté le 29/11/2026) ; la mention « non contractuelle » n'efface pas l'impression d'ensemble (analyse répandue, *non vérifiée sur une décision*). Les lignes directrices de la Commission sur l'AI Act citent comme hypertrucage l'image d'un produit rendue « plus attrayante… que dans la réalité » (C(2026) 5054, 20/07/2026, §116).

## 2. Ce que font les outils pour ce cas (faits sourcés)

| Point | ChatGPT Images 2.5/2.6 | Nano Banana 2.1 (Gemini) | Source |
|---|---|---|---|
| Édition limitée à l'élément demandé | « Precision editing » annoncé en 2.5 ; cohérence d'édition renforcée avec 2.6 Sunburst | Éditions « plus proches de l'image d'origine » annoncées en 2.1 | openai.com, 08/09/2026 et 04/11/2026 ; workspaceupdates.googleblog.com, 11/2026 |
| Désigner la zone | Outil de sélection de l'éditeur (« pas toujours précis », peut déborder) ; commentaires sur l'image ; markup annoncé avec 2.6 (API ; interface *à vérifier*) | Zone décrite en texte ; édition par masque améliorée en 2.1 selon Google ; masque et dessin suivis seulement en partie selon la fiche modèle citée | help.openai.com/en/articles/11084440 ; techrepublic.com (10/2026) ; archivinci.com (30/10/2026) |
| Taille et ratio | Un test a vu un format large comprimé vers le carré ; dans l'API, tailles en multiples de 16, ratios 1:3 à 3:1 | Taille et ratio de l'image d'entrée conservés par défaut | archigenai.com (06/05/2026) ; developers.openai.com ; aistudio docs |
| Références jointes (échantillon de matériau, nuancier) | Plusieurs ; maximum non publié (*à vérifier*) | Jusqu'à 14 | developers.openai.com ; aistudio docs |
| Recommandation du bench pour la rénovation | Viable (« change only X », sélection) | Viable (masque, références, identité du bâtiment conservée) | bench 2, cas n° 2 |
| Risques typiques | Proportions ou ouvertures modifiées ; surfaces non concernées repeintes ; client induit en erreur sur le résultat | Idem | bench 2, cas n° 2 ; meltflexai.com (21/10/2026) |

Aucun test indépendant ne compare GPT-Image-2.6 et Nano Banana 2.1 sur des façades (bench du 29/11/2026).

## 3. Prendre la photo de base

- De jour, ciel couvert ou soleil doux, sans ombre portée forte sur la façade.
- Façade entière dans le cadre, avec une marge de contexte ; vue frontale ou de trois quarts, appareil à hauteur d'œil, verticales le plus droites possible.
- Pas de personne identifiable, plaque d'immatriculation ou numéro de rue lisible ; sinon flouter avant envoi (CNIL, Q/R IA générative, 18/07/2024).
- Pour une DP : prendre la photo depuis un point accessible au public, noter le point et l'angle pour les reporter sur les plans (R*431-10 d) C. urb. pour le principe des prises de vue reportées) ; ne pas utiliser Google Street View (construires.fr, 31/10/2026).
- Garder le fichier d'origine intact, sous un nom distinct (`…-avant-original.jpg`).

## 4. Droits et accords

- Photo prise par l'agence ou par le client avec son accord : utilisable. Photo d'un photographe, d'une annonce ou d'un site : autorisation nécessaire (reproduction et adaptation, CPI L122-4, *règle générale non vérifiée dans le bench*). L'exception de panorama ne couvre pas un usage commercial (CPI L122-5 11°).
- Image des biens : le propriétaire n'a pas de droit exclusif sur l'image de son bien mais peut s'opposer en cas de « trouble anormal » (Cass. ass. plén., 07/05/2004, n° 02-10.450, via source secondaire). Éviter de montrer une maison voisine altérée ou dégradée.
- Maison d'un client publiée : accord écrit du client ; ne pas rendre l'adresse identifiable.

## 5. Traduire les travaux en consignes visuelles

| Travaux | Ce qui change à l'image | Ce qui ne change pas | Ce qui reste « à relever » |
|---|---|---|---|
| ITE + enduit | Surface et teinte de façade ; tableaux de baies plus profonds si l'épaisseur est connue ; appuis et rives éventuellement reprises | Nombre, position et taille des baies ; toiture ; soubassement si hors lot | Épaisseur, traitement des rives, appuis |
| Ravalement / changement de teinte | Teinte et texture de l'enduit ou de la peinture | Modénatures (bandeaux, encadrements) sauf si traitées | Référence de teinte |
| Bardage | Matériau, sens de pose, teinte | Baies, toiture | Essence, largeur de lame |
| Menuiseries | Matériau, teinte, partition des vitrages, épaisseur des profils | Nombre, position et dimensions des baies | Partition exacte, type d'ouvrant |
| Volets, garde-corps | Type et teinte | Baies | Modèle |
| Toiture | Matériau de couverture, teinte | Pente, faîtage, débords, cheminées, fenêtres de toit (sauf travaux) | Référence du matériau |

Teintes : décrire en mots (« blanc cassé légèrement chaud », « gris pierre moyen ») et donner la référence de nuancier en plus ; la teinte rendue n'est pas garantie et n'est pas un échantillon : valider sur matériau réel.

## 6. Réintégration dans la photo d'origine (« composite »)

Recommandation OpenAI : quand des pixels doivent rester identiques, réintégrer la modification validée dans l'original plutôt que de se fier au prompt (guide image-prompting, consulté le 29/11/2026). Procédure, dans tout éditeur d'images à calques et masques :
1. Ouvrir la photo d'origine (calque du bas) et l'image « après » validée (calque du haut).
2. Mettre l'« après » à la taille de l'original. Si les ratios diffèrent, aligner sur des repères fixes (angles de la façade, faîtage, baies) ; si l'alignement laisse des décalages, regénérer plutôt que déformer.
3. Ajouter au calque du haut un masque noir, puis révéler au pinceau ou par sélection **seulement** la zone des travaux (façade traitée, menuiseries, toiture selon le cas).
4. Adoucir légèrement le bord du masque pour éviter un liseré.
5. Contrôler par bascule calque visible / masqué, puis à 50 % d'opacité : hors zone des travaux, rien ne doit bouger.
6. Exporter l'« après » réintégré à la même taille que l'« avant ».

Limite : une ombre ou un reflet modifié par les travaux (débord de toit, menuiseries plus épaisses) peut nécessiter une retouche manuelle ; ne pas compléter le ciel ou le contexte.

## 7. Usages et régimes

| Finalité | Régime |
|---|---|
| Client | Réintégration recommandée ; mention « Image d'intention, non contractuelle » ; information sur l'usage de l'IA (rapport CNOA mai 2026 ; Code de déontologie art. 36) |
| DP6 / PC6 (modification d'aspect) | Réintégration obligatoire ; travaux et teintes conformes à la notice ; mention de méthode recommandée ; pas de contexte modifié (CE 10/10/2022 n° 452955 ; CE 05/02/2018 n° 407149) |
| DP7/DP8 ou PC7/PC8 | Photo d'origine non retouchée uniquement ; jamais l'« après » |
| Réseaux, site, plaquette | « Photo retouchée par IA — projet de rénovation, non réalisé » ; une photo d'un lieu réel modifiée de façon réaliste relève vraisemblablement de l'AI Act art. 50(4) (bâtiments = « objets », lignes directrices §113 ; *lecture à confirmer*) ; jamais « réalisation » (Code de déontologie art. 35) |
| Interne | Archive seulement |
