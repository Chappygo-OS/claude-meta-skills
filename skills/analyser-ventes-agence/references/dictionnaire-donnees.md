# Dictionnaire de données — une ligne par demande

Gabarit à proposer quand l'agence n'a pas de suivi structuré, et grille de normalisation pour un export existant. Les champs marqués * sont le minimum pour une première analyse.

| Champ | Valeurs | Moment de saisie | Remarque |
|---|---|---|---|
| Identifiant* | D-AAAA-nnn | Réception | Pas de nom de client dans l'identifiant |
| Date de la demande* | JJ/MM/AAAA | Réception | |
| Date de première réponse | JJ/MM/AAAA | Première réponse | Pour le délai de premier contact |
| Source* | Prescripteur (famille + structure), site, plateforme (nom), bouche-à-oreille, ancien client, réseau social, marché public, inconnue | Réception — demander « comment nous avez-vous connus ? » | « Inconnue » plutôt qu'une supposition |
| Type de client* | Particulier / Professionnel privé / Acheteur public | Réception | Les règles changent (consommation, B2B, commande publique) |
| Type de projet* | Construction neuve, extension, rénovation, aménagement intérieur, changement de destination, autre | Qualification | |
| Nature (Maister) | Brains / Grey Hair / Procedure | Qualification | Jugement de l'agence, noté comme tel |
| Travaux estimés HT | montant | Rendez-vous ou proposition | Estimation du client ou de l'agence : préciser |
| Qualifiée ? | Oui / Non (motif) / En cours | Qualification | |
| Date du rendez-vous tenu | JJ/MM/AAAA | Après le rendez-vous | |
| Date d'envoi de la proposition | JJ/MM/AAAA | Envoi | |
| Mission proposée | Phases (ex. ESQ-APS-APD-PC-PRO-DCE-ACT-VISA-DET-AOR), ou « permis seul », « conseil » | Envoi | |
| Mode d'honoraires | Pourcentage / Forfait / Temps passé | Envoi | |
| Honoraires proposés HT | montant | Envoi | Interne |
| Remise accordée | Oui (avec / sans réduction de mission) / Non | Négociation | |
| Issue* | Signée / Perdue / Abandon client / Sans réponse / Refus agence / En cours | Clôture | |
| Date de décision | JJ/MM/AAAA | Clôture | |
| Honoraires signés HT | montant | Signature | |
| Motif de perte | P0–P7 (`cadre.md`, section 4) | Clôture | |
| Motif vérifié ? | Déclaré / Vérifié par entretien | Après entretien | |
| Concurrent retenu (type) | Confrère, dessinateur, constructeur, entreprise, aucun, inconnu | Clôture | Le type, pas de nom ni de jugement |

Règles de normalisation à annoncer dans le livrable :
- Doublons (même client, même projet) fusionnés, en gardant la date la plus ancienne.
- Valeurs libres regroupées dans les catégories ci-dessus ; les regroupements sont listés.
- Aucune valeur manquante remplacée par déduction.

Données personnelles : le fichier des demandes est un fichier de prospects et clients. Limiter aux données utiles, sécuriser l'accès, fixer une durée de conservation (le référentiel CNIL « gestion des activités commerciales » de 2021 propose trois ans après le dernier contact émanant d'un prospect ; non contraignant, à justifier si l'agence s'en écarte). Pour l'analyse, travailler sur une version anonymisée.
