---
name: metre-btp
description: >
  Lit des plans architecturaux (images PNG/JPG, PDF) et en extrait un métré complet structuré
  par poste : surfaces, cloisons, portes, plafonds, sols, sanitaires, équipements, menuiseries.
  Produit un fichier Excel professionnel prêt à être valorisé (compatible avec le skill
  estimation-financiere-btp). Utiliser dès que l'utilisateur mentionne : métré, relevé de plans,
  quantités, compter les portes, relever les surfaces, métrés à partir des plans, lire un plan,
  extraire les quantités, ou fournit des images/PDF de plans architecturaux à analyser.
  Également déclencher pour : "fais le métré de ce plan", "quelles sont les surfaces",
  "combien de portes", "relève les quantités", "prépare un tableau de métrés".
  Toujours utiliser ce skill dès qu'un plan architectural est fourni avec une demande de chiffrage
  ou de quantification, même si le mot "métré" n'est pas utilisé explicitement.
---

# Métré BTP — Lecture de Plans et Extraction des Quantités

Lit des plans architecturaux fournis en image et en extrait un métré complet, structuré et prêt à être valorisé financièrement.

**Input :** images de plans (PNG, JPG, PDF) — plan d'aménagement, coupe, plan de démolition
**Output :** fichier `.xlsx` avec onglet MÉTRÉ DÉTAILLÉ + onglet RÉCAPITULATIF

## Usage

```
/metre-btp [plans en image ou PDF, avec ou sans précision sur ce qui est cherché]
```

Examples:
```
/metre-btp Fais le métré de ce plan d'aménagement, voici aussi la coupe
/metre-btp Combien de portes sur ce plan, et quelles surfaces ?
```

**Not for**: mettre des prix sur un métré déjà fait — passer le résultat à `/estimation-financiere-btp` pour ça.

## Instructions for Claude

### Step 1 — Analyser les plans disponibles

Identifier quels plans sont fournis et ce qu'on peut en extraire :

| Type de plan | Ce qu'on en tire |
|---|---|
| Plan d'aménagement (vue de dessus) | Surfaces, cloisons, portes, mobilier, sanitaires |
| Coupe (vue latérale) | Hauteurs (HSP, dalle à dalle), niveaux |
| Plan de démolition / faux-plafond | Cloisons à démolir (traits jaunes/rouges), nouveaux plafonds |
| Plan de façade | Menuiseries extérieures, fenêtres, portes-fenêtres |

Si un seul plan est fourni, extraire le maximum possible et mentionner ce qui nécessite un plan complémentaire ou une vérification sur site.

### Step 2 — Règles de lecture des plans

**Règle fondamentale : LE PLAN FAIT LOI**
- Toute valeur non lisible sur le plan → quantité = **0** + mention "à confirmer sur site"
- Ne jamais estimer ou inventer une cote non annotée
- Les m² sont généralement notés en bleu ou en rouge sur le plan

**Surfaces (m²)**
- Lire chaque surface annotée local par local
- Vérifier la cohérence : somme des locaux ≈ surface totale du niveau
- Distinguer les catégories : A (Bureaux, salle d'attente, réunion, pause), B (Couloirs, circulations, locaux techniques, SAS), C (Sanitaires, zones humides)

**Cloisons (ml et m²)**
- **Cloisons à démolir** : repérées par traits jaunes ou rouges sur le plan de démolition
- **Cloisons neuves** : repérées sur le plan d'aménagement
- Unité finale : **m²** = ml × hauteur dalle à dalle
- Hauteur par défaut : **2.40m** (dalle à dalle) sauf indication contraire sur la coupe
- Ne pas utiliser la HSP finie (ex. 2.35m) pour les cloisons — elles montent jusqu'à la dalle

**Hauteurs de référence**
- Cloisons et doublages : hauteur dalle à dalle (lire sur la coupe)
- Peintures murs : hauteur dalle à dalle × périmètre
- Peintures plafonds : surface au sol du local (HSP finie non requise)
- Si aucune coupe disponible : utiliser 2.40m par défaut, mentionner l'hypothèse

**Portes (unités)**
- Lire la cote annotée pour CHAQUE porte individuellement
- Formats courants : PP 73×204, PP 83×204, PP 93×204, PF (porte-fenêtre)
- Ne pas supposer : les sanitaires peuvent avoir des portes 93cm (pas 73cm)
- Ne pas globaliser — noter la cote exacte lue sur le plan pour chaque porte
- Si la cote n'est pas lisible : noter "dim. à confirmer"

**Fenêtres et menuiseries extérieures**
- Compter depuis le plan ET croiser avec la coupe/façade si disponible
- Noter dimensions si annotées, sinon "à confirmer"

**Plafonds**
- Distinguer les types de traitement selon les locaux : bureaux/zones représentatives → faux-plafond dalles minérales ; couloirs/locaux techniques → plafond placo ou peinture directe ; sanitaires → plafond hydrofuge
- Surface plafond = surface sol du local (même emprise)

**Sol**
- Surface sol = somme de TOUS les plafonds (même emprise)
- Distinguer les zones selon le revêtement prévu : bureaux/circulations → LVT ou moquette ; sanitaires/zones humides → carrelage ; cuisine/salle de pause → LVT ou carrelage

**Plans de travail et mobilier**
- Lire local par local — ne pas globaliser
- Ne pas confondre banquette salle d'attente (mobilier patient) et plan de travail bureau
- Unité : ml (mètres linéaires)

**Sanitaires et équipements**
- WC, lavabos, douches : compter unité par unité
- Robinetterie : compter séparément si annotée

**Doublage ITI (isolation thermique intérieure)**
- Estimer depuis le périmètre extérieur du bâtiment (murs contre l'extérieur)
- Si non lisible : noter "périmètre à confirmer sur site"

### Step 3 — Structure du fichier Excel de sortie

**Onglet 1 : MÉTRÉ DÉTAILLÉ**

| POSTE | DÉSIGNATION | LOCAL / ZONE | U | QUANTITÉ BRUTE | HAUTEUR / COEFF | QUANTITÉ FINALE | OBSERVATIONS |
|---|---|---|---|---|---|---|---|

Organisation par lots :
- **LOT 01 — Démolition** : cloisons à déposer, dépose équipements
- **LOT 02 — Cloisons / Plâtrerie** : cloisons neuves, doublages, faux-plafonds
- **LOT 03 — Menuiseries intérieures** : portes, cloisons vitrées
- **LOT 04 — Menuiseries extérieures** : fenêtres, portes-fenêtres
- **LOT 05 — Revêtements de sol** : par type et par zone
- **LOT 06 — Peintures** : murs + plafonds, par catégorie de local
- **LOT 07 — Revêtements muraux** : faïence, enduit décoratif
- **LOT 08 — Électricité** : prises, interrupteurs, spots (si repérés sur plan)
- **LOT 09 — Plomberie / Sanitaires** : WC, lavabos, raccordements
- **LOT 10 — Climatisation / VMC** : unités intérieures, groupes extérieurs
- **LOT 11 — Mobilier / Agencement** : plans de travail, rangements, mobilier cuisine

**Onglet 2 : RÉCAPITULATIF SURFACES**

| LOCAL | SURFACE (m²) | CATÉGORIE | PLAFOND | SOL | OBSERVATIONS |
|---|---|---|---|---|---|

### Step 4 — Mise en forme Excel

Couleurs : NAVY `#1F3864` (titres de lots, en-têtes) · BLEU CLAIR `#BDD7EE` (sous-totaux) · GRIS CLAIR `#F5F5F5` (alternance lignes paires) · JAUNE `#FFF2CC` (valeurs "à confirmer sur site", quantité = 0) · ORANGE `#F4B942` (valeurs estimées, non lues directement sur le plan) · BLANC (lignes impaires standard).

Lignes "à confirmer" : fond jaune, quantité = 0, observation obligatoire. Sous-totaux par lot : gras, fond bleu clair. En-têtes de lots : gras, fond NAVY, texte blanc.

### Step 5 — Résumé en fin de conversation

Après avoir généré le fichier, présenter un résumé textuel :

```
RÉCAPITULATIF MÉTRÉ — [Nom du projet]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Surface totale relevée : XXX m²
Cloisons à démolir    : XXX ml → XXX m²
Cloisons neuves       : XXX ml → XXX m²
Portes                : XX u (détail par dim.)
Faux-plafonds         : XXX m²
Sol                   : XXX m²
Peintures murs        : XXX m²
Peintures plafonds    : XXX m²
Sanitaires            : X WC + X lavabos
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Postes à confirmer sur site : [liste]
```

### Step 6 — Avertissement obligatoire

Toujours inclure en bas du fichier :

> ⚠️ MÉTRÉ INDICATIF — Extrait par lecture de plans fournis en image.
> Précision dépendante de la qualité et lisibilité des plans.
> Les valeurs en jaune sont à confirmer par relevé sur site.
> Ce métré ne se substitue pas à un relevé contradictoire réalisé par un professionnel.

## Bonnes pratiques

1. **Toujours lire local par local** — ne jamais globaliser d'emblée
2. **Croiser les plans disponibles** — un plan d'aménagement + une coupe = métré fiable
3. **Signaler les incohérences** — si la somme des locaux ne correspond pas à la surface totale
4. **Séparer les hypothèses des certitudes** — couleurs différentes dans le tableau
5. **Proposer l'étape suivante** — après le métré, proposer de générer l'estimation financière avec `/estimation-financiere-btp`

## Skill integrations

- **`/estimation-financiere-btp`** — le métré produit ici est directement l'input attendu pour chiffrer le projet.

## Reference files

None — this skill is self-contained in this file.
