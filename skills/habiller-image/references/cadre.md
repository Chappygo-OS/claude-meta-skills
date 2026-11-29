# Cadre — habiller une image

État au 29/11/2026. Faits datés et sourcés ; le reste est « à vérifier ».

## 1. À quoi sert l'habillage

| Fonction | Élément | Risque si raté |
|---|---|---|
| Échelle | Personnes, voitures, portes, mobilier | Bâtiment qui paraît plus grand ou plus petit qu'en réalité |
| Usage | Personnes en activité, mobilier | Image « catalogue » sans vie, ou usage contraire au programme |
| Saison, climat, ancrage | Végétation | Essences inadaptées au climat ; arbres adultes irréalistes à la livraison |
| Profondeur | Plans successifs (premier plan, milieu, fond) | Image confuse, éléments qui masquent l'architecture |

## 2. Contrôle d'échelle : règles de perspective

Ces règles relèvent de la géométrie de la perspective, pas d'un benchmark :
1. **Ligne d'horizon** : pour une vue prise à hauteur d'œil sur un sol plat, la ligne d'horizon est à hauteur des yeux de l'observateur ; les têtes des adultes debout s'y alignent à peu près, proches ou lointains. Une tête nettement au-dessus de l'horizon = personnage géant (ou sol en pente) ; nettement au-dessous = enfant ou nain.
2. **Repère de hauteur connue** : comparer chaque personnage à un élément coté sur le plan (porte, allège, hauteur d'étage), situé **à la même profondeur**. La valeur vient du plan ou de l'utilisateur, jamais d'une norme supposée.
3. **Cohérence relative** : voitures, bancs, tables proportionnés aux personnes voisines ; arbres de plantation plus petits que des arbres adultes.
4. **Contact au sol et ombres** : pieds posés, ombres dans la même direction que celles du bâtiment.

Vue aérienne ou plongeante : pas d'horizon utilisable ; contrôler par le repère seul.

## 3. Ce que disent les sources sur les modèles

| Point | Constat | Source |
|---|---|---|
| Échelle des personnes et de la végétation | Aucun test dédié publié | Benchmark modèles du 29/11/2026 (point ouvert) |
| Conseil officiel OpenAI | Préciser le cadrage et l'échelle relative des personnes (« full body visible ») ; « change only X… do not change anything else » ; répéter les invariants à chaque tour | developers.openai.com/api/docs/guides/image-prompting (consulté le 29/11/2026) |
| Conseil officiel Google | Décrire la scène en phrases ; modèle « ajouter/retirer un élément… en s'intégrant [comment] » ; formulation positive | aistudio.google.com/docs/image-generation (consulté le 29/11/2026) |
| Références multiples | Nano Banana 2.1 : jusqu'à 14 images, dont 10 objets et 4 personnages | aistudio.google.com/docs (oct. 2026) |
| Placement local | ChatGPT : outil de sélection, « pas toujours précis », débordements possibles | help.openai.com/en/articles/11084440 (consulté le 29/11/2026) |
| Végétation | Des listes de plantations proposées par l'IA peuvent ne pas convenir au climat local | desktoparchitect.com (13/06/2026) |
| Effets de bord | Un changement de saison a repeint une façade : nommer la couleur de façade à conserver | MeltFlex (21/10/2026) |
| Marché | « Peupler un rendu » est vendu par Rendair, Veras, mnml ; risques : personnes, voitures, arbres hors d'échelle, essences non locales, artefacts | Benchmark marché, cas 9 (29/11/2026) |

## 4. Palette végétale

Le skill **ne fabrique pas** de palette. Sources à demander à l'utilisateur : paysagiste du projet, palette du PLU ou de la commune, guide du CAUE du département, pépiniériste local. Si l'utilisateur cite une source, noter URL et date. Pour chaque essence : nom courant (et botanique si fourni), taille à la plantation, persistant ou caduc, aspect selon la saison choisie.

Pour une image de permis ou de livraison : taille à la plantation, ou âge déclaré dans la légende (« végétation représentée à environ 10 ans »). Le benchmark juridique (§1) recommande d'éviter une végétation luxuriante à maturité si la notice ne dit pas quand et à quelle taille elle sera plantée.

## 5. Personnes : ce qui est permis

| Cas | Règle |
|---|---|
| Silhouette générée, de dos, lointaine | Recommandé |
| Visage généré net et frontal | À éviter : risque de ressemblance avec une personne réelle (AI Act art. 3(60) ; lignes directrices C(2026) 5054, §129 : les droits de la personnalité s'appliquent) |
| Personne réelle identifiable sur la photo d'entrée | Accord ou floutage avant usage (art. 9 C. civ. ; règle générale, non vérifiée sur texte dans le benchmark) |
| Célébrité, personnalité, client reconnaissable | Interdit dans ce skill |
| Contenu d'influence commerciale avec visages générés | « Images virtuelles » (loi 2023-451 art. 5, réécrit par ord. 2024-978 ; rédaction actuelle à vérifier) |

## 6. Conformité

- **AI Act art. 50(4)**, applicable depuis le 02/08/2026 : le déployeur signale l'hypertrucage. Lignes directrices §116 : les retouches mineures (couleur, retrait de passants, fond à visée esthétique) ne sont pas des hypertrucages ; une image publicitaire qui rend un produit « plus attirant que dans la réalité » l'est. Un habillage qui embellit une photo réelle d'un bâtiment livré se rapproche de ce second cas : **mention recommandée, interprétation à confirmer**.
- **Pratiques commerciales trompeuses** (art. L121-1 et L121-2 C. conso, vérifiés sur Légifrance) : un environnement idéalisé montré à un particulier peut tromper sur les « caractéristiques essentielles ». La mention « non contractuelle » ne corrige pas une présentation trompeuse.
- **Permis** (art. R*431-10 C. urb.) : PC7/PC8 sont des photographies ; PC6/DP6 doit permettre d'apprécier fidèlement l'insertion (CE 10/10/2022, n° 452955). Un écran végétal inventé pour masquer un impact rapproche de la fraude (CE 05/02/2018, n° 407149).
