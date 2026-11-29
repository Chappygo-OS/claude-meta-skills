# Exemple fictif — DP6 pour ravalement et menuiseries d'une maison de bourg

> **Exemple fictif.** Le projet, le lieu, les personnes et les mesures sont inventés pour illustrer la méthode. Aucune image réelle n'est utilisée.

## Entrée fournie par l'utilisateur

« Déclaration préalable pour une maison de bourg R+1 en abords de monument historique. Travaux : enduit actuel gris ciment remplacé par un enduit à la chaux teinte sable, volets battants PVC blancs remplacés par des volets bois peints vert sauge, et un abri de jardin de 2,20 m de haut côté cour (non visible depuis la rue). J'ai la photo DP7 depuis la place. Outil : ChatGPT. »

Questions bloquantes posées (en une fois) :
1. Le point de vue de la DP7 est-il reporté sur le plan de masse ?
2. Quels repères de hauteur visibles sur la photo avez-vous mesurés sur place ?
3. La notice indique-t-elle les références exactes de l'enduit et de la peinture ?

Réponses : point de vue reporté (n° 1) ; porte d'entrée mesurée à 2,15 m, appui de fenêtre du 1er étage à [à relever] ; enduit « chaux aérienne, finition talochée, teinte sable » sans référence fabricant ; vert sauge [référence à relever].

---

## Livrable (extraits)

### Insertion paysagère — DP6 — Maison de bourg (fictif) — novembre 2026
**Outil** : ChatGPT Images 2.6. **Statut** : insertion IA classe A.

### 1. Aiguillage
| Élément | Classe | Justification | PLU en jeu ? |
|---|---|---|---|
| Enduit | A | Changement de teinte et de finition, sans volume | Aspect (abords MH) — avis ABF |
| Volets | A | Mêmes dimensions, même nombre | Aspect |
| Abri de jardin | — | Non visible depuis l'espace public : hors DP6 ; à traiter dans les autres pièces | Hauteur à vérifier par l'architecte |

### 2. Photo de base
DP7 elle-même, prise le [date] à 10 h depuis la place, point de vue n° 1 sur le plan de masse. Statut : Observé.

### 3. Repères et conservation
| Repère | Hauteur | Statut |
|---|---|---|
| Porte d'entrée | 2,15 m (mesurée par l'architecte) | Observé |
| Appui de fenêtre R+1 | [à relever] | — |

**Hypothèse** : la tolérance de contrôle n'est pas utile ici (aucune hauteur ne change) ; les repères servent à vérifier que l'IA n'a pas déformé le bâtiment.

**À conserver strictement** : point de vue, cadrage, horizon ; l'église et les deux maisons voisines, le lampadaire, le platane, le ciel tels qu'ils sont ; R+1, six fenêtres en façade (3 + 3) et la porte, toiture en tuiles canal, pente et génoise ; lumière et ombres.

### 4. Plan des passes
| N° | Zone | Changement | Source |
|---|---|---|---|
| 1 | Façade sur place | Enduit gris ciment → chaux talochée sable | Notice DP |
| 2 | Volets des 6 fenêtres | PVC blanc → bois peint vert sauge | Notice DP |

### 5. Prompt passe 1 (ChatGPT, zone sélectionnée avec l'outil Sélection)
```
Image 1 : photo du site (base, à conserver). Retouche documentaire pour une déclaration préalable.
Modifier uniquement l'enduit de la façade de la maison au centre (celle avec la porte bleue) :
enduit gris ciment → enduit à la chaux aérienne, finition talochée, teinte sable.
À conserver strictement : point de vue, cadrage, horizon ; l'église, les deux maisons voisines,
le lampadaire, le platane et le ciel exactement comme sur la photo ; deux niveaux, six fenêtres (3 + 3)
et la porte à leur place ; volets blancs inchangés ; toiture en tuiles canal, même pente, génoise intacte ;
même lumière, mêmes ombres. Même taille et même ratio. Aucun texte, aucun logo, aucun filigrane.
Ne rien changer d'autre.
```

Variante Nano Banana (si l'agence utilise Gemini) :
```
En utilisant l'image fournie, modifie uniquement l'enduit de la façade de la maison au centre, celle qui a
la porte bleue : enduit gris ciment → enduit à la chaux talochée, teinte sable. Les six fenêtres, les volets
blancs, la porte, la toiture en tuiles canal, l'église, les maisons voisines, le platane et le ciel restent
exactement identiques ; même lumière et même cadrage. Aucun texte ni logo dans l'image.
```

### 6. Contrôle passe 1 — écart détecté
| Niveaux | Baies | Toiture | Repères | Teinte | Hors zone | Texte | Décision |
|---|---|---|---|---|---|---|---|
| 2 ✔ | **7 au lieu de 6** ✘ | ✔ | ✔ | ✔ | Maison voisine de droite légèrement réchauffée ✘ | ✔ | Refaire |

Correction : la recomposition élimine la teinte de la maison voisine (hors masque). La baie ajoutée est dans la zone autorisée : nouvelle passe ciblée sur ce seul point :
```
Sur l'image fournie, la façade comporte une fenêtre de trop au rez-de-chaussée, à gauche de la porte.
Restituer exactement les fenêtres de la photo d'origine (Image 1) : trois au rez-de-chaussée, trois à l'étage.
Garder le nouvel enduit sable. Ne rien changer d'autre.
```
Contrôle passe 1 bis : 6 baies ✔, hors zone identique après recomposition ✔ → validée (1 échec sur ce point).

Passe 2 (volets) : réalisée de la même façon, validée au premier essai.

### 7. Planche A4
Titre « DP6 — Document graphique d'insertion » ; adresse [fictive] ; demandeur [nom] ; « Point de vue n° 1 reporté au plan de masse (DP2) » ; légende : enduit chaux talochée sable, volets bois peints vert sauge [référence à relever]. Mention :
> « Photomontage réalisé à partir de la photographie DP7 (prise le [date], point de vue reporté au plan de masse). Zones modifiées : enduit de la façade sur place, volets. Retouche de ces zones assistée par IA (ChatGPT Images 2.6), recomposée sur la photographie d'origine. Matériaux et teintes conformes à la notice. »

### 9. À relever / à vérifier
- Hauteur de l'appui de fenêtre R+1 ; référence de la teinte vert sauge.
- Hauteur de l'abri de jardin au regard du PLU (hors IA, à vérifier par l'architecte).

### 10. Suite
Contrôle final avec `controler-image-ia`, puis reste du dossier avec `declaration-prealable` (notice DP11 en abords MH).
