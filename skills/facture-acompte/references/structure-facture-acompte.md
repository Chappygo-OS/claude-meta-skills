# Facture d'acompte — structure complète

## Informations spécifiques à collecter

- Référence du devis accepté (numéro et date)
- Pourcentage d'acompte (ou montant fixe)
- Événement déclencheur (ex. "à la signature du contrat", "au démarrage de la phase ESQ")
- Date d'échéance de paiement
- RIB / IBAN de l'architecte

## Structure du document

### En-tête

```
FACTURE D'ACOMPTE N° [F-AAAA-NNN]
Date : [JJ/MM/AAAA]
Référence devis : [D-AAAA-NNN] du [date]
Objet : [description de la mission]
Projet : [nom et adresse]
```

### Tableau de facturation

| Désignation | Montant HT |
|-------------|-----------|
| Acompte de XX% sur mission de maîtrise d'œuvre — [objet] | X XXX,XX € |
| Réf. devis [N°] du [date] — Montant total mission : XX XXX,XX € HT | |

### Récapitulatif

```
                    Total HT :          X XXX,XX €
                    TVA 20% :             XXX,XX €
                    ═══════════════════════════════
                    Total TTC :         X XXX,XX €
```

### Conditions de règlement

```
Date d'échéance : [JJ/MM/AAAA]
Mode de règlement : virement bancaire

IBAN : [XXXX XXXX XXXX XXXX XXXX XXX]
BIC : [XXXXXXXX]
Banque : [Nom de la banque]
Titulaire : [Nom]
```

### Mentions légales obligatoires

Voir `references/mentions-legales.md`. En plus :
- *"TVA non applicable, art. 293 B du CGI"* — UNIQUEMENT si le client est micro-entrepreneur ; ne pas l'inclure par défaut (l'architecte est généralement assujetti à la TVA à 20%).

### Pied de page

Informations légales condensées : SIRET, TVA intracom., N° Ordre, assurance.

---

## Notes

- La facture d'acompte est une vraie facture (pas un simple appel de fonds) — elle doit comporter toutes les mentions légales obligatoires.
- L'acompte est soumis à TVA au même taux que la prestation principale (20%).
- Le montant de l'acompte sera déduit sur les factures de situation ou de solde ultérieures — le signaler clairement pour que le suivi reste traçable.
