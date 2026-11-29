# Exemple fictif — pavillon des années 1970, ITE et menuiseries

> **Exemple fictif.** L'agence, le client, le bâtiment et les fichiers sont inventés pour illustrer la méthode. Aucune image réelle n'est utilisée ; les images sont décrites en texte.

## Entrée fournie par l'utilisateur

« Agence fictive *Ateliers du Pré-Haut*. Rénovation énergétique d'un pavillon de 1974 pour M. et Mme X (clients fictifs). J'ai pris la photo de la façade sur rue moi-même, avec l'accord des propriétaires. Travaux : ITE avec enduit blanc cassé, remplacement des fenêtres PVC blanc par de l'aluminium gris anthracite. Toiture conservée. Je veux un avant/après pour le rendez-vous de présentation, et peut-être pour la DP ensuite. J'utilise ChatGPT. »

Questions bloquantes posées (en une fois) :
1. Épaisseur d'isolant et traitement des appuis connus ? → « Pas encore arrêtés. »
2. Le coffret électrique et les câbles en façade sont-ils déplacés ? → « Non, hors lot. »
3. Référence de teinte de l'enduit ? → « Pas choisie, blanc cassé chaud. »

---

## Livrable (extraits)

# Avant/après — Pavillon X — façade sur rue — 29/11/2026

**Finalité** : client (DP6 possible ensuite : régime strict à reprendre à ce moment). **Régime** : normal, réintégration recommandée et faite.
**Outil** : ChatGPT, « Images 2.6 » affiché (déclaré).

### 1. Photo de base et droits
| Élément | Contenu | Statut |
|---|---|---|
| Fichier | `pavillon-x-avant-original.jpg`, prise le 20/11/2026, ciel couvert | Déclaré |
| Auteur | Agence ; accord des propriétaires | Déclaré |
| Floutage | Plaque d'une voiture garée floutée avant envoi | Fait |

### 2. Relevé de l'existant (confirmé par l'utilisateur)
- Niveaux : RDC surélevé sur sous-sol semi-enterré + combles non aménagés.
- Façade rue, RDC de gauche à droite : fenêtre deux vantaux, **petite fenêtre de salle d'eau (environ moitié de largeur)**, porte d'entrée, fenêtre deux vantaux. Sous-sol : porte de garage basculante.
- Toiture : deux pans, tuiles mécaniques rouges, faîtage parallèle à la rue, une cheminée à droite.
- Éléments en façade : coffret électrique à gauche de la porte de garage, deux câbles aériens, descente d'eau à droite.
- Contexte : maison voisine à gauche (enduit jaune, portail vert), trottoir, lampadaire.

### 3. Travaux à représenter
| Travail | Matériau, teinte | Effet visible | À relever | Statut |
|---|---|---|---|---|
| ITE + enduit | Enduit minéral taloché fin, blanc cassé chaud | Teinte et texture ; tableaux plus profonds | Épaisseur, appuis, référence de teinte | Déclaré / teinte hypothèse |
| Menuiseries | Aluminium gris anthracite | Fenêtres seulement ; porte d'entrée conservée | Partition exacte | Déclaré |

**Hors travaux** : toiture, cheminée, porte de garage, coffret, câbles, descente d'eau, voisin, trottoir.

### 5. Passe 1 — façade (variante ChatGPT, façade sélectionnée dans l'éditeur)
```
LIVRABLE : version « projet » de cette photo pour un avant/après de rénovation, présentation client. Photo réelle, rendu photographique.
CHANGEMENT UNIQUE : modifie uniquement les surfaces de façade du pavillon (RDC et sous-sol) : isolation par l'extérieur finie par un enduit minéral taloché fin, teinte blanc cassé légèrement chaud ; les tableaux des fenêtres paraissent un peu plus profonds, menuiseries existantes conservées à leur place.
À CONSERVER STRICTEMENT : même cadrage, même point de vue, même format ; même ciel couvert, même lumière, mêmes ombres ; RDC de gauche à droite : fenêtre deux vantaux, petite fenêtre de salle d'eau (moitié de largeur), porte d'entrée, fenêtre deux vantaux ; porte de garage basculante ; toiture deux pans en tuiles mécaniques rouges, faîtage parallèle à la rue, cheminée à droite ; coffret électrique, deux câbles aériens et descente d'eau inchangés ; maison voisine à gauche (enduit jaune, portail vert), trottoir et lampadaire inchangés.
Ne change rien d'autre. Matériaux intacts et neufs. Aucun texte, aucun logo, aucun filigrane.
```
Variante Nano Banana fournie pour mémoire (gabarit § 2 de `prompts.md`).

**Contrôle passe 1** : F1–F8 OK ; **F9 écart** : le portail du voisin est devenu gris et le ciel plus bleu. Comme ces zones seront rétablies par la réintégration (étape 7), pas de nouvelle passe : écart levé par réintégration, noté au contrôle.

### Passe 2 — menuiseries
Prompt : gabarit § 3 de `prompts.md`, avec « enduit blanc cassé validé en passe 1 » dans la conservation.

**Contrôle passe 2** :
| ID | Attendu | Constaté | Statut |
|---|---|---|---|
| F2 | 3 fenêtres + 1 petite fenêtre au RDC | 4 fenêtres | OK (nombre) |
| F4 | Petite fenêtre de salle d'eau, moitié de largeur | **Agrandie à la taille des autres** | **Écart (B)** |
| F11 | Aucun texte | Aucun | OK |

Verdict : **à corriger**, passe 1 sur F4. Consigne (ChatGPT, zone de la petite fenêtre sélectionnée) :
```
Modifie uniquement la deuxième fenêtre en partant de la gauche au rez-de-chaussée : c'est une petite fenêtre de salle d'eau, d'environ la moitié de la largeur des autres fenêtres, un seul vantail, aluminium gris anthracite, à la même position que sur la photo d'origine ; l'enduit autour reprend la place libérée.
Ne change rien d'autre. À CONSERVER STRICTEMENT : [bloc de conservation complet, enduit et menuiseries validés compris]. Aucun texte, aucun logo, aucun filigrane.
```
Passe 2bis : petite fenêtre rétablie ; contrôle F1–F14 OK.

### 7. Réintégration
L'image ChatGPT n'avait pas le même ratio que la photo : alignement sur les angles du pavillon et le faîtage, puis masque révélant seulement les façades du pavillon et les menuiseries. Bascule et 50 % d'opacité : voisin, portail vert, ciel, câbles et trottoir identiques à l'original. Réintégration validée.

### 8. Paire finale
Avant = `pavillon-x-avant-original.jpg` ; après = `pavillon-x-apres-reintegre.jpg` ; même taille ; étiquettes « Existant » / « Projet ».

### 9. Conformité et mentions
| Point | Statut | Action |
|---|---|---|
| C-CLI-1 | À faire | Mention ci-dessous |
| C-CLI-2 | À faire | Expliquer l'usage de l'IA au rendez-vous |
| C-CLI-3 | OK | Coffret, câbles et voisin laissés tels quels |
| Future DP6 | À reprendre | Régime strict, teinte conforme à la notice, mention de méthode ; DP7/DP8 = photos d'origine, jamais l'après |

Mention : « Projet de rénovation — image d'intention, non contractuelle, retouchée avec l'aide d'un outil d'intelligence artificielle à partir d'une photo de l'existant. Teinte indicative. » — sous la paire.

### 10. Entrée d'archive (extrait)
| ID | Outil | Images d'entrée | Prompts | Fichier | Contrôle | Décision |
|---|---|---|---|---|---|---|
| PVX-20261129-1 | ChatGPT Images 2.6 (déclaré) | Photo agence, accord propriétaires | Passes 1, 2, 2bis | pavillon-x-apres-reintegre.jpg | F9 levé par réintégration ; F4 corrigé | Utilisable (client) |

### 11. À relever et hypothèses
- Épaisseur d'isolant et traitement des appuis (la profondeur des tableaux est indicative).
- Référence de teinte de l'enduit : « blanc cassé chaud » est une hypothèse.
- Compte ChatGPT professionnel et réglage d'entraînement : à vérifier.
