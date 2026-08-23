---
name: estimation-financiere-btp
description: >
  Génère des estimations financières détaillées pour des projets de construction ou rénovation BTP
  à partir d'un métré (quantités par poste). Produit un fichier Excel professionnel avec deux onglets :
  ESTIMATION DÉTAILLÉE (ligne par ligne avec fourchette min/moy/max, prix unitaires sourcés Batiprix)
  et SYNTHÈSE PAR LOT (totaux par lot avec pourcentages).
  Utiliser dès que l'utilisateur mentionne : estimation financière, chiffrage, budget travaux,
  prix unitaires BTP, fourchette de coûts, enveloppe budgétaire, estimation Batiprix, coût prévisionnel,
  ou fournit un métré avec des quantités à valoriser. Également déclencher si l'utilisateur demande
  à "valoriser un métré", "chiffrer des quantités", ou "mettre des prix sur un tableau de métrés".
  Toujours utiliser ce skill pour tout projet BTP nécessitant une estimation financière structurée,
  même si l'utilisateur ne mentionne pas explicitement "estimation" ou "Batiprix".
---

# Estimation Financière BTP

Génère un fichier Excel d'estimation financière professionnelle pour tout projet BTP (rénovation, construction neuve, aménagement intérieur, tertiaire, médical, commercial, etc.) à partir des quantités métrées par poste.

**Output :** fichier `.xlsx` avec 2 onglets — ESTIMATION DÉTAILLÉE + SYNTHÈSE PAR LOT

## Usage

```
/estimation-financiere-btp [métré / quantités par poste, ou le fichier produit par /metre-btp]
```

Examples:
```
/estimation-financiere-btp Voici le métré : 45m² cloisons neuves, 8 portes 83cm, 120m² sol LVT...
/estimation-financiere-btp Chiffre ce tableau de métrés pour un bureau à Lyon
```

**Not for**: produire le métré lui-même à partir de plans — passer par `/metre-btp` d'abord si les quantités ne sont pas encore connues.

## Instructions for Claude

### Step 1 — Collecter les informations

Avant de générer, s'assurer d'avoir :

1. **Les quantités par poste** (métrés) — soit fournis par l'utilisateur, soit lus sur des plans
2. **Le type de projet** — rénovation / neuf / aménagement intérieur / tertiaire / autre
3. **La localisation** — France (région si possible : IDF +10-15%, province standard)
4. **L'année de référence** — utiliser l'année en cours pour les prix

Si les quantités ne sont pas disponibles, demander à l'utilisateur de les fournir ou proposer de les estimer à partir des plans si des images sont disponibles (voir `/metre-btp`).

### Step 2 — Structure du fichier Excel

**Onglet 1 : ESTIMATION DÉTAILLÉE**

| DÉSIGNATION | U | QTÉ | PU min (€) | PU moy (€) | PU max (€) | TOTAL moy HT | SOURCE PRIX |
|---|---|---|---|---|---|---|---|

Règles de structure :
- Organiser par lots numérotés (01, 02, 03...)
- Chaque lot commence par une ligne de titre (fond NAVY, texte blanc)
- Alterner fond gris clair / blanc pour les lignes de détail
- Ligne de sous-total par lot (fond bleu clair, gras)
- Ligne TOTAL HT, TVA, TOTAL TTC en bas (fond NAVY, texte blanc)

**Onglet 2 : SYNTHÈSE PAR LOT**

| LOT | MONTANT MIN HT | MONTANT MOYEN HT | MONTANT MAX HT | % DU TOTAL |
|---|---|---|---|---|

### Step 3 — Prix unitaires de référence (marché France)

Read `references/prix-unitaires.md` for the full pricing tables by lot (gros œuvre/démolition, cloisons/plâtrerie, menuiseries intérieures, revêtements de sol, peintures, revêtements muraux, électricité, plomberie/sanitaires, climatisation/VMC, mobilier/agencement). Update these figures periodically — they're a snapshot, not a live feed.

### Step 4 — Règles de calcul

**Hauteurs de référence**
- Cloisons : hauteur dalle à dalle (ex. 2.40m), PAS la HSP finie
- Peintures murs : périmètre × hauteur dalle à dalle
- Peintures plafonds : surface au sol du local

**TVA applicable**
- Travaux neuf : 20%
- Rénovation logement > 2 ans : 10% (artisan RGE)
- Tertiaire / ERP : 20% par défaut

**Ajustements géographiques**
- Île-de-France : +10 à +15% sur tous les prix
- Grandes métropoles (Lyon, Bordeaux, Nantes) : +5%
- Province standard : prix de base

**Ce qui N'EST PAS inclus** (à mentionner en avertissement) : honoraires MOE/maîtrise d'œuvre, études techniques (bureau d'études, thermique, acoustique), installations de chantier et frais généraux entreprise, déménagement/déplacement du mobilier, signalétique, contrôles techniques obligatoires.

### Step 5 — Mise en forme Excel

Couleurs : NAVY `#1F3864` (en-têtes, titres de lots, lignes totaux) · BLEU CLAIR `#BDD7EE` (sous-totaux) · GRIS CLAIR `#F5F5F5` (alternance) · JAUNE `#FFF2CC` ("à confirmer sur site") · BLANC (lignes impaires).

Styles : titres de lots en gras blanc sur NAVY ; sous-totaux gras sur bleu clair ; TOTAL HT/TVA/TOTAL TTC gras sur NAVY ; colonnes PU min/max en italique gris ; colonne TOTAL moy HT gras et mise en évidence.

Largeurs recommandées : DÉSIGNATION 40-50 caractères, U 6, QTÉ 8, PU min/moy/max 12 chacun, TOTAL moy HT 16, SOURCE PRIX 35.

### Step 6 — Avertissement obligatoire

Toujours inclure en bas du fichier :

> ⚠️ ESTIMATION INDICATIVE — Fourchette de marché France [année] — Prix HT fourniture + pose.
> À valider par consultation d'au moins 3 entreprises par lot.
> Ne comprend pas : honoraires MOE, études, installations chantier, déménagement, signalétique.
> Sources : Batiprix [année], prix de marché (Travaux.com, prix-travaux-m2.com).

## Valeurs inconnues

Si une quantité ou un prix ne peut pas être déterminé : quantité = **0**, fond jaune, mention "à confirmer sur site". Ne jamais inventer une quantité non fournie.

## Skill integrations

- **`/metre-btp`** — produit le métré que ce skill valorise ; enchaîner naturellement l'un après l'autre.

## Reference files

- `references/prix-unitaires.md` — tables de prix unitaires par lot (marché France), avec fourchettes min/moy/max et sources.
