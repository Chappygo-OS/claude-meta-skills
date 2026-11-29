# Formats par plateforme

**À revérifier dans l'aide officielle de chaque plateforme le jour de la publication** (URL + date) : ces valeurs changent souvent. Relevé du 29/11/2026.

## Tableau

| Plateforme | Usage | Ratio | Taille courante (px) | Source et fiabilité |
|---|---|---|---|---|
| LinkedIn (page entreprise) | Post avec lien, image personnalisée | 1,91:1 | 1 200 × 627 | Aide officielle LinkedIn « Image specifications for your LinkedIn Pages » (linkedin.com/help/linkedin/answer/a563309, consultée le 29/11/2026) |
| LinkedIn | Image dans le fil, carré | 1:1 | 1 080 × 1 080 | Guides tiers (Sendible, 2026) — usage courant, non officiel |
| LinkedIn | Image dans le fil, portrait | 4:5 | 1 080 × 1 350 | Guides tiers — usage courant, non officiel |
| LinkedIn | Fichiers de page (logo, couverture) | — | PNG ou JPEG, 3 Mo max | Aide officielle LinkedIn (consultée le 29/11/2026) |
| Instagram | Fil, portrait | 4:5 | 1 080 × 1 350 | Guides tiers convergents (Microsoft Create, Figma, 2026) ; aide officielle non consultée — **à vérifier** |
| Instagram | Fil, carré | 1:1 | 1 080 × 1 080 | Idem |
| Instagram | Fil, paysage | 1,91:1 | 1 080 × 566 | Idem |
| Instagram | Story, Reel | 9:16 | 1 080 × 1 920 | Idem |
| Instagram | Portrait 3:4 | 3:4 | 1 080 × 1 440 | Guides tiers **contradictoires** (accepté dans l'application selon certains, recadré via les outils de planification selon d'autres) — éviter ou vérifier |
| Facebook | Fil | — | — | Non relevé — **à vérifier** dans l'aide Meta |

Formats hors de la plage acceptée : la plateforme recadre (guides tiers). Garder une **zone de sécurité** : rien d'important (statut, mention IA, bâtiment) près des bords.

## Capacités des outils (benchmark modèles, 29/11/2026)

| Outil | Ratios disponibles | Conséquence |
|---|---|---|
| Nano Banana 2.1 | 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, 1:4, 4:1, 1:8, 8:1 ; 1K, 2K, 4K | 4:5, 1:1, 9:16 et 16:9 directement ; 1,91:1 → générer en 2:1 ou 16:9 puis recadrer |
| GPT-Image-2.6 (API) | Largeur × hauteur libres, multiples de 16, ratios de 1:3 à 3:1, côté max 3 840 px | 1 080 × 1 350 n'est pas un multiple de 16 : générer 1 024 × 1 280 ou 2 048 × 2 560 (4:5), puis redimensionner |
| ChatGPT (application) | Formats proposés par l'interface : **à vérifier** | Demander le ratio dans le prompt et contrôler le fichier |
| ChatGPT Images 2.6 | Sortie GIF (2 à 16 images) annoncée | Animation courte : vérifier que le projet ne change pas d'une image à l'autre |

## Bonnes pratiques d'adaptation

1. **Photo réelle** : recadrer dans un logiciel classique ; l'IA seulement pour étendre un fond neutre (ciel, sol) sans toucher au bâti, et le signaler si l'extension change ce que montre la photo.
2. **Rendu** : régénérer au bon ratio à partir du rendu validé, avec la liste de conservation, plutôt que d'étirer.
3. **Carrousel** : même ratio pour toutes les images ; première image = statut lisible.
4. **Texte sur l'image** : 3 à 6 mots au plus, vérifiés mot à mot, ou ajoutés dans un outil de mise en page.
