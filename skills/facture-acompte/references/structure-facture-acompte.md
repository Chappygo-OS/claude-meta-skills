# Facture d'acompte — structure complète

## Informations spécifiques à collecter

- Référence du devis/contrat accepté (numéro et date) et montant total de la mission HT
- Pourcentage d'acompte ou montant fixe — **celui convenu avec le client** (aucun taux standard)
- Événement déclencheur (ex. « à la signature du contrat », « au démarrage de la phase ESQ »)
- Numéro de facture suivant dans la série de l'agence
- Date d'échéance de paiement
- RIB / IBAN de l'architecte

## Structure du document

### En-tête

```
FACTURE D'ACOMPTE N° [numéro]
Date : [JJ/MM/AAAA]
Référence devis/contrat : [n°] du [date]
Objet : [description de la mission]
Projet : [nom et adresse]
```

### Tableau de facturation

| Désignation | Montant HT |
|-------------|-----------|
| Acompte de [X] % sur mission de maîtrise d'œuvre — [objet] ([événement déclencheur]) | X XXX,XX € |
| Réf. devis/contrat [n°] du [date] — Montant total de la mission : XX XXX,XX € HT | |

Calcul : `Acompte HT = arrondi(Montant mission HT × % acompte, 2)` (ou le montant fixe convenu). Si le devis prévoit un acompte exprimé en TTC, le convertir : `HT = arrondi(TTC / (1 + taux), 2)` puis recalculer la TVA, et vérifier que le TTC obtenu correspond au devis (signaler tout écart d'un centime).

### Récapitulatif

```
                    Total HT :          X XXX,XX €
                    TVA [taux] % :        XXX,XX €
                    ═══════════════════════════════
                    Total TTC :         X XXX,XX €
```

Architecte en franchise en base : pas de ligne TVA, total = HT, mention *« TVA non applicable, art. 293 B du CGI »*.

### Conditions de règlement

```
Date d'échéance : [JJ/MM/AAAA]
Mode de règlement : [virement / autre]

IBAN : [à préciser]
BIC : [à préciser]
Titulaire : [à préciser]
```

Puis les mentions de paiement adaptées au client (`references/mentions-legales.md` § 3) : escompte, et pour un client professionnel uniquement, pénalités de retard + indemnité forfaitaire de 40 €.

### Mentions légales obligatoires

Voir `references/mentions-legales.md` (§§ 1, 3, 4). Points propres à l'acompte :
- Mention *« TVA non applicable, art. 293 B du CGI »* **uniquement si l'architecte émetteur** relève de la franchise en base — jamais en fonction du statut du client.
- Nouvelles mentions de la facturation électronique (SIREN client, adresse du projet, « Prestations de services », option débits le cas échéant) selon le calendrier du § 3.

### Pied de page

Mentions condensées : identité (avec « EI » le cas échéant), SIREN, TVA intracom., n° d'Ordre, assurance.

---

## Notes

- La facture d'acompte est une vraie facture (pas un simple appel de fonds) : toutes les mentions obligatoires, numéro pris dans la séquence continue.
- TVA au même taux que la prestation principale ; pour une prestation de services, elle est exigible à l'encaissement de l'acompte (sauf option pour les débits).
- Le montant HT de l'acompte sera déduit dans le récapitulatif cumulé des factures de situation et de solde : noter son numéro, sa date et son montant HT pour que le suivi reste traçable.
- Si l'acompte n'est finalement pas dû (mission annulée avant encaissement, erreur), la facture ne se supprime pas : émettre un **avoir**.
- **Marché public** : pas de facture d'acompte « à la signature ». Le versement initial est une **avance** (Code de la commande publique, art. R2191-3 et s. ; CCAG-MOE 2021 art. 11.1 ; CCAP du marché), demandée via Chorus Pro ; en marché public, le mot « acompte » désigne un paiement de prestations déjà exécutées (voir `/facture-situation`).
