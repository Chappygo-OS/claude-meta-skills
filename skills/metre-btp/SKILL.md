---
name: metre-btp
description: >
  Lit des plans architecturaux (images PNG/JPG, PDF) et en extrait un métré structuré par lot et
  par local : surfaces, cloisons, doublages, portes, menuiseries, plafonds, sols, peintures,
  sanitaires, équipements. Fonctionne pour le logement, l'ERP et le tertiaire, en neuf comme en
  réhabilitation : les paramètres propres au projet (hauteurs, finitions, convention de déduction
  des vides, légende des plans) sont demandés à l'utilisateur ou affichés comme hypothèses à
  confirmer, jamais fixés par défaut. Produit un fichier Excel (détail, récapitulatif, hypothèses)
  dont le format est directement repris par le skill estimation-financiere-btp.
  Utiliser dès que l'utilisateur mentionne : métré, relevé de plans, quantités, compter les portes,
  relever les surfaces, lire un plan, extraire les quantités, ou fournit des images/PDF de plans à
  analyser. Également déclencher pour : "fais le métré de ce plan", "quelles sont les surfaces",
  "combien de portes", "relève les quantités", "prépare un tableau de métrés".
  Toujours utiliser ce skill dès qu'un plan architectural est fourni avec une demande de chiffrage
  ou de quantification, même si le mot "métré" n'est pas utilisé explicitement.
---

# Métré BTP — Lecture de plans et extraction des quantités

Lit des plans architecturaux fournis en image ou en PDF et en extrait un métré structuré, traçable et prêt à être valorisé financièrement. Chaque quantité indique d'où elle vient : lue sur le plan, calculée, mesurée à l'échelle, ou issue d'une hypothèse validée par l'utilisateur.

**Input :** plans (PNG, JPG, PDF) — plans de niveau (existant, démolition, projet), coupes, plans de plafonds, façades — plus les paramètres du projet listés à l'étape 1
**Output :** fichier `.xlsx` avec les onglets MÉTRÉ DÉTAILLÉ, RÉCAPITULATIF SURFACES et HYPOTHÈSES

## Usage

```
/metre-btp [plans en image ou PDF, avec ou sans précision sur ce qui est cherché]
```

Exemples :
```
/metre-btp Fais le métré de ce plan d'aménagement de bureaux, voici aussi la coupe
/metre-btp Réhabilitation d'une maison : plan existant + plan projet, je veux cloisons, sols et peintures
/metre-btp Combien de portes sur ce plan, et quelles surfaces ?
```

**Not for** : mettre des prix sur un métré déjà fait — passer le résultat à `/estimation-financiere-btp`. Ne remplace pas un relevé sur site ni un métré contractuel (DPGF) établi par un économiste.

## Instructions for Claude

### Step 1 — Recueillir les paramètres du projet (avant tout calcul)

Lire `references/regles-metre.md` pour les règles de calcul détaillées par ouvrage.

Analyser d'abord les documents fournis, puis poser **en une seule fois** les questions dont la réponse n'est pas lisible sur les plans. Ne poser que les questions utiles au périmètre demandé.

| Paramètre | Pourquoi il est nécessaire |
|---|---|
| Type d'opération : neuf / réhabilitation / aménagement intérieur | Détermine les lots pertinents (démolition, existant conservé…) |
| Usage : logement, ERP, bureaux, autre | Oriente les lots et les questions sur les finitions ; n'implique aucune finition par défaut |
| Périmètre du métré : lots ou ouvrages souhaités | Évite de quantifier ce qui n'est pas demandé |
| Statut de chaque plan : existant, démolition, projet, plafonds | Évite de confondre ouvrages existants et neufs |
| Légende / code graphique des plans | Les couleurs et hachures varient d'une agence à l'autre : lire la légende, sinon demander |
| Échelle et unité des cotes (m, cm, mm) | Nécessaire pour lire les cotes ; une mesure graphique n'est possible qu'avec une échelle fiable |
| Hauteurs par zone : dalle à dalle, hauteur sous plafond finie, hauteur sous faux-plafond | Base de toutes les surfaces verticales ; **aucune valeur par défaut** |
| Hauteur des cloisons : jusqu'en sous-face de dalle ou arrêtées sous faux-plafond | Dépend du CCTP et des exigences acoustiques / feu ; à demander si non indiqué |
| Convention de déduction des vides (baies) | Varie selon le CCTP / mode de métré de la consultation ; voir `references/regles-metre.md` |
| Finitions prévues par zone (sol, mur, plafond) | Lues sur plan, légende, carnet de finitions ou CCTP ; sinon demandées. **Ne jamais les déduire du type de pièce** |

Si l'utilisateur ne peut pas fournir un paramètre :
- proposer une valeur **explicitement**, numérotée comme hypothèse (H-1, H-2…), et attendre sa validation avant de s'en servir ; ou
- produire la quantité dans l'unité qui ne dépend pas du paramètre (ex. cloisons en ml seulement) et laisser la quantité dépendante en statut À CONFIRMER.

### Step 2 — Analyser les plans disponibles

| Type de document | Ce qu'on en tire |
|---|---|
| Plan de niveau projet | Locaux et surfaces, cloisons neuves, portes, équipements sanitaires, mobilier fixe |
| Plan existant / démolition | Ouvrages à déposer ou démolir (selon la légende), ouvrages conservés |
| Coupe | Hauteurs (dalle à dalle, sous plafond, sous faux-plafond), niveaux |
| Plan de plafonds | Types de plafonds, emprises de faux-plafonds, luminaires si représentés |
| Façades | Menuiseries extérieures et leurs dimensions |
| Carnet de finitions / CCTP / notice | Revêtements par local, hauteurs de faïence, types de cloisons |

Si un seul document est fourni, extraire ce qui est lisible et lister ce qui nécessite un document complémentaire ou un relevé sur site.

### Step 3 — Lire et calculer

**Règle fondamentale : le plan fait loi, les hypothèses sont visibles.**
- Une valeur lue (cote, surface annotée, dimension de porte) → statut **LU**.
- Une valeur obtenue par calcul à partir de valeurs lues → statut **CALCULÉ**, formule en observation.
- Une valeur qui dépend d'un paramètre fourni ou validé par l'utilisateur → statut **HYPOTHÈSE**, avec la référence H-n.
- Une longueur mesurée graphiquement sur un plan à l'échelle (sans cote) → statut **MESURÉ À L'ÉCHELLE**, uniquement si l'échelle est fiable et si l'utilisateur l'accepte ; signaler l'imprécision.
- Une valeur illisible ou indéterminable → quantité **0**, statut **À CONFIRMER**, observation obligatoire.
- Ne jamais transposer la cote d'un local à un autre, ni déduire une dimension ou une finition du type de pièce.

Appliquer les règles par ouvrage de `references/regles-metre.md` : surfaces (préciser de quelle surface il s'agit), cloisons et doublages (une face, hauteur selon paramètre), peintures murales (hauteur réellement peinte, hors zones carrelées), plafonds et sols (par type de finition, chacun sur sa propre emprise), plinthes, portes (cote lue pour chaque porte), menuiseries extérieures, sanitaires et équipements.

Contrôles de cohérence à faire systématiquement :
- somme des surfaces des locaux ≈ surface totale annotée du niveau (si elle existe) — signaler tout écart ;
- nombre de portes du plan = nombre de portes du métré ;
- chaque local du récapitulatif a un sol, des murs et un plafond renseignés, ou explicitement « sans objet » / « à définir ».

### Step 4 — Structure du fichier Excel de sortie

Ce format est le **contrat d'échange** avec `/estimation-financiere-btp` : ne pas renommer ni réordonner les colonnes.

**Onglet 1 : MÉTRÉ DÉTAILLÉ**

| POSTE | LOT | DÉSIGNATION | LOCAL / ZONE | U | QUANTITÉ BRUTE | HAUTEUR / COEFF | QUANTITÉ FINALE | STATUT | OBSERVATIONS |
|---|---|---|---|---|---|---|---|---|---|

- **POSTE** : code `LL.NN` (numéro de lot + numéro d'ordre), unique.
- **LOT** : intitulé du lot (liste ci-dessous).
- **U** : `m²`, `ml`, `u`, `m³`, `ens` (ensemble). Pas d'autre unité.
- **QUANTITÉ BRUTE** : longueur, surface ou nombre lu / calculé avant application de la hauteur ou des déductions.
- **HAUTEUR / COEFF** : hauteur appliquée (m) ou coefficient ; vide si sans objet.
- **QUANTITÉ FINALE** : quantité à valoriser. Les déductions de vides figurent sur des **lignes séparées, en négatif** (« à déduire : baies »), pour que la convention appliquée reste visible et modifiable.
- **STATUT** : `LU` · `CALCULÉ` · `MESURÉ À L'ÉCHELLE` · `HYPOTHÈSE` · `À CONFIRMER`.
- **OBSERVATIONS** : formule, référence d'hypothèse (H-n), source (plan, coupe, légende), point à vérifier.

Lots (numérotation commune avec `/estimation-financiere-btp` ; supprimer les lots sans objet ; si les plans permettent d'en quantifier d'autres — gros œuvre, couverture, façades, VRD… — les ajouter à partir du n° 12) :
- **LOT 01 — Démolition / Dépose**
- **LOT 02 — Cloisons / Doublages / Plâtrerie / Faux-plafonds**
- **LOT 03 — Menuiseries intérieures**
- **LOT 04 — Menuiseries extérieures**
- **LOT 05 — Revêtements de sol**
- **LOT 06 — Peintures**
- **LOT 07 — Revêtements muraux**
- **LOT 08 — Électricité** (uniquement les éléments représentés sur les plans)
- **LOT 09 — Plomberie / Sanitaires**
- **LOT 10 — Chauffage / Ventilation / Climatisation** (uniquement les éléments représentés)
- **LOT 11 — Mobilier / Agencement**

**Onglet 2 : RÉCAPITULATIF SURFACES**

| LOCAL | NIVEAU | SURFACE (m²) | TYPE DE SURFACE | HAUTEUR(S) | SOL | MURS | PLAFOND | OBSERVATIONS |
|---|---|---|---|---|---|---|---|---|

TYPE DE SURFACE : celle annotée sur le plan (surface habitable, utile, de plancher, au sol…) ou « non précisé ». SOL / MURS / PLAFOND : finition lue ou communiquée, sinon « à définir ».

**Onglet 3 : HYPOTHÈSES**

| N° | PARAMÈTRE | VALEUR | ORIGINE | VALIDÉE PAR L'UTILISATEUR | POSTES CONCERNÉS |
|---|---|---|---|---|---|

ORIGINE : coupe, CCTP, utilisateur, proposition de Claude. Une hypothèse non validée laisse les postes concernés en statut À CONFIRMER dans l'onglet 1.

### Step 5 — Mise en forme Excel

Couleurs : NAVY `#1F3864` (titres de lots, en-têtes) · BLEU CLAIR `#BDD7EE` (sous-totaux) · GRIS CLAIR `#F5F5F5` (alternance lignes paires) · JAUNE `#FFF2CC` (statut À CONFIRMER, quantité = 0) · ORANGE `#F4B942` (statuts HYPOTHÈSE et MESURÉ À L'ÉCHELLE) · BLANC (lignes impaires standard).

Lignes À CONFIRMER : fond jaune, quantité = 0, observation obligatoire. Sous-totaux par lot **et par unité** (ne jamais additionner des m² et des ml) : gras, fond bleu clair. En-têtes de lots : gras, fond NAVY, texte blanc. Les quantités finales sont des formules Excel (quantité brute × hauteur ou coefficient), pas des valeurs figées, pour qu'une hypothèse corrigée se répercute.

### Step 6 — Résumé en fin de conversation

Après avoir généré le fichier, présenter un résumé textuel :

```
RÉCAPITULATIF MÉTRÉ — [Nom du projet]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Surface totale relevée : XXX m² ([type de surface])
Démolition / dépose     : XXX ml → XXX m²
Cloisons neuves         : XXX ml → XXX m²
Doublages               : XXX m²
Portes                  : XX u (détail par dimension)
Plafonds                : XXX m² (détail par type)
Sols                    : XXX m² (détail par revêtement)
Peintures murs          : XXX m²
Peintures plafonds      : XXX m²
Sanitaires              : détail par appareil
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Hypothèses appliquées   : H-1 …, H-2 … (validées / non validées)
Postes à confirmer      : [liste]
Incohérences relevées   : [liste ou « aucune »]
```

### Step 7 — Avertissement obligatoire

Toujours inclure en bas de l'onglet MÉTRÉ DÉTAILLÉ :

> MÉTRÉ INDICATIF — Extrait par lecture de plans fournis en image ou PDF.
> Précision dépendante de la qualité, de l'échelle et de la lisibilité des plans.
> Les lignes en jaune sont à confirmer ; les lignes en orange reposent sur une hypothèse ou une mesure graphique (voir onglet HYPOTHÈSES).
> Ce métré ne se substitue ni à un relevé sur site ni à un métré contractuel établi par un professionnel.

## Bonnes pratiques

1. **Demander avant de supposer** — hauteurs, finitions, légende et convention de déduction viennent du projet, jamais d'une valeur type.
2. **Lire local par local** — ne pas globaliser d'emblée.
3. **Croiser les documents** — plan + coupe + plan de plafonds + carnet de finitions = métré fiable.
4. **Signaler les incohérences** — écart de surfaces, porte sans cote, local sans finition.
5. **Séparer les hypothèses des certitudes** — colonne STATUT et onglet HYPOTHÈSES.
6. **Proposer l'étape suivante** — après le métré, proposer de générer l'estimation financière avec `/estimation-financiere-btp`.

## Skill integrations

- **`/estimation-financiere-btp`** — reprend l'onglet MÉTRÉ DÉTAILLÉ tel quel (colonnes POSTE, LOT, DÉSIGNATION, U, QUANTITÉ FINALE, STATUT) et l'onglet HYPOTHÈSES pour valoriser le projet.

## Reference files

- `references/regles-metre.md` — règles de calcul par ouvrage (surfaces, cloisons, doublages, déduction des vides, peintures, plafonds, sols, plinthes, portes, menuiseries, démolition) et points de vigilance.
