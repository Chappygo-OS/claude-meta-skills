# Cadre — variantes de matériaux et de lumière

État au 29/11/2026. Sources indiquées pour chaque fait ; « à vérifier » quand le benchmark ne l'a pas confirmé.

## 1. Principe de l'image mère

```
            ┌── V01 (changement 1) ── contrôle ── validée / recomposée / retirée
V00 mère ───┼── V02 (changement 2) ── contrôle ── …
(validée)   ├── V03 …
            └── V0n …
```

- Chaque variante part de **V00**. Enchaîner les variantes (V01 → V02 → V03) cumule les dérives : OpenAI indique que des éditions répétées modifient des détails qu'on voulait garder (guide image-prompting, consulté le 29/11/2026).
- **Une variable par grille** : matériaux **ou** conditions. Une combinaison (« bardage zinc de nuit ») est une variante à part entière, générée depuis V00, dans une grille dédiée.
- **Même formulation** d'un prompt à l'autre : seul le bloc « changement » varie. Cela rend la comparaison honnête et le registre lisible.

## 2. Dérives connues et parades

| Dérive | Source | Parade |
|---|---|---|
| Un changement de saison repeint la façade (beige → vert sauge) | meltflexai.com, 40 prompts Nano Banana 2.1 (21/10/2026) | Nommer la couleur de chaque façade à conserver dans le prompt |
| Matériaux sombres lus comme brûlés ou dégradés | meltflexai.com (21/10/2026) | Ajouter « intact et neuf » |
| Recoloration de façade et reflets de vitrages modifiés dans les séries de conditions | Bench marché, cas d'usage 7 | Décrire les reflets attendus (ciel, pas d'objet inventé) ; recomposer les vitrages si nécessaire |
| Changements collatéraux de couleur et de lumière dans les variantes de matériaux ; matériaux d'apparence plausible mais non constructibles | Bench marché, cas d'usage 6 | Liste de conservation complète ; vocabulaire précis ; signaler les matériaux douteux |
| Légendes non demandées, logos repris des références | meltflexai.com | « Aucun texte, aucun logo » ; légendes en mise en page ; références recadrées |
| Erreurs de comptage d'éléments répétés (baies, lames, montants) | fal.ai (06/05/2026) | Compter les baies dans chaque case |
| Changement de ratio : GPT Image 2 a comprimé un format large vers le carré ; Nano Banana garde par défaut le ratio de l'entrée | archigenai.com (06/05/2026) ; docs AI Studio | Vérifier taille et ratio de chaque variante ; imposer le format dans le prompt ChatGPT |
| Sélection ChatGPT imprécise, édition qui déborde | help.openai.com/en/articles/11084440 | Contrôle des zones voisines ; recomposition |
| Masques et griffonnages suivis partiellement par NB 2.1 ; confusion gauche/droite | archivinci.com, citant la fiche modèle Google (30/10/2026) | Désigner les zones par repère visible |

Un essai de « un bâtiment en six conditions » a bien tenu avec Nano Banana 2.1 selon l'éditeur qui l'a publié (meltflexai.com, 38 prompts sur 40 réussis du premier coup selon son propre décompte) : source intéressée, à considérer comme indicative.

## 3. Choix de l'outil

| Situation | Outil conseillé | Confiance | Source |
|---|---|---|---|
| Variante de matériau sur une façade entière | Égalité ; Nano Banana 2.1 pour le volume | Moyenne | desktoparchitect.com (13/06/2026) ; bench modèles |
| Variante de matériau sur une zone précise (menuiseries, soubassement) | ChatGPT Images 2.6 (Sélection, annotations) | Moyenne | Bench modèles |
| Saison, heure, météo, nuit | Nano Banana 2.1 | Moyenne-faible (pas de test direct) | Bench modèles ; la mise en relation avec la recherche Google (météo, lieux réels) est documentée pour l'API |
| Grille longue en API | Nano Banana 2.1 : environ 0,034 / 0,050 / 0,113 $ par image 1K / 2K / 4K, lot à −50 %, sans niveau gratuit (oct. 2026) | — | aistudio.google.com ; techrepublic.com (oct. 2026). Prix à revérifier avant devis |

Les quotas des formules gratuites de ChatGPT et de Gemini ne sont pas publiés (**à vérifier** au moment de l'usage).

## 4. Vocabulaire — matériaux (nommer précisément)

| Famille | À préciser dans le prompt | Exemple de formulation |
|---|---|---|
| Bardage bois | Essence, finition (naturel, prégrisé, saturé), pose (verticale, horizontale, claire-voie), largeur de lame | « bardage mélèze prégrisé, lames verticales de 12 cm, pose jointive » |
| Bardage autre | Matériau, teinte, format, joints | « panneaux fibres-ciment anthracite, format 1,20 × 2,50 m, joints creux alignés sur les baies » |
| Brique | Teinte, format, appareil, joint (teinte, profil) | « brique rouge flammée, appareil en panneresse, joint gris clair affleurant » |
| Enduit | Liant, finition, teinte | « enduit à la chaux, finition talochée, teinte sable clair » |
| Menuiseries | Matériau, teinte, profil, partition **inchangée** | « menuiseries aluminium gris anthracite, mêmes partitions » |
| Couverture | Matériau, teinte, format, **même pente** | « zinc quartz à joints debout, même pente et mêmes rives » |
| Métal | Teinte, aspect | « acier thermolaqué vert bronze mat » |

Ce vocabulaire décrit l'aspect ; il ne vaut ni prescription technique ni référence commerciale.

## 5. Vocabulaire — conditions

| Condition | À décrire | Pièges |
|---|---|---|
| Heure | Hauteur et direction du soleil compatibles avec l'orientation déclarée ; longueur des ombres | Soleil venant du nord dans l'hémisphère Nord ; ombres incohérentes entre bâtiment et arbres |
| Saison | État de la végétation (essences caduques nues en hiver), couleur de l'herbe, couleurs de façade **inchangées** | Façade recolorée ; arbres persistants rendus nus |
| Météo | Ciel, sol mouillé, reflets, brume, neige (épaisseur modérée, toits et sols) | Neige improbable pour le lieu → le signaler ; matériaux sombres « vieillis » |
| Crépuscule / nuit | Ciel bleu profond, éclairage intérieur chaud dans les pièces choisies, éclairage extérieur réaliste | Pièces éclairées différentes d'une variante à l'autre ; vitrages qui reflètent des objets inventés |

## 6. Conformité

| Finalité | Mention en pied de grille | Points d'attention |
|---|---|---|
| Client | « Variantes générées par IA à partir d'une même image, non contractuelles : couleurs et textures à valider sur échantillons. » | Informer de l'usage de l'IA (rapport CNOA mai 2026, relayé le 23/07/2026) ; expliquer ce que la grille montre (Code de déontologie, art. 36) |
| Réseaux, site, plaquette | « Images générées par IA — projet non réalisé » | Ne pas présenter un projet non réalisé comme réalisé (CNOA) ; images photoréalistes diffusées : AI Act art. 50(4) probablement applicable (lignes directrices C(2026) 5054, §113–116), interprétation à confirmer |
| Concours | Selon le règlement | Vérifier le règlement (aucune règle française type trouvée ; un concours canadien exclut les images retouchées par IA générative, CAPA, 10/12/2025) ; anonymat : aucun texte ni logo |
| Vente (promoteur, VEFA) | « Images générées par IA, non contractuelles » | Une image qui embellit les caractéristiques essentielles peut être trompeuse (C. conso L121-2) ; la mention ne corrige pas une impression d'ensemble trompeuse ; documents contradictoires = information non valable (Cass. 3e civ., 9 avr. 2026, n° 24-17.073, lu via commentaire) |
| Permis | Hors périmètre | `insertion-paysagere-permis` |

Points communs : mention de l'usage de l'IA ; archivage des prompts et versions (recommandé par le CNOA, protège en cas de contestation de paternité) ; pas de pastiche d'un architecte vivant nommé (rapport CSPLA du 9 juillet 2026 ; Code de déontologie art. 24) ; droits sur les échantillons et références utilisés (photos propres de préférence).
