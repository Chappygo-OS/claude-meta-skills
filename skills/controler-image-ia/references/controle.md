# Grille de contrôle commune — images architecturales générées ou retouchées par IA

Référence partagée par toute la série (rendu-esquisse, avant-apres-renovation, insertion-paysagere-permis, interieur-ambiance, variantes-materiaux-lumiere, plan-vers-vue-3d, habiller-image, planche-presentation, images-reseaux-sociaux). Les autres skills y renvoient par le chemin `../controler-image-ia/references/controle.md`. Elle se lit en quatre blocs : **A. préparation**, **B. fidélité**, **C. conformité selon la finalité**, **D. décision**. Chaque point porte un identifiant stable (F1, C-PC6-2…) à reprendre dans le rapport de contrôle.

Pourquoi un contrôle systématique : aucun des deux moteurs ne garantit la géométrie. OpenAI écrit que le placement précis dans les compositions sensibles à la mise en page « peut être difficile » et que la cohérence « peut varier » ; la fiche modèle de Nano Banana 2.1, citée par ArchiVinci, mentionne une cohérence entrée/sortie « pas toujours parfaite », des confusions gauche/droite et un raisonnement 3D limité (sources : developers.openai.com, guide image-generation, consulté le 29/11/2026 ; archivinci.com, mis à jour le 30/10/2026). Les deux modèles se trompent aussi en comptant des éléments répétés (fal.ai, 06/05/2026) : c'est exactement le cas des fenêtres et des travées.

---

## A. Préparation du contrôle

| ID | Point | Comment |
|---|---|---|
| A1 | Référence de comparaison | La base fournie (esquisse, capture de maquette, photo, élévation, plan) est la seule référence de géométrie. Une image de style ou de matière ne compte jamais comme référence de géométrie. |
| A2 | Liste de conservation | Reprendre la liste « à conserver strictement » écrite avant génération. Sans liste, la reconstituer depuis la base et la faire valider avant de conclure. |
| A3 | Finalité | Client / PC6-DP6 / PC7-PC8 / concours / réseaux et site / interne. Elle fixe le bloc C applicable et la sévérité. |
| A4 | Mode de contrôle | **Visuel** (l'image est jointe) ou **déclaratif** (seulement une description). En mode déclaratif, chaque point de comptage est « non vérifiable sur description » et l'utilisateur doit compter lui-même. |
| A5 | Mise côte à côte | Afficher la base et l'image au même cadrage. Pour une retouche de photo : superposer les deux à 50 % d'opacité ou basculer de l'une à l'autre dans un éditeur d'images ; ce qui « bouge » hors de la zone demandée est un écart. |

## B. Fidélité géométrique et visuelle

Sévérité : **B** = bloquant (un écart empêche le verdict « utilisable »), **M** = mineur (noté en réserve, correction facultative selon la finalité). Pour PC6/DP6, tout point M touchant la géométrie ou le contexte devient B.

| ID | Point | Méthode de vérification | Sév. |
|---|---|---|---|
| F1 | **Nombre de niveaux** (RDC, étages, combles aménagés, attique, sous-sol visible) | Compter niveau par niveau sur chaque façade visible, en nommant chaque niveau (RDC, R+1…). Comparer à la base. Tolérance : zéro. | B |
| F2 | **Nombre de baies par façade et par niveau** | Lister les baies une par une, de gauche à droite, niveau par niveau (« R+1 : baie 1, baie 2, baie 3 »). Ne jamais estimer globalement. Tolérance : zéro. | B |
| F3 | **Rythme et alignement des baies** (travées, superposition entre niveaux, entraxes relatifs) | Tracer mentalement ou sur l'image les axes verticaux des travées ; vérifier que les baies superposées sur la base le restent. | B |
| F4 | **Type et proportion des baies** (fenêtre, porte-fenêtre, porte, vitrage fixe ; rapport hauteur/largeur) | Comparer baie par baie : une fenêtre devenue porte-fenêtre ou une baie élargie est un écart. | B |
| F5 | **Toiture** (type : deux pans, croupe, monopente, terrasse ; sens du faîtage ; pente apparente ; débords ; lucarnes, cheminées, acrotères) | Comparer la silhouette de toiture et les éléments en toiture un par un. | B |
| F6 | **Volumes et emprise** (proportions générales, retraits, saillies, balcons, auvents, terrasses) | Vérifier qu'aucun volume, balcon, terrasse ou vitrage n'a été ajouté, supprimé ou déplacé. | B |
| F7 | **Échelle** | Rapporter la hauteur du bâtiment à un repère connu présent sur la base (porte, garde-corps, voiture, personnage). Une source spécialisée suggère de vérifier la hauteur avec une porte d'environ 2,00 m (construires.fr, mis à jour le 31/10/2026). Personnages et arbres : taille plausible par rapport aux portes. | B |
| F8 | **Cadrage et caméra** (point de vue, hauteur d'horizon, focale apparente, ratio de l'image) | Comparer côte à côte. Un ratio modifié (image recadrée ou comprimée) est un écart : un test a vu un modèle comprimer un plan large vers le carré (archigenai.com, 06/05/2026). | B |
| F9 | **Zones qui ne devaient pas changer** (contexte, voisins, végétation existante, sol, ciel s'il était figé, façades non concernées, couleurs d'origine) | Superposition ou bascule (A5). Exemple documenté : un changement de saison a repeint une façade beige en vert sauge (meltflexai.com, testé le 21/10/2026). | B |
| F10 | **Gauche / droite et orientation** | Vérifier que l'image n'est pas inversée en miroir et que les éléments asymétriques (entrée, cheminée, garage) sont du bon côté. | B |
| F11 | **Texte, logo, filigrane, signalétique parasites** | Chercher tout texte non demandé, logo repris d'une référence, enseigne, plaque, filigrane. Sur une planche, relire chaque étiquette lettre par lettre. | B |
| F12 | **Matériaux et teintes** | Conformes à la demande (et à la notice PC4/DP pour un permis) ; matériau constructible ; pas d'aspect dégradé non voulu (un matériau sombre peut se lire comme brûlé : préciser « intact, neuf », meltflexai.com, 21/10/2026). | M (B pour permis) |
| F13 | **Végétation et personnages** | Essences plausibles pour le climat local (un test signale des essences inadaptées : desktoparchitect.com, 13/06/2026) ; pas de végétation à maturité présentée comme immédiate dans un permis ; pas de personne identifiable réelle. | M (B pour permis) |
| F14 | **Artefacts** (menuiseries tordues, garde-corps flottants, ombres incohérentes, mobilier qui flotte) | Inspection à 100 % des zones de détail. | M |
| F15 | **Cohérence de série** (si plusieurs vues) | Les mêmes éléments (nombre de baies, matériaux, toiture) sont identiques d'une vue à l'autre. Des éléments qui se déplacent entre les angles sont documentés par les praticiens (architizer.com, ~12/2025). | B pour une série |

Règle de comptage : pour F1 et F2, si Claude compte sur l'image et que le résultat diffère de la base, demander à l'utilisateur de confirmer le compte avant de conclure. Les comptages de Claude sur des éléments répétés ne sont pas infaillibles non plus.

## C. Conformité selon la finalité

Les points marqués *[à vérifier]* reposent sur une lecture prudente, pas sur une règle confirmée. Ce bloc n'est pas un avis juridique.

### C-CLI — Présentation au client (privée)
- C-CLI-1 Mention visible : « Image d'intention, non contractuelle ». Elle ne rend pas licite une image trompeuse : l'impression d'ensemble compte (art. L121-1 et L121-2 C. consom., Légifrance, consulté le 29/11/2026), notamment sur les « caractéristiques essentielles du bien ».
- C-CLI-2 Le client est informé que l'image a été produite ou modifiée avec un outil d'IA (rapport CNOA « L'intelligence artificielle et les architectes », mai 2026, publié le 22/07/2026 ; Code de déontologie art. 36 : donner au client les explications nécessaires).
- C-CLI-3 L'image ne montre pas un résultat meilleur que ce que le projet permet (vue dégagée, voisin effacé, végétation luxuriante, matériaux plus nobles que prévus).

### C-PC6 — Insertion PC6 / PCMI6 / DP6
- C-PC6-1 La géométrie du projet est fidèle aux plans du dossier (PC2 à PC5) : hauteurs, retraits, matériaux et teintes de la notice. Base légale de la pièce : art. R*431-10 c) C. urb. (Légifrance, consulté le 29/11/2026).
- C-PC6-2 L'insertion part des vraies photos PC7/PC8, même point de vue et même focale. L'IA ne sert qu'à l'ambiance (ciel, lumière, texture), jamais à modifier le contexte existant (voisins, réseaux, arbres) ni les volumes du projet.
- C-PC6-3 Pas de végétation à maturité, sauf si la notice indique quand elle sera plantée et à quelle taille.
- C-PC6-4 Aucun filigrane ni logo d'outil ; tirage A4 lisible ; point de vue accessible au public ; pas d'image Google Street View (construires.fr, 31/10/2026).
- C-PC6-5 Mention de méthode recommandée (prudence, pas une obligation écrite) : « Insertion réalisée par photomontage assisté par IA à partir des photos PC7/PC8 ».
- C-PC6-6 Fichiers de travail conservés (maquette, prompts, versions) pour démontrer la fidélité en cas de recours.
- Risque : un dossier inexact rend le permis illégal s'il a pu « fausser l'appréciation » de l'administration (CE, 10/10/2022, n° 452955) ; une image délibérément flatteuse pour contourner une règle peut glisser vers la fraude, qui permet le retrait à tout moment (CE, 05/02/2018, n° 407149).

### C-PC7 — Photographies PC7 / PC8 / DP7 / DP8
- C-PC7-1 Ce sont de **vraies photographies**, dont les points et angles de prise de vue sont reportés sur le plan de situation et le plan de masse (R*431-10 d). Une image générée ou « améliorée » par IA (voisin effacé, pylône retiré, arbres ajoutés) ne remplit pas cette exigence. Correction d'exposition seulement.
- Toute image IA destinée à servir de PC7/PC8 → verdict **abandonner l'IA pour ce besoin**.

### C-CON — Concours
- C-CON-1 Le règlement du concours a été lu sur ce point ; aucune règle française générale autorisant ou interdisant l'IA n'a été trouvée (bench du 29/11/2026). Un concours canadien (CAPA, 10/12/2025) exclut les images retouchées par IA générative : la vérification est indispensable.
- C-CON-2 Anonymat : aucun texte, logo, cartouche ou signature dans l'image.
- C-CON-3 Pas de pastiche reconnaissable d'un architecte nommé (contrefaçon interdite, Code de déontologie art. 24 ; « style-empreinte » protégeable selon le rapport CSPLA présenté le 09/07/2026).

### C-RES — Réseaux sociaux, site, plaquette, presse
- C-RES-1 Image photoréaliste d'un projet ou d'un lieu existant modifié, montrée au public : ajouter une mention visible « Image générée par IA » ou « Image retouchée par IA », au plus tard à la première exposition. Base : AI Act art. 50(4) et 50(5), applicable depuis le 02/08/2026 ; les lignes directrices de la Commission (C(2026) 5054, 20/07/2026, §113) rangent les bâtiments parmi les « objets » et visent ce qui existe « ou peut plausiblement exister ». *[Application à un projet non construit : lecture prudente, à vérifier.]* Une image clairement stylisée (aquarelle, collage) ou une retouche mineure (couleur, ciel, passants) relève probablement d'un régime plus léger ou d'aucune obligation (§116, §122).
- C-RES-2 Jamais présenter un projet non réalisé comme réalisé (rapport CNOA mai 2026 ; Code de déontologie art. 35). Formuler « projet », « étude », « image d'intention ».
- C-RES-3 Les métadonnées C2PA/SynthID ajoutées par les outils se perdent souvent à la capture d'écran ou à la conversion, et l'étiquette d'une plateforme ne remplace pas la mention de l'agence (bench juridique, §3).
- C-RES-4 Public de consommateurs (particuliers, acquéreurs) : mêmes exigences que C-CLI-3 ; sanctions des pratiques trompeuses à l'art. L132-2 C. consom.

### C-INT — Usage interne
- C-INT-1 Pas de mention exigée ; l'archivage (bloc D) reste dû. Si l'image sort de l'agence, reprendre le contrôle avec la nouvelle finalité.

### C-TRANS — Points transversaux (toutes finalités)
- C-TR-1 Données : pas de données personnelles, de plans confidentiels ni de photos du domicile d'un client dans un outil grand public sans en avoir vérifié les conditions ; compte professionnel, réutilisation pour l'entraînement désactivée si possible ; visages et plaques floutés (CNIL, Q/R sur l'IA générative, 18/07/2024 ; secret professionnel, Code de déontologie art. 14).
- C-TR-2 Droits sur les images d'entrée : photo prise par l'agence ou cédée ; la photo d'un photographe ou d'un bâtiment protégé transformée sans autorisation expose à la contrefaçon ; l'exception de panorama exclut tout usage commercial (art. L122-5 11° CPI).
- C-TR-3 Pas de demande « à la manière de [architecte vivant nommé] ».
- C-TR-4 Paternité : une image brute « promptée et utilisée telle quelle » est peu ou pas protégée ; conserver la preuve de l'apport humain (versions, retouches, prompts) selon le rapport CSPLA (09/07/2026).

## D. Décision et archivage

### Arbre de décision
1. Un point **rédhibitoire** est présent → **Abandonner l'IA pour ce besoin** :
   - image destinée à servir de photographie PC7/PC8/DP7/DP8 ;
   - PC6/DP6 dont la géométrie n'a pas pu être vérifiée contre les plans, ou contexte existant modifié ;
   - nouveau volume ou extension à représenter pour un permis (une source spécialisée juge l'IA peu fiable pour les nouveaux volumes : construires.fr, 31/10/2026) ;
   - besoin exact au pixel ou à l'échelle (document technique, vue cotée) ;
   - le même point bloquant échoue après **3 passes ciblées**.
   Recommander alors : photomontage manuel (calque, masque), rendu depuis la maquette (moteur de rendu), ou photo réelle.
2. Au moins un point **B** en échec, moins de 3 passes sur ce point → **À corriger avec consigne ciblée** : un seul point par passe, liste de conservation reprise en entier, et, si des pixels ne doivent pas bouger, réintégration de la zone validée dans l'original (recommandation OpenAI : « composite » ; guide image-prompting, consulté le 29/11/2026). Exception : un écart F9 situé **entièrement hors** de la zone modifiée (ciel, voisin, contexte) d'une retouche de photo se lève par réintégration, sans nouvelle passe ; le noter au contrôle.
3. Seulement des points **M** → **Utilisable avec réserves** (réserves listées) si la finalité le tolère ; pour un permis, corriger.
4. Aucun écart et bloc C complet (mentions posées, client informé, archive remplie) → **Utilisable**.

Un verdict « utilisable » n'est jamais donné tant que les mentions du bloc C et l'entrée d'archive ne sont pas prêtes.

### Entrée d'archive (une ligne par image livrée ou abandonnée)
Recommandée par le rapport CNOA de mai 2026 (archiver les prompts) et utile comme preuve de fidélité (CE 452955) et d'apport humain (CSPLA).

| Champ | Contenu |
|---|---|
| ID | Projet-AAAAMMJJ-n° |
| Date | |
| Projet et finalité | |
| Outil et modèle | Tel qu'affiché par l'outil (ex. ChatGPT Images 2.6, Gemini / Nano Banana 2.1) ; « à relever » sinon |
| Compte | Professionnel / personnel ; entraînement désactivé : oui / non / à vérifier |
| Images d'entrée | Fichier, rôle (Image 1 : base…), origine et droits |
| Liste de conservation | Texte exact |
| Prompt | Texte exact, passe n° |
| Fichier produit | Nom du fichier |
| Résultat du contrôle | IDs en échec / OK |
| Décision | Utilisable / À corriger / Abandonner |
| Mentions apposées | |
| Validé par | Architecte responsable |
