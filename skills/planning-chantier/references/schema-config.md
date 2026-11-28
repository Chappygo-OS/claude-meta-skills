# Schéma du fichier de configuration (config.json)

Le script `scripts/generer_planning.py` lit un fichier JSON décrivant le projet,
le calendrier et les tâches, contrôle sa cohérence, puis produit le `.xlsx`.
Toutes les valeurs sont posées en dur (aucune formule) — le fichier généré est
directement valide, sans recalcul.

## Exemple (fictif — structure uniquement)

Les valeurs ci-dessous illustrent le format. Elles ne constituent ni des durées
ni un enchaînement de référence : chaque valeur réelle vient des pièces du
projet ou d'une hypothèse validée par l'utilisateur.

```json
{
  "projet": "[Intitulé de l'opération]",
  "sous_titre": "[Commune] • MOE : [nom] • Démarrage : [JJ/MM/AAAA] • MAJ : [JJ/MM/AAAA]",
  "demarrage": "2027-03-01",
  "n_semaines": 12,
  "conges": [8],

  "taches": [
    {
      "n": 1,
      "lot": "Gen",
      "entreprise": "Tous lots",
      "travaux": "Préparation, installation et repli de chantier",
      "duree": 11,
      "sem_debut": 1,
      "sem_fin": 12,
      "anteriorite": "-",
      "avancement": 0,
      "observations": "Présence pendant toute la durée"
    },
    {
      "n": 2,
      "lot": "Lot 01",
      "entreprise": "À désigner",
      "travaux": "[Travaux du lot 01 selon le marché]",
      "duree": 3,
      "sem_debut": 2,
      "sem_fin": 4,
      "anteriorite": "T1",
      "observations": "Durée = hypothèse à confirmer par l'entreprise"
    }
  ],

  "jalons": [
    { "libelle": "Démarrage du chantier", "semaine": 1,  "date": "2027-03-01", "type": "cle" },
    { "libelle": "Semaine fermée",        "semaine": 8,                        "type": "conges" },
    { "libelle": "OPR",                   "semaine": 12,                       "type": "reception" }
  ],

  "hypotheses": [
    "Durées estimées sans devis : à confirmer par les entreprises.",
    "Semaine S8 fermée : [motif à préciser]."
  ]
}
```

## Champs

### Racine
- `projet` (str) : intitulé, repris dans le titre.
- `sous_titre` (str, optionnel) : ligne d'info (commune, MOE, démarrage, date de mise à jour). Par défaut : « Démarrage : JJ/MM/AAAA ».
- `demarrage` (str ISO `AAAA-MM-JJ`, **obligatoire**) : date de démarrage. **S1 = la semaine calendaire (lundi → dimanche) contenant cette date** ; les jours ouvrés affichés vont du lundi au vendredi.
- `n_semaines` (int, **obligatoire**) : nombre de colonnes-semaines du Gantt (S1…Sn). Toute tâche ou tout jalon au-delà de Sn est refusé par le script.
- `conges` (liste d'int, optionnel) : numéros **relatifs** (S1…Sn) des semaines fermées (pause). Ce ne sont pas des numéros de semaine ISO : pour fermer la semaine ISO 33, calculer son rang relatif à partir de S1.
- `hypotheses` (liste de str, optionnel) : hypothèses propres au projet, affichées dans l'onglet « Notice & hypothèses ». Y consigner toute valeur non fournie par l'utilisateur (durées estimées, semaines fermées supposées, ordre des lots déduit).
- `notice` (liste de str, optionnel) : remplace entièrement la notice par défaut (y compris `hypotheses`). Chaque ligne est préfixée par un tag suivi de `|` : `H1|`, `H2|`, `•|`, `→|`, ou rien.

### Une tâche (`taches[]`)
- `n` (int) : numéro de ligne (référencé dans `anteriorite` sous la forme `T<n>`).
- `lot` (str) : `"Lot 01"`…`"Lot N"` — numérotation **du marché** (couleur auto par numéro), ou libellé spécial sans numéro : `"Gen"`/`"Tous lots"` (gris), `"MOE"`/`"OPR"`/`"Réception"` (vert).
- `entreprise` (str) : nom, ou `"À désigner"` (valeur par défaut) si les marchés ne sont pas signés.
- `travaux` (str) : description de l'intervention.
- `duree` (int, optionnel) : durée en **semaines de travail** (hors semaines fermées). Par défaut : nombre de semaines de `sem_debut` à `sem_fin`, semaines de `conges` exclues.
- `sem_debut`, `sem_fin` (int, **obligatoires**, 1 ≤ début ≤ fin ≤ `n_semaines`) : bornes de la barre Gantt ; les semaines de `conges` traversées restent grisées.
- `anteriorite` (str, optionnel) : tâche(s) antérieure(s), ex. `"T8"` ou `"T3, T5"`.
- `avancement` (nombre 0–1, optionnel) : ex. `0.5` → affiché `50%`.
- `observations` (str, optionnel).
- `date_debut`, `date_fin` (str ISO, optionnel) : forcer des dates précises. Sinon : début = lundi de `sem_debut` (ou la date de démarrage si `sem_debut` = 1), fin = vendredi de `sem_fin`.
- `legende` (str, optionnel) : étiquette de légende pour ce lot.

### Un jalon (`jalons[]`)
- `libelle` (str), `semaine` (int, 1…`n_semaines`), `date` (str ISO, optionnel — laissée vide si non fournie).
- `type` : `"cle"` (◆ rouge), `"reception"` (◆ vert, OPR / réception), `"conges"` (◆ gris).

## Contrôles effectués par le script

Le script s'arrête (code 2) avec un message explicite si : un champ obligatoire manque, la date de démarrage n'est pas au format ISO, une tâche ou un jalon sort de S1…Sn, `sem_debut` > `sem_fin`, ou `avancement` n'est pas entre 0 et 1. Corriger le `config.json` puis relancer.

## Conseils de calage des semaines

- Poser les durées (semaines de travail) à partir des pièces du projet ; à défaut, des repères de `references/sequencement-chantier.md`, en les consignant dans `hypotheses`.
- Reporter ces durées sur le calendrier **en sautant les semaines de `conges`** : une tâche qui traverse une semaine fermée voit sa `sem_fin` décalée d'autant.
- Vérifier les antériorités : `sem_debut` d'une tâche ≥ `sem_fin` de sa tâche antérieure (sauf chevauchements voulus, ex. réseaux pendant cloisons).
