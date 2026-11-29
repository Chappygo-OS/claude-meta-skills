# Exemple fictif — séjour d'une maison neuve, planche d'ambiance → vue

> **Exemple fictif.** Le projet, les personnes et les mesures sont inventés pour illustrer la méthode. Aucune image réelle n'est utilisée.

## Entrée fournie par l'utilisateur

« Maison neuve, séjour de 6,20 × 4,10 m, hauteur sous plafond 2,50 m. J'ai une capture SketchUp en vue blanche depuis l'entrée et une planche d'ambiance de 5 images trouvées sur internet. Je veux une image pour le rendez-vous client de jeudi. Outil : Gemini. »

Questions bloquantes posées (en une fois) :
1. Combien d'ouvertures sur la capture, et lesquelles doivent absolument rester ?
2. Les 5 images de la planche sont-elles à vous ou à des tiers ? Que doit apporter chacune ?
3. Quel mobilier principal, avec quelles dimensions ?

Réponses : baie coulissante 2,40 m au sud, fenêtre 1,20 m à l'ouest, porte d'entrée (hauteur 2,04 m d'après la maquette), poêle à bois dans l'angle ; images de tiers (magazine, site de fabricant) ; canapé 2,20 m, table de 1,60 m pour 6, buffet bas [dimensions à relever].

---

## Livrable (extraits)

### Intérieur d'ambiance — Séjour — Maison (fictif) — novembre 2026
**Mode** : A. **Finalité** : client. **Outil** : Nano Banana 2.1 (Gemini).

### 1. Fiche de cadrage (extrait)
| Champ | Valeur | Statut |
|---|---|---|
| Dimensions | 6,20 × 4,10 m | Déclaré |
| HSP | 2,50 m | Déclaré (maquette) |
| Ouvertures | Baie 2,40 m sud, fenêtre 1,20 m ouest, porte d'entrée | Observé sur la capture |
| Repère d'échelle | Porte d'entrée, 2,04 m | Observé (maquette) |
| Éléments fixes | Poêle dans l'angle sud-est | Observé |

### 3. Références
| N° | Rôle unique | Garde | Exclut | Droits |
|---|---|---|---|---|
| 1 | Base (capture SketchUp) | Tout le structurel | — | Propre |
| 2 | Palette | Tons ocre, lin, chêne | Mobilier, composition | Tiers : usage interne seulement, à vérifier avant toute publication |
| 3 | Forme du canapé | Silhouette basse | Marque, détails reconnaissables | Tiers : à vérifier |
| 4 | Texture du sol | Chêne huilé, lames larges | — | Remplacée par une photo d'échantillon prise par l'agence |
| 5 | Suspension design connue | — | **Retirée** : pièce reconnaissable | — |

**Hypothèse** : l'image reste interne au rendez-vous client ; toute publication ultérieure exigera de vérifier les droits des images 2 et 3 ou de les remplacer.

### 4. Plan des passes
1. Sol et murs (parquet chêne huilé, enduit chaux blanc cassé). 2. Mobilier principal. 3. Lumière de fin d'après-midi. 4. Textiles et décoration.

### 5. Prompt passe 2 (Nano Banana)
```
En utilisant l'image 1 (séjour, base à conserver, sol et murs déjà validés), place un canapé trois places
en lin écru à la silhouette basse de l'image 3, contre le mur plein face à la baie, et une table en chêne
de 1,60 m avec six chaises près de la fenêtre ouest. Le canapé mesure 2,20 m : un peu moins que la baie
coulissante de 2,40 m. La pièce, la hauteur sous plafond de 2,50 m, la baie, la fenêtre, la porte d'entrée,
le poêle et le parquet restent exactement identiques ; même cadrage, même lumière. Aucun texte ni logo,
aucune marque visible.
```
Variante ChatGPT : même contenu, ligne de rôles « Image 1 : base… Image 3 : silhouette du canapé seulement », zone du mur sélectionnée avec l'outil Sélection.

### 6. Contrôle passe 2 — écart détecté
| Ouvertures | HSP / proportions | Éléments techniques | Matières | Marques / texte | Décision |
|---|---|---|---|---|---|
| ✔ 3 | ✔ | **Poêle disparu** ✘ | ✔ | ✔ | Corriger |

Correction ciblée :
```
Le poêle à bois de l'image 1, dans l'angle à droite de la baie, a disparu. Restitue-le exactement
à sa place et à sa taille d'origine. Ne change rien d'autre.
```
Contrôle 2 bis : poêle présent ✔ → validée (1 échec).

### 7. Plausibilité du mobilier
| Meuble | Déclaré | Sur l'image | Circulations | Contact | Verdict |
|---|---|---|---|---|---|
| Canapé | 2,20 m | Légèrement plus court que la baie ✔ | Passage vers la baie dégagé | Au sol, adossé | Plausible |
| Table | 1,60 m | Environ deux tiers de la largeur de la baie (1,60 / 2,40) — cohérent | Chaises dégagées de la fenêtre | ✔ | Plausible |
| Buffet bas | [à relever] | — | — | — | Non généré tant que la dimension manque |

### 8. Mentions et information du client
Mention : « Image d'intention générée par IA, non contractuelle : dimensions, matériaux et mobilier à confirmer sur plans et échantillons. »
Message au client : « Cette image montre l'ambiance proposée pour le séjour. Elle a été produite avec un outil d'IA à partir de notre maquette ; les proportions ont été contrôlées, mais elle ne remplace ni les plans ni les échantillons. Les meubles sont indicatifs. »

### 10. À relever / à vérifier
- Dimensions du buffet bas.
- Droits des références 2 et 3 avant toute publication.

### 11. Suite
Contrôle final avec `controler-image-ia` ; variante « sol clair / sol foncé » avec `variantes-materiaux-lumiere`.
