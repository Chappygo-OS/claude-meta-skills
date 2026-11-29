# Exemple fictif — grille de bardages puis série de conditions pour une maison neuve

> **Exemple fictif.** Le projet, les personnes et les données sont inventés pour illustrer la méthode. Aucune image réelle n'est utilisée.

## Entrée fournie par l'utilisateur

« Vue extérieure validée hier d'une maison R+1 : rez-de-chaussée en enduit blanc cassé, étage en bardage mélèze naturel, menuiseries alu anthracite, toiture à deux pans en tuiles plates. Le client hésite sur le bardage. Ensuite je veux la même vue en été, en hiver, au crépuscule et de nuit pour une publication LinkedIn. Outil : Gemini. »

Questions bloquantes posées (en une fois) :
1. Quels bardages voulez-vous comparer (essence, finition, pose) ?
2. Orientation de la façade visible ?
3. Pour la série de conditions : quel bardage, celui de l'image validée ou celui choisi par le client ?

Réponses : mélèze prégrisé, fibres-ciment anthracite, zinc quartz, pose verticale partout ; façade orientée sud-ouest ; série de conditions sur l'image validée telle quelle.

---

## Livrable (extraits)

### Variantes — matériaux — Maison (fictif) — novembre 2026
**Finalité** : client. **Outil** : Nano Banana 2.1. **Question** : quel bardage pour l'étage ?

### 1. Image mère
| Champ | Valeur | Statut |
|---|---|---|
| V00 | vue-sud-ouest-validee.png, validée le [date] par l'architecte | Observé |
| Ratio | 3:2 | Observé |
| Géométrie | R+1, 7 baies (3 au RDC, 4 à l'étage), toiture deux pans | Observé (compté) |
| Matériaux | Enduit blanc cassé (RDC), mélèze naturel brun miel (étage), menuiseries anthracite | Observé |

### 2. Plan de grille
| Code | Variable | Formulation |
|---|---|---|
| V00 | Mère | Mélèze naturel |
| V01 | Bardage | Mélèze prégrisé, lames verticales, pose jointive, intact et neuf |
| V02 | Bardage | Panneaux fibres-ciment anthracite, joints creux alignés sur les baies, intacts et neufs |
| V03 | Bardage | Zinc quartz à joints debout verticaux, intact et neuf |

### 4. Prompt V02 (Nano Banana, depuis V00)
```
En utilisant l'image fournie (V00), modifie uniquement le bardage de l'étage : mélèze naturel →
panneaux fibres-ciment anthracite, joints creux verticaux alignés sur les baies, intacts et neufs.
Le rez-de-chaussée garde exactement son enduit blanc cassé ; les quatre fenêtres de l'étage et les trois
baies du rez-de-chaussée restent à leur place avec leurs menuiseries anthracite ; la toiture en tuiles
plates, le jardin, le ciel et le cadrage restent exactement identiques. Aucun texte ni logo dans l'image.
```
Variante ChatGPT : même texte, précédé de « Image 1 : V00, base à conserver », zone de l'étage sélectionnée avec l'outil Sélection, et « même taille et même ratio 3:2 que l'image 1 ».

### 5. Contrôle de dérive — écart détecté
| Code | Cadrage | Géométrie | Zones non concernées | Couleurs | Reflets | Texte | Décision |
|---|---|---|---|---|---|---|---|
| V01 | ✔ | ✔ 7 baies | ✔ | ✔ | ✔ | ✔ | Validée |
| V02 | ✔ | **Fenêtre d'angle de l'étage élargie** ✘ | Enduit RDC légèrement gris ✘ | ✘ | ✔ | ✔ | Corriger |
| V03 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | Validée |

Correction V02 : recomposition sur V00 (seule la zone du bardage de l'étage est gardée) — l'enduit du RDC redevient celui de V00 ; la fenêtre d'angle reste élargie car elle est dans la zone. Nouvelle passe depuis V00 avec le bloc renforcé : « la fenêtre d'angle de l'étage garde exactement sa largeur, identique à celle de V00 ». Contrôle : ✔ → V02 validée après recomposition (1 échec).

### 6. Grille
2 × 2 : V00, V01, V02, V03. Légendes : « Mélèze naturel (actuel) », « Mélèze prégrisé », « Fibres-ciment anthracite », « Zinc quartz ». Pied de grille :
> « Variantes générées par IA à partir d'une même image, non contractuelles : couleurs et textures à valider sur échantillons. »

### Série de conditions (seconde grille, extrait)
Grille distincte, depuis la même V00, finalité réseaux. Variantes : V11 été fin d'après-midi (soleil bas venant du sud-ouest, cohérent avec l'orientation), V12 hiver neige, V13 crépuscule, V14 nuit. Couleurs à préserver nommées dans chaque prompt : « enduit blanc cassé, mélèze naturel brun miel ».

Contrôle V12 : bardage devenu gris-vert ✘ (dérive documentée de recoloration saisonnière) → correction ciblée « restituer exactement le mélèze naturel brun miel de V00 » → ✔.
Contrôle V13/V14 : pièces éclairées = séjour RDC + chambre étage gauche dans les deux ✔.

**Hypothèse** : de la neige est plausible sur la commune ([à vérifier] selon la localisation réelle du projet) ; sinon V12 devient « hiver sans neige ».

Pied de grille réseaux : « Images générées par IA — projet non réalisé. »

### 9. À relever / à vérifier
- Références de teinte des panneaux fibres-ciment et du zinc auprès des fabricants retenus.
- Plausibilité de la neige pour la commune.
- Compatibilité des bardages avec le PLU (à vérifier par l'architecte, hors périmètre).

### 10. Suite
Contrôle final des deux grilles avec `controler-image-ia` ; format carré et texte d'accompagnement avec `images-reseaux-sociaux`.
