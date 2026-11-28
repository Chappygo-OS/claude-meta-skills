# Compte Rendu de Réunion de Chantier (CR) — structure complète

## Informations à collecter

Informations projet communes (intitulé de l'opération, adresse du chantier, maître d'ouvrage, maître d'œuvre, le cas échéant OPC, bureau de contrôle, coordonnateur SPS, référence du permis ou de l'autorisation) plus :

- **Numéro de la réunion** (séquentiel : CR n°1, n°2…) — le demander, ne pas le deviner
- **Date de la réunion** (et heure)
- **Type de marché** : public (CCAG-Travaux 2021, si les pièces y renvoient) ou privé (NF P 03-001 si le marché y renvoie, sinon clauses du contrat) — sert uniquement à formuler la mention de clôture
- **Personnes présentes** (nom, fonction, entreprise / organisme)
- **Personnes absentes / excusées / convoquées pour la prochaine réunion**
- **Météo** (facultatif — utile surtout si intempéries ou travaux sensibles au temps)
- **Liste des lots et entreprises**, telle que fournie par l'utilisateur (la numérotation et l'intitulé des lots varient d'un marché à l'autre : ne jamais en imposer une ; entreprise générale possible)
- **Avancement par lot** (description, pourcentage seulement s'il est donné)
- **Points abordés / décisions prises**
- **Observations et non-conformités** constatées
- **Points en suspens du CR précédent** (si fourni)
- **Planning prévisionnel** (prochaines étapes, dates clés)
- **Références photos** (numéros ou descriptions — les photos ne sont pas intégrées au docx sauf demande)
- **Date et heure de la prochaine réunion**

Toute information non fournie → `[à préciser]` dans le document. Si l'utilisateur fournit des notes brutes ou un résumé oral, les restructurer dans le format ci-dessous.

## Structure du document

### Page de garde / En-tête

Bloc d'identification : intitulé de l'opération, adresse, maître d'ouvrage, maître d'œuvre, référence du document (`CR n°[X] du [JJ/MM/AAAA]`), numéro de page.

### 1. Informations générales

| Champ | Valeur |
|-------|--------|
| Opération | [Intitulé] |
| Adresse | [Adresse du chantier] |
| Maître d'ouvrage | [Nom] |
| Maître d'œuvre | [Nom] |
| Réunion | CR n°[X] — [JJ/MM/AAAA] à [HH:MM] |
| Météo | [Description ou « non relevée »] |
| Prochaine réunion | [Date et heure] |

### 2. Liste des présents / absents

| Nom | Fonction | Entreprise / Organisme | Présent / Absent / Excusé | Convoqué à la prochaine réunion |
|-----|----------|------------------------|---------------------------|---------------------------------|

Marquer les absents et excusés distinctement (une absence répétée d'une entreprise est un fait à tracer).

### 3. Avancement par lot

Un sous-titre par lot :

#### Lot [N° tel que dans le marché] — [Intitulé] : [Entreprise]

| Tâche / Ouvrage | Avancement | Observations |
|------------------|------------|--------------|

Inclure une appréciation générale (en avance / conforme / en retard) **uniquement** si un planning de référence existe ; sinon `[planning de référence à préciser]`.

### 4. Points abordés et décisions

Liste numérotée, chacune avec :
- **Sujet** : description courte
- **Discussion** : résumé des échanges
- **Décision** : ce qui a été arrêté (ou « sans décision — à reprendre »)
- **Responsable** : qui doit agir
- **Délai** : échéance

Une décision qui modifie le marché (prix, délai, prestations) doit être formalisée à part (ordre de service en marché public, avenant ou ordre écrit du maître d'ouvrage en marché privé) : le CR la trace, il ne la remplace pas — l'indiquer dans le point concerné.

### 5. Observations et non-conformités

| N° | Lot | Localisation | Description | Gravité | Action corrective | Responsable | Délai | Statut |
|----|-----|--------------|-------------|---------|-------------------|-------------|-------|--------|

- Numérotation : `OBS-[n° CR]-[n°]` (ex. `OBS-12-03`), reprise telle quelle dans `/suivi-reserves`.
- Gravité (classement interne, sans portée juridique, identique dans `/rapport-visite-chantier`, `/pv-reception` et `/suivi-reserves`) : Mineur / Majeur / Critique.
- Statut : Nouvelle / En cours / Soldée.
- Terminologie : avant la réception, parler d'« observations » ou de « non-conformités ». Le terme « réserves » est réservé à la réception (art. 1792-6 Code civil).

### 6. Planning prévisionnel

| Lot | Tâche prévue | Date prévue | Observations |
|-----|-------------|-------------|--------------|

### 7. Références photographiques

| N° Photo | Description | Lot concerné | Observation associée |
|----------|-------------|--------------|---------------------|

Mention : « Les photographies sont archivées séparément — réf. dossier photo du [date]. »

### 8. Diffusion

Liste des destinataires : maître d'ouvrage, entreprises présentes et absentes, bureau de contrôle et coordonnateur SPS s'ils interviennent, autres intervenants désignés par l'utilisateur.

#### Mention de clôture (à choisir à l'étape 1)

Aucun texte de loi ne fixe un délai général de contestation des comptes rendus de chantier. Le délai et la portée d'une telle mention dépendent des pièces du marché (CCAP, règlement de chantier, contrat de maîtrise d'œuvre). Proposer :

- **Si les pièces du marché prévoient un délai** : *« Sauf observation écrite adressée au maître d'œuvre dans un délai de [délai prévu au marché] à compter de sa réception, le présent compte rendu est réputé accepté par les destinataires. »*
- **Si rien n'est prévu** (formule prudente) : *« Les destinataires sont invités à faire part de leurs observations écrites éventuelles dans un délai de [à préciser] jours à compter de la réception du présent compte rendu. »*

Ne jamais écrire « fait foi » ou présenter le délai comme imposé par la loi.

---

## Exemple de prompt utilisateur et réponse attendue

**Utilisateur** : « Réunion de chantier n°7 ce matin pour la rénovation d'une maison individuelle. Présents : moi (architecte, MOE), le maître d'ouvrage, l'entreprise du lot maçonnerie. Le plaquiste était absent. Pluie. Maçonnerie : reprise en sous-œuvre terminée, ouverture du mur porteur en cours. Problème d'humidité constaté dans le vide sanitaire. Prochaine réunion même heure la semaine prochaine. »

**Claude** : demande en une seule question ce qui manque (intitulé et adresse de l'opération, noms, date exacte, marché public ou privé et délai de contestation éventuel), puis génère un CR avec les 8 sections, l'observation d'humidité enregistrée comme `OBS-07-01` (gravité et action corrective `[à préciser]` si non données), et la liste des champs restant `[à préciser]`. Aucun pourcentage d'avancement n'est inventé.
