# Cadre — plan vers vue 3D

État des connaissances au 29/11/2026. Chaque fait sur un modèle porte sa source et sa date. Ce qui n'est pas sourcé ici est « à vérifier » avant d'être affirmé.

## 1. Ce qu'est (et n'est pas) une vue 3D générée depuis un plan

| C'est | Ce n'est pas |
|---|---|
| Une image d'intention qui aide à se représenter des volumes et des pièces | Un document à l'échelle, une coupe, un plan coté |
| Une interprétation contrôlée d'un dessin validé | Une vérification de surfaces, de hauteurs ou de faisabilité |
| Un support d'échange (client, équipe, note de concours) | Une pièce de permis ou un document contractuel |

Les générateurs ne simulent ni géométrie ni échelle : les termes de caméra et d'objectif servent d'« indices d'apparence », pas de simulation physique (guide de prompt OpenAI, developers.openai.com/api/docs/guides/image-prompting, consulté le 29/11/2026). Les plans et coupes produits « paraissent plausibles mais ne sont pas à l'échelle » (MeltFlex, 40 prompts Nano Banana 2.1, 21/10/2026).

## 2. Modèles concernés

| Modèle | Point utile ici | Source |
|---|---|---|
| Nano Banana 2.1 (Google) | Modèle principal de Google depuis le 06/10/2026 ; garde par défaut la taille et le ratio de l'image d'entrée ; jusqu'à 14 images de référence | aistudio.google.com/docs (oct. 2026, consulté le 29/11/2026) |
| ChatGPT Images 2.6 / GPT-Image-2.6 | Sorti le 04/11/2026 ; images de référence enregistrables ; outil de sélection dans ChatGPT (sélection « pas toujours précise ») | openai.com/index/introducing-images-2-6 (04/11/2026) ; help.openai.com/en/articles/11084440 (consulté le 29/11/2026) |

## 3. Le seul test publié « plan → rendu »

archigenai.com (06/05/2026), comparaison GPT Image 2 / Nano Banana 2 sur un plan :
- **Nano Banana 2** est resté conforme au plan (murs et pièces 1:1).
- **GPT Image 2** a équarri l'emprise, ajouté une cloison, changé le nombre de logements et le calepinage ; des « règles de fidélité » en JSON n'ont pas empêché la dérive ; un plan large a été compressé vers un format presque carré.

**Limites de cette preuve** : un seul test, éditeur tiers, versions antérieures (NB2 et GPT Image 2, pas NB 2.1 ni Images 2.6). D'où une recommandation de **confiance moyenne** : Nano Banana d'abord quand la fidélité des murs compte ; ChatGPT pour une image d'ambiance. À reconfirmer par votre propre essai.

Autres observations :
- Nano Banana Pro a déformé un fond de plan qu'il devait conserver (desktoparchitect.com, 13/06/2026).
- Les deux familles se trompent en comptant les éléments répétés (fal.ai, 06/05/2026) : compter pièces et ouvertures après chaque image.
- Google (via ArchiVinci, 30/10/2026, citant la fiche modèle) : NB 2.1 peut confondre gauche et droite et a un raisonnement 3D limité ; vérifier portes, fenêtres, niveaux et proportions contre les dessins.

## 4. Principes de prompt retenus (résumé des guides officiels)

1. Commencer par le livrable : « axonométrie d'intention depuis ce plan ».
2. Nommer ce qui reste (liste de conservation) **et** ce qui change ; répéter la liste à chaque tour (OpenAI, guide de prompt ; Google, guide d'édition « change only… keep everything else »).
3. Numéroter les images et donner un rôle à chacune.
4. Un seul changement par tour ; réinjecter la dernière image validée.
5. Décrire la forme en mots en plus de l'image (« plan en L, aile courte au nord ») : Google recommande de décrire aussi en texte les détails critiques.
6. Google conseille de décrire l'état voulu positivement plutôt que « pas de X » ; OpenAI recommande d'écrire « no extra text, no watermarks ». Faire les deux : formulation positive + courte liste d'exclusions.
7. Le français est pris en charge officiellement par Gemini (fr-FR, guide Google). Pour ChatGPT, le français fonctionne en pratique ; aucune limite publiée n'a été trouvée.

## 5. Grille de contrôle pièce par pièce

| Critère | Conforme | Écart mineur | Écart bloquant |
|---|---|---|---|
| Nombre de pièces | Identique | — | Pièce ajoutée ou supprimée |
| Cloisons | Identiques | Épaisseur différente | Cloison ajoutée, supprimée ou déplacée |
| Emprise | Même forme | Angle adouci | Forme changée (L → rectangle) |
| Ouvertures par façade | Même nombre et position relative | Taille légèrement différente | Baie ajoutée ou supprimée |
| Escalier, niveaux | Identiques | — | Niveau ajouté, escalier déplacé |
| Ratio de l'image | Conservé | Recadrage léger | Plan compressé |
| Texte, cotes, logos | Absents | — | Présents |

Écart mineur → accepter et le noter si la finalité est « client » ou « interne ». Écart bloquant → corriger ce seul point. Trois échecs → arrêter.

## 6. Conformité (synthèse, voir bench juridique)

- **AI Act, art. 50(4)** (applicable depuis le 02/08/2026) : le déployeur (l'agence) doit signaler un « hypertrucage ». Les lignes directrices de la Commission (C(2026) 5054, 20/07/2026, §113) rangent les bâtiments parmi les « objets » et visent ce qui existe « ou peut plausiblement exister ». Une axonométrie clairement stylisée relève probablement moins de ce régime qu'une perspective photoréaliste ; **interprétation à confirmer**, d'où la mention prudente dès que l'image est réaliste et diffusée.
- **Code de déontologie** (version consolidée CNOA 21/07/2026) : art. 12 intégrité et transparence ; art. 14 secret professionnel ; art. 36 expliquer au client la nature des prestations.
- **Rapport CNOA « L'IA et les architectes »** (mai 2026, publié le 22/07/2026, lu via la presse) : informer le client, garder le contrôle effectif, archiver les prompts.
- **CNIL**, Q/R IA générative (18/07/2024) : pas de données clients dans un outil grand public ; désactiver la réutilisation pour l'entraînement quand c'est possible.
