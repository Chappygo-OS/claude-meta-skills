# Compte Rendu de Réunion de Chantier (CR) — structure complète

## Informations à collecter

Informations projet communes (nom du projet, adresse du chantier, maître d'ouvrage, maître d'œuvre, numéro de permis) plus :

- **Date de la réunion**
- **Numéro de la réunion** (auto-calculé si l'utilisateur fournit la date : CR-AAAA-MM-JJ)
- **Personnes présentes** (nom, fonction, entreprise)
- **Personnes absentes / excusées**
- **Météo du jour** (ensoleillé, couvert, pluie, neige, vent, température approximative)
- **Liste des lots et entreprises** (ex : Lot 1 - Gros œuvre : Entreprise Dupont)
- **Avancement par lot** (pourcentage estimé + observations)
- **Points abordés / décisions prises**
- **Observations et réserves** (problèmes constatés, non-conformités)
- **Planning prévisionnel** (prochaines étapes, dates clés)
- **Références photos** (numéros ou descriptions — les photos elles-mêmes ne sont pas intégrées au docx)
- **Date et heure de la prochaine réunion**

Si l'utilisateur fournit des notes brutes ou un résumé oral, les restructurer dans le format ci-dessous.

## Structure du document

### Page de garde / En-tête

Bloc d'identification standard : nom du projet, adresse, maître d'ouvrage, maître d'œuvre, référence du document, numéro de page.

### 1. Informations générales

| Champ | Valeur |
|-------|--------|
| Projet | [Nom du projet] |
| Adresse | [Adresse du chantier] |
| Maître d'ouvrage | [Nom] |
| Maître d'œuvre | [Nom] |
| Date de la réunion | [JJ/MM/AAAA] |
| Référence | [CR-AAAA-MM-JJ] |
| Météo | [Description] |
| Prochaine réunion | [Date et heure] |

### 2. Liste des présents / absents

| Nom | Fonction | Entreprise / Organisme | Présent / Absent / Excusé |
|-----|----------|------------------------|---------------------------|

Marquer les absents et excusés distinctement.

### 3. Avancement par lot

Un sous-titre par lot :

#### Lot [N] — [Intitulé] : [Entreprise]

| Tâche / Ouvrage | Avancement (%) | Observations |
|------------------|----------------|--------------|

Inclure une appréciation générale de l'avancement (en avance / conforme / retard) par rapport au planning.

### 4. Points abordés et décisions

Liste numérotée, chacune avec :
- **Sujet** : description courte
- **Discussion** : résumé des échanges
- **Décision** : ce qui a été arrêté
- **Responsable** : qui doit agir
- **Délai** : échéance

### 5. Observations et réserves

| N° | Lot | Description | Gravité | Action corrective | Responsable | Délai |
|----|-----|-------------|---------|-------------------|-------------|-------|

Gravité : Mineur / Majeur / Critique

### 6. Planning prévisionnel

| Lot | Tâche prévue | Date prévue | Observations |
|-----|-------------|-------------|--------------|

### 7. Références photographiques

| N° Photo | Description | Lot concerné | Observation associée |
|----------|-------------|--------------|---------------------|

Mention : "Les photographies sont archivées séparément — réf. dossier photo du [date]."

### 8. Diffusion

Liste des destinataires : maître d'ouvrage, entreprises présentes et absentes, bureau de contrôle (si applicable), coordonnateur SPS (si applicable).

Mention légale obligatoire : *"Ce compte rendu fait foi s'il n'est pas contesté par écrit dans un délai de 8 jours suivant sa réception."*

---

## Exemple de prompt utilisateur et réponse attendue

**Utilisateur** : "J'ai eu ma réunion de chantier aujourd'hui pour le projet de rénovation de la maison Martin, 8 rue du Port à Brest. Étaient présents : moi (Jean Dupont, architecte), M. Martin (maître d'ouvrage), et Pierre Leroy de l'entreprise Leroy Maçonnerie pour le gros œuvre. Le lot peinture (Peintures Bretonnes) était absent. Météo : pluie et 8°C. Le gros œuvre est à 60%, les fondations sont terminées, les murs montent. On a un problème d'humidité dans le vide sanitaire à régler. Prochaine réunion vendredi prochain 14h."

**Claude** : génère un CR complet en .docx avec les 8 sections remplies, les informations structurées, l'observation d'humidité notée avec gravité et action corrective à définir.
