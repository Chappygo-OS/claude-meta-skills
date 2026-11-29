# Exemple fictif — contrôle d'un rendu de maison individuelle

> **Exemple fictif.** L'agence, le projet, les personnes et les fichiers sont inventés pour illustrer la méthode. Aucune image réelle n'est utilisée ; les images sont décrites en texte.

## Entrée fournie par l'utilisateur

« Agence fictive *Atelier Combe & Sorgue*. Projet : maison neuve « Les Grillons », R+1, toiture deux pans en tuile canal. J'ai fait une capture SketchUp en vue blanche (façade sud et pignon est, vue à hauteur de piéton) et j'ai demandé un rendu dans ChatGPT. C'est pour le rendez-vous client de jeudi ; si ça plaît, je le mettrai sur Instagram. Prompt utilisé : celui du skill rendu-esquisse, passe 1. »

Description de la base (capture SketchUp) : RDC avec porte d'entrée pleine au centre, deux portes-fenêtres à gauche, une fenêtre à droite ; R+1 avec trois fenêtres alignées au-dessus de la porte-fenêtre gauche, de la porte d'entrée et de la fenêtre droite ; pignon est avec une fenêtre au R+1 ; toiture deux pans, faîtage parallèle à la façade sud, débord de toit sur la façade sud ; terrain plat, aucune végétation modélisée.

Description de l'image produite (ChatGPT, outil affiché : « Images 2.6 ») : enduit blanc cassé, menuiseries gris anthracite, tuiles canal, lumière de fin d'après-midi ; au R+1 de la façade sud, **quatre** fenêtres ; deux oliviers devant la maison ; ciel légèrement nuageux.

Questions bloquantes posées (en une fois) :
1. L'image servira-t-elle aussi pour une publication ? → « Peut-être Instagram ensuite. »
2. Qu'est-ce qui devait rester strictement identique ? → « Tout le bâti ; la végétation est libre. »
3. Les oliviers sont-ils prévus au projet ? → « Pas décidé. »

---

## Livrable — passe 1

# Contrôle d'image IA — Les Grillons — Image 1, passe 1 — 29/11/2026

**Finalité** : client (publication réseaux envisagée : contrôle C-RES à refaire avant publication).
**Base de référence** : capture SketchUp vue blanche `grillons-sud-est.png`. **Image contrôlée** : `grillons-rendu-p1.png`.
**Outil et modèle** : ChatGPT, « Images 2.6 » (déclaré). **Mode** : déclaratif (images décrites par l'utilisateur).

### 1. Verdict
- **Verdict** : À corriger avec consigne ciblée.
- Motif : F2 et F3 en écart (une fenêtre ajoutée au R+1 sud, rythme des travées rompu).
- Prochaine action : passe 2 sur F2 uniquement.

### 2. Liste de conservation de référence
- Deux niveaux : RDC et R+1, pas de combles visibles.
- Façade sud RDC, de gauche à droite : porte-fenêtre, porte-fenêtre, porte d'entrée pleine, fenêtre (4 baies).
- Façade sud R+1 : exactement 3 fenêtres, au-dessus de la porte-fenêtre gauche, de la porte d'entrée et de la fenêtre droite.
- Pignon est : 1 fenêtre au R+1.
- Toiture deux pans, faîtage parallèle à la façade sud, débord sur la façade sud, aucune lucarne.
- Cadrage, hauteur de vue et ratio de la capture SketchUp.

### 3. Fidélité (extrait)
| ID | Point | Attendu (base) | Constaté (image) | Statut | Sév. |
|---|---|---|---|---|---|
| F1 | Niveaux | RDC + R+1 | RDC + R+1 | OK (déclaré) | B |
| F2 | Baies R+1 sud | 3 fenêtres | 4 fenêtres | Écart (confirmé par l'utilisateur) | B |
| F3 | Alignements | Fenêtres R+1 au-dessus de 3 baies du RDC | 4e fenêtre entre la porte d'entrée et la fenêtre droite, hors travée | Écart | B |
| F5 | Toiture | 2 pans, faîtage // façade sud | Conforme | OK (déclaré) | B |
| F7 | Échelle | Porte d'entrée comme repère | Hauteur à l'égout **à relever** sur les plans pour comparer | Non vérifiable | B |
| F11 | Texte, logo | Aucun | Aucun signalé | OK (déclaré) | B |
| F13 | Végétation | Libre | 2 oliviers | OK pour un client ; *hypothèse* : à retirer ou à confirmer avant publication | M |

### 4. Conformité (client)
| ID | Point | Statut | Action |
|---|---|---|---|
| C-CLI-1 | Mention non contractuelle | À faire | Voir § 5 |
| C-CLI-2 | Client informé de l'usage de l'IA | À faire | Une phrase lors du rendez-vous et dans le support |
| C-CLI-3 | Pas de résultat embelli | OK | Oliviers à signaler comme « non décidés » |
| C-TR-1 | Données et compte | À vérifier | Compte professionnel ? entraînement désactivé ? |
| C-TR-2 | Droits d'entrée | OK | Capture de la maquette de l'agence |

### 6. Consigne de correction
**Point traité** : F2 (F3 se règle avec). **Passe** : 2 sur ce point.

Variante ChatGPT (sélectionner la zone du R+1 sud avec l'outil de sélection) :
```
Modifie uniquement la façade sud du premier étage : elle comporte exactement trois fenêtres identiques,
placées au-dessus de la porte-fenêtre de gauche, de la porte d'entrée et de la fenêtre de droite du rez-de-chaussée.
Ne change rien d'autre. À conserver strictement : deux niveaux ; au rez-de-chaussée, de gauche à droite,
deux portes-fenêtres, une porte d'entrée pleine, une fenêtre ; une fenêtre au premier étage du pignon est ;
toiture deux pans en tuile canal, faîtage parallèle à la façade sud, débord conservé, aucune lucarne ;
enduit blanc cassé ; menuiseries gris anthracite ; même cadrage, même lumière, mêmes ombres, même ratio.
Aucun texte, aucun logo, aucun filigrane.
```
Variante Nano Banana :
```
Image 1 : capture de maquette, référence de la géométrie. Image 2 : rendu à corriger.
À partir de l'image 2, modifie uniquement le premier étage de la façade sud pour qu'il comporte exactement
trois fenêtres identiques, chacune alignée au-dessus d'une baie du rez-de-chaussée comme sur l'image 1.
Garde tout le reste exactement identique : [même liste de conservation], en conservant le style,
la lumière et la composition d'origine. L'image ne comporte aucun texte ni logo.
```
Réintégration dans l'original : non nécessaire (pas de photo d'origine).

---

## Livrable — passe 2 (résumé)

Image `grillons-rendu-p2.png`, décrite par l'utilisateur : trois fenêtres au R+1, alignées ; **la porte d'entrée est devenue vitrée**.

| ID | Statut |
|---|---|
| F2, F3 | OK (comptage confirmé) |
| F4 | **Écart** : porte d'entrée pleine devenue vitrée (effet de bord de la correction) |

**Verdict** : à corriger, passe 1 sur F4. Consigne : « Modifie uniquement la porte d'entrée : porte pleine gris anthracite, sans vitrage… » + liste de conservation complète.

## Livrable — passe 3 (résumé)

Tous les points B sont OK ; F7 reste « non vérifiable » faute de hauteur à l'égout, accepté pour une image d'intention client (réserve écrite). **Verdict** : Utilisable avec réserves (client). Avant Instagram : refaire le bloc C-RES et décider des oliviers.

### Mentions à apposer
| Mention | Emplacement |
|---|---|
| « Image d'intention, non contractuelle. Réalisée avec l'aide d'un outil d'intelligence artificielle à partir de la maquette de l'agence. » | Sous l'image dans le support du rendez-vous |
| Si publication : « Image générée par IA — projet non réalisé » | Première ligne de la légende |

### Entrée d'archive
| ID | Date | Projet / finalité | Outil et modèle | Compte | Images d'entrée | Liste de conservation | Prompt (passe) | Fichier | Contrôle | Décision | Mentions | Validé par |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GRI-20261129-1 | 29/11/2026 | Les Grillons / client | ChatGPT Images 2.6 (déclaré) | À vérifier | Image 1 : capture SketchUp (agence) | § 2 | Passes 1 à 3, textes joints | grillons-rendu-p3.png | F7 non vérifiable ; reste OK | Utilisable avec réserves | Mention client | Architecte responsable (fictif) |

### À relever
- Hauteur à l'égout et au faîtage (plans) pour contrôler F7.
- Type de compte ChatGPT et réglage d'entraînement (C-TR-1).
