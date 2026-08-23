# Suivi des Réserves / Levée — structure complète

## Informations à collecter

Informations projet communes plus :

- **Date de réception des travaux** (point de départ de la garantie de parfait achèvement)
- **Liste des réserves**, chacune avec :
  - Numéro de réserve
  - Date d'émission (date du PV ou du CR où elle a été constatée)
  - Lot concerné et entreprise
  - Localisation dans l'ouvrage (pièce, zone, élément)
  - Description détaillée
  - Gravité (Mineur / Majeur / Critique)
  - Délai de levée accordé
  - Statut actuel (En attente / En cours / Levée / Hors délai)
  - Date de levée effective (si applicable)
  - Observations sur la levée

## Format de sortie

**Format par défaut : .xlsx** — le suivi des réserves est un tableau vivant, mis à jour régulièrement. Le format tableur permet le filtrage, le tri et la mise à jour facile.

Si l'utilisateur demande un .docx ou .pdf, produire également, mais proposer l'xlsx en complément.

## Structure du tableur (.xlsx)

### Feuille 1 : "Suivi des réserves"

En-tête (ligne 1, fond bleu D5E8F0, texte gras) :

| Colonne | Contenu | Largeur approx. |
|---------|---------|-----------------|
| A | N° Réserve | 12 |
| B | Date d'émission | 14 |
| C | Document source | 18 |
| D | Lot | 8 |
| E | Entreprise | 22 |
| F | Localisation | 22 |
| G | Description | 40 |
| H | Gravité | 12 |
| I | Délai de levée | 14 |
| J | Statut | 14 |
| K | Date de levée | 14 |
| L | Observations | 30 |

#### Mise en forme conditionnelle

Code couleur sur la colonne Statut :
- **En attente** → fond jaune (FFEB3B)
- **En cours** → fond orange clair (FFB74D)
- **Levée** → fond vert clair (81C784)
- **Hors délai** → fond rouge clair (E57373)

Colonne Gravité :
- **Mineur** → texte vert
- **Majeur** → texte orange
- **Critique** → texte rouge, gras

### Feuille 2 : "Synthèse"

| Indicateur | Valeur |
|-----------|--------|
| Total réserves | =COUNTA(Feuille1!A2:A1000) |
| Réserves levées | =COUNTIF(Feuille1!J:J,"Levée") |
| Réserves en attente | =COUNTIF(Feuille1!J:J,"En attente") |
| Réserves en cours | =COUNTIF(Feuille1!J:J,"En cours") |
| Réserves hors délai | =COUNTIF(Feuille1!J:J,"Hors délai") |
| Taux de levée (%) | =Levées/Total×100 |
| Date de réception | [saisie manuelle] |
| Fin garantie parfait achèvement | =Date réception + 1 an |
| Jours restants GPA | =Fin GPA - AUJOURD'HUI |

### Feuille 3 : "Par lot"

| Lot | Entreprise | Total | Levées | En attente | En cours | Hors délai | Taux levée |
|-----|-----------|-------|--------|------------|----------|------------|------------|

## Structure du document (.docx / .pdf, si demandé en complément)

### 1. En-tête projet
Bloc d'identification standard.

### 2. Synthèse
Tableau récapitulatif (comme feuille 2 du xlsx).

### 3. Détail des réserves
Tableau complet (comme feuille 1 du xlsx).

### 4. Réserves par lot
Tableau récapitulatif par lot.

### Pied de page
Mention : *"État des réserves arrêté au [date]. Prochain contrôle de levée prévu le [date]."*

---

## Mise à jour

L'utilisateur revient régulièrement mettre à jour le suivi :
- "La réserve n°3 est levée" → mettre à jour le statut et la date
- "Ajoute une nouvelle réserve" → ajouter une ligne
- "Où en sont les réserves du lot peinture ?" → filtrer et résumer

Si le fichier xlsx existe déjà dans la conversation (uploadé par l'utilisateur), l'éditer directement plutôt que d'en créer un nouveau.
