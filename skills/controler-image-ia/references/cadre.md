# Cadre — contrôler une image architecturale produite par IA

État des sources au 29/11/2026. Les noms de modèles et fonctions évoluent vite : relever ceux que l'outil affiche réellement.

## 1. Pourquoi contrôler : ce que disent les éditeurs et les tests

### Modèles visés
- **ChatGPT Images 2.6** (API : `gpt-image-2.6-flare`, rapide ; `gpt-image-2.6-sunburst`, plus de détail et d'édition cohérente), sorti le 04/11/2026, disponible dans tous les abonnements ChatGPT (openai.com/index/introducing-images-2-6, 04/11/2026). Les quotas du plan gratuit et le modèle exact servi aux comptes gratuits ne sont pas publiés : *à vérifier*.
- **Nano Banana 2.1** (Google), sorti le 06/10/2026, modèle principal dans l'application Gemini, AI Studio et d'autres services ; **Nano Banana Pro** reste proposé pour les tâches complexes et le texte dense (aistudio.google.com, docs, octobre 2026 ; androidauthority.com, 06/10/2026).

### Limites reconnues ou observées
| Limite | Source (date) |
|---|---|
| Placement précis difficile dans les compositions sensibles à la mise en page ; cohérence « variable » | developers.openai.com, guide image-generation (consulté le 29/11/2026) |
| L'outil Sélection de ChatGPT « n'est pas toujours précis » ; la retouche peut déborder de la zone | help.openai.com/en/articles/11084440 (consulté le 29/11/2026) |
| Les modifications répétées changent des détails qu'on voulait garder : reprendre les contraintes à chaque tour, réintégrer dans l'original | OpenAI, guide image-prompting (consulté le 29/11/2026) |
| Nano Banana 2.1 : cohérence entrée/sortie « pas toujours parfaite », confusion gauche/droite, édition par masque suivie partiellement, raisonnement 3D limité (fiche modèle citée par un éditeur concurrent) | archivinci.com (mis à jour le 30/10/2026) |
| Erreurs de comptage d'éléments répétés sur les deux familles de modèles | fal.ai (06/05/2026) |
| Test plan → rendu : un modèle a ajouté une cloison, changé le nombre de logements et comprimé le format ; l'autre est resté fidèle | archigenai.com (06/05/2026), versions antérieures (GPT Image 2, NB2) |
| Dérive de forme au premier passage esquisse → rendu ; meilleure gestion des perspectives fuyantes côté ChatGPT | desktoparchitect.com (13/06/2026) |
| Changement de saison qui repeint la façade ; légendes non demandées sur les planches ; logos repris des références | meltflexai.com (testé le 21/10/2026, source éditeur) |
| Étages en trop et fenêtres dupliquées : les erreurs que les clients repèrent le plus vite « parce qu'ils savent compter » | Maverickframe, « AI Rendering Reality Check 2026 » (21/09/2026, lu via résumé secondaire) |
| Éléments qui se déplacent d'un angle de vue à l'autre | architizer.com (~12/2025) |

Aucun test indépendant d'architecture ne compare encore Nano Banana 2.1 et GPT-Image-2.6 (bench du 29/11/2026). Les constats ci-dessus portent souvent sur des versions antérieures : ils justifient le contrôle, pas un classement des outils.

### Marquage par les outils
- OpenAI : chaque image ChatGPT ou API porte C2PA et SynthID, sans filigrane visible (help.openai.com/en/articles/8912793, mis à jour ~mi-novembre 2026).
- Google : SynthID sur toutes les images, C2PA depuis Nano Banana Pro ; le filigrane visible de l'application Gemini peut être désactivé depuis août 2026, sauf là où la loi l'exige (techrepublic.com, 08/2026). Disponibilité de ce réglage en France : *à vérifier*.
- Ces métadonnées disparaissent souvent à la capture d'écran, à l'export ou à la recompression. Elles ne remplacent pas la mention de l'agence.

## 2. Principes de correction (guides officiels, résumés)

- **Dire ce qui change et ce qui reste** : « change uniquement X… ne change rien d'autre », puis lister les invariants (angle de vue, lumière, ombres, objets environnants) — OpenAI, guide image-prompting.
- **Reprendre les invariants à chaque tour**, parce qu'ils dérivent — OpenAI.
- **Un changement par tour**, en repartant de la dernière image — OpenAI ; Google recommande aussi de petites itérations successives.
- **Réintégrer (« composite ») la zone validée dans l'original** quand des pixels doivent rester identiques — OpenAI.
- **Décrire l'état voulu en positif** plutôt qu'une liste de « pas de X » — Google, guide de génération d'images Gemini.
- **Gabarit d'édition Google** (paraphrase) : « À partir de l'image fournie, modifie uniquement [élément] pour [nouvel état] ; garde tout le reste exactement identique, en conservant style, lumière et composition. »
- **Références numérotées avec un rôle** (« Image 1 : photo du site ; Image 2 : échantillon de bardage ») — OpenAI et Google. Nano Banana accepte jusqu'à 14 images ; aucun maximum n'est publié côté OpenAI (*à vérifier*).
- Les prompts en français sont officiellement pris en charge par Google (fr-FR parmi les langues les plus performantes).

## 3. Cadre juridique et déontologique (résumé, non un avis juridique)

| Sujet | Règle ou repère | Source |
|---|---|---|
| Pièce PC6/PCMI6/DP6 | « document graphique permettant d'apprécier l'insertion du projet… » ; aucune technique imposée | C. urb. art. R*431-10 c), Légifrance (consulté le 29/11/2026) |
| PC7/PC8 | Deux documents **photographiques**, points et angles reportés sur les plans | R*431-10 d) |
| Dossier inexact | Illégalité seulement si les défauts ont pu fausser l'appréciation de l'administration | CE, 10/10/2022, n° 452955, pt 12 |
| Fraude | Une simple imprécision n'est pas une fraude ; la fraude suppose une manœuvre pour tromper, et permet le retrait à tout moment | CE, 05/02/2018, n° 407149 |
| Pratiques trompeuses | Présentation de nature à induire en erreur sur les caractéristiques essentielles du bien | C. consom. L121-1, L121-2 (Légifrance) ; sanctions L132-2 |
| Transparence IA | Le déployeur d'une image « hypertrucage » la signale, au plus tard à la première exposition ; régime allégé pour l'œuvre manifestement artistique | AI Act (règl. UE 2024/1689) art. 50(4)-(5), applicable depuis le 02/08/2026 |
| Lecture de la Commission | Une agence qui utilise ChatGPT ou Gemini est déployeur (§12-14) ; les bâtiments sont des « objets », ce qui « peut plausiblement exister » suffit (§113) ; retouches mineures exclues (§116) ; l'étiquette ne guérit ni la contrefaçon ni la publicité trompeuse (§128-129) | Lignes directrices C(2026) 5054 du 20/07/2026 |
| Droit d'auteur des images | Production « hybride » protégeable ; production « synthétique » sans apport humain significatif hors droit d'auteur ; conserver les preuves de l'apport | Rapport CSPLA, séance du 09/07/2026 |
| Déontologie | Intégrité et transparence (art. 12), secret (art. 14), contrefaçon d'une œuvre architecturale interdite (art. 24), pas d'appréciation erronée de ses moyens (art. 35), explications au client (art. 36) | Code de déontologie, version CNOA consolidée au 21/07/2026 |
| Rapport CNOA sur l'IA | Contrôle effectif de l'architecte, information du client, archivage des prompts, ne pas présenter un projet artificiel comme réalisé | Rapport CNOA mai 2026, publié le 22/07/2026 (lu via presse et extraits) |
| Données | Pas de données personnelles ou clients dans un outil grand public ; désactiver la réutilisation pour l'entraînement ; charte interne | CNIL, Q/R IA générative, 18/07/2024 |

Points ouverts : aucune jurisprudence sur une insertion produite par IA ; application de l'art. 50(4) à un projet non construit non tranchée par un exemple officiel ; aucune règle française générale sur l'IA dans les concours.

## 4. Mentions (textes prêts à l'emploi)

| Finalité | Mention | Emplacement |
|---|---|---|
| Client | « Image d'intention, non contractuelle. Réalisée avec l'aide d'un outil d'intelligence artificielle à partir de [l'esquisse / la maquette / la photo] de l'agence. » | Sous l'image, dans le support remis |
| PC6 / DP6 | « Insertion réalisée par photomontage assisté par IA à partir des photos PC7/PC8 ; géométrie conforme aux plans PC2 à PC5. » (recommandation de prudence, pas une obligation écrite) | Cartouche ou légende de la pièce |
| PC7 / PC8 | Aucune : photographies réelles uniquement | — |
| Concours | Selon le règlement ; à défaut, aucune mention qui romprait l'anonymat ; déclarer l'usage de l'IA si le règlement le demande | Selon règlement |
| Réseaux, site, plaquette | « Image générée par IA — projet non réalisé » ou « Photo retouchée par IA — projet de rénovation, non réalisé » | Sur l'image ou en première ligne de la légende |
| Image stylisée (aquarelle, collage) | « Illustration réalisée avec l'aide de l'IA » (forme discrète admise pour le contenu manifestement artistique, art. 50(4)) | Légende |
| Interne | Aucune ; archive obligatoire en interne | — |

## 5. Consignes de correction (gabarits)

Une consigne = un seul point. Toujours reprendre la liste de conservation complète.

**Variante ChatGPT (Images 2.6)**
```
Modifie uniquement [zone précise] : [état attendu décrit en positif, avec le nombre exact].
Ne change rien d'autre. À conserver strictement : [liste de conservation complète].
Même cadrage, même lumière, mêmes ombres, même ratio. Aucun texte, aucun logo, aucun filigrane.
```
Dans l'interface, désigner la zone avec l'outil de sélection de l'éditeur d'image ou un commentaire sur l'image (fonctions présentées avec Images 2.5) ; le markup, qui permet d'entourer une zone, a été annoncé avec Images 2.6 (dans l'API ; disponibilité dans l'interface *à vérifier*). La sélection n'étant pas toujours précise, vérifier les abords de la zone.

**Variante Nano Banana (Gemini)**
```
À partir de l'image fournie, modifie uniquement [élément] pour que [état attendu décrit en positif, avec le nombre exact].
Garde tout le reste exactement identique : [liste de conservation complète],
en conservant le style, la lumière et la composition d'origine. L'image ne comporte aucun texte ni logo.
```
Si la base d'origine est aussi jointe : « Image 1 : base de référence de la géométrie. Image 2 : image à corriger. »

**Exemples d'état attendu en positif**
- « La façade sud du R+1 comporte exactement trois fenêtres identiques, chacune alignée au-dessus d'une des trois baies du rez-de-chaussée. »
- « La toiture est à deux pans symétriques, faîtage parallèle à la rue, sans lucarne. »
- « La maison voisine à gauche est identique à la photo d'origine. »
