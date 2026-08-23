# Schéma du fichier de configuration (config.json)

Le script `scripts/generer_planning.py` lit un fichier JSON décrivant le projet,
le calendrier et les tâches, puis produit le `.xlsx`. Toutes les valeurs sont
posées en dur (aucune formule) — le fichier généré est directement valide, sans
recalcul.

## Structure

```json
{
  "projet": "Construction de 2 classes — école primaire de Sainte-Marie-Kerque",
  "sous_titre": "62370 Sainte-Marie-Kerque • MOE : Christine Bernard, architecte • Démarrage : 01/07/2026 • MAJ : à compléter",
  "demarrage": "2026-07-01",
  "n_semaines": 19,
  "conges": [6, 7],

  "taches": [
    {
      "n": 1,
      "lot": "Lot 1",
      "entreprise": "À désigner",
      "travaux": "Installation et repli de chantier",
      "duree": 1,
      "sem_debut": 1,
      "sem_fin": 19,
      "anteriorite": "-",
      "avancement": 0,
      "observations": "Présence pendant toute la durée"
    }
  ],

  "jalons": [
    { "libelle": "Démarrage du chantier", "semaine": 1,  "date": "2026-07-01", "type": "cle" },
    { "libelle": "Hors d'eau",            "semaine": 10, "date": "2026-09-04", "type": "cle" },
    { "libelle": "Congés bâtiment",       "semaine": 6,  "date": "2026-08-03", "type": "conges" },
    { "libelle": "Réception (AOR)",       "semaine": 19, "date": "2026-11-06", "type": "reception" }
  ]
}
```

## Champs

### Racine
- `projet` (str) : intitulé, repris dans le titre.
- `sous_titre` (str, optionnel) : ligne d'info (adresse, MOE, démarrage, MAJ).
- `demarrage` (str ISO `AAAA-MM-JJ`) : date de démarrage. **S1 = la semaine
  (lundi → dimanche) contenant cette date.**
- `n_semaines` (int) : nombre de colonnes-semaines du Gantt (S1…Sn).
- `conges` (liste d'int, optionnel) : numéros de semaines fermées (pause).
- `notice` (liste de str, optionnel) : remplace la notice par défaut. Chaque
  ligne est préfixée par un tag suivi de `|` : `H1|`, `H2|`, `•|`, `→|`, ou rien.

### Une tâche (`taches[]`)
- `n` (int) : numéro de ligne.
- `lot` (str) : `"Lot 1"`…`"Lot N"` (couleur auto par numéro), ou libellé
  spécial : `"Gen"`/`"Tous lots"` (gris) ou `"MOE"` (vert).
- `entreprise` (str) : nom, ou `"À désigner"` si DCE.
- `travaux` (str) : description de l'intervention.
- `duree` (int) : durée en **semaines de travail** (hors congés).
- `sem_debut`, `sem_fin` (int) : bornes en numéros de semaine (la barre Gantt
  occupe ces semaines ; les semaines de `conges` traversées restent en pause).
- `anteriorite` (str, optionnel) : tâche(s) antérieure(s), ex. `"T8"`.
- `avancement` (nombre 0–1, optionnel) : ex. `0.5` → affiché `50%`.
- `observations` (str, optionnel).
- `date_debut`, `date_fin` (str ISO, optionnel) : forcer des dates précises.
  Sinon : début = lundi de `sem_debut` (ou la date de démarrage si `sem_debut`=1),
  fin = vendredi de `sem_fin`.
- `legende` (str, optionnel) : étiquette de légende pour ce lot.

### Un jalon (`jalons[]`)
- `libelle` (str), `semaine` (int), `date` (str ISO, optionnel).
- `type` : `"cle"` (◆ rouge), `"reception"` (◆ vert), `"conges"` (◆ gris).

## Conseils de calage des semaines

- Poser les durées (semaines de travail) selon `references/sequencement-chantier.md`.
- Reporter ces durées sur le calendrier **en sautant les semaines de `conges`** :
  une tâche qui traverse les congés verra sa `sem_fin` décalée d'autant.
- Vérifier les antériorités : `sem_debut` d'une tâche ≥ `sem_fin` de sa tâche
  antérieure (sauf chevauchements voulus, ex. réseaux pendant cloisons).
