# Mentions légales obligatoires — devis et factures d'architecte (France)

Base légale : Code de commerce art. L441-9 et suivants, art. L441-10 et D441-5 (pénalités de retard), CGI art. 289 (facturation).

## Sur les devis ET les factures

- Date d'émission
- Numéro (chronologique, sans rupture pour les factures)
- Identité de l'émetteur (nom, adresse, SIRET, TVA intracommunautaire)
- Identité du client
- Description détaillée des prestations
- Quantité et prix unitaire HT
- Taux de TVA applicable (20% pour les prestations intellectuelles d'architecture)
- Montant total HT, montant de la TVA, montant TTC

## Sur les factures uniquement (en plus)

- Date de la prestation ou période concernée
- Date d'échéance de paiement
- Conditions d'escompte, ou la mention *"Pas d'escompte pour paiement anticipé."*
- Taux de pénalités de retard (minimum : taux BCE en vigueur × 3, ou taux contractuel)
- Indemnité forfaitaire pour frais de recouvrement : 40 €
- N° d'inscription à l'Ordre des architectes
- Mention de l'assurance décennale (compagnie + numéro de police)

Formule à reproduire : *"En cas de retard de paiement, des pénalités seront exigibles au taux de [X]%, ainsi qu'une indemnité forfaitaire de 40 € pour frais de recouvrement (art. L441-10 et D441-5 du Code de commerce)."*

## Sur les devis uniquement (en plus)

- Durée de validité du devis (par défaut : 3 mois)
- Espace signature client avec la mention *"Bon pour accord"*

## Numérotation

- Devis : `D-AAAA-NNN` (ex. D-2025-001)
- Factures : `F-AAAA-NNN` (ex. F-2025-001) — chronologique et **sans rupture**, c'est une obligation légale. Si l'utilisateur ne donne pas le numéro suivant, le déduire du contexte de la conversation ; en cas de doute, demander.

## Calcul de la TVA

- Taux standard : 20% (prestations intellectuelles)
- `TVA = Montant HT × 0.20`
- `TTC = HT × 1.20`
- Arrondir au centime d'euro (2 décimales) — le montant de TVA affiché doit correspondre exactement à `TTC − HT`.

## Style et mise en page (référence commune)

- Format A4, marges 2 cm haut/bas, 2,5 cm gauche/droite
- Police Arial, 10pt corps, 11pt titres de section
- En-tête émetteur, cartouche document (numéro + date), bloc client aligné à droite
- Tableau des prestations : en-têtes bleu clair (#D5E8F0)
- Récapitulatif HT/TVA/TTC aligné à droite en bas de tableau
- Pied de page : mentions légales condensées (SIRET, TVA intracom., N° Ordre, assurance), RIB/IBAN sur les factures

## Convention de nommage des fichiers

`[TYPE]-[NUMÉRO]-[NomClient].[ext]` — ex. `Devis-D-2025-001-Martin.docx`, `Facture-F-2025-003-Martin.docx`.
