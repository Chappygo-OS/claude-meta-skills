# Facture de situation (avancement) — structure complète

> Les chiffres ci-dessous forment un **exemple fictif** (le même que dans `/facture-acompte` et `/facture-solde`) destiné à montrer la mécanique de calcul. La répartition par phase de l'exemple n'est pas une référence : utiliser celle du contrat de l'utilisateur.

Exemple fictif utilisé : honoraires 15 000,00 € HT ; acompte F-2026-001 de 4 500,00 € HT déjà facturé ; répartition du contrat : ESQ 1 500 · APS 2 250 · APD 2 250 · PRO 3 000 · DCE 750 · ACT 750 · VISA 750 · DET 3 000 · AOR 750 (€ HT).

## En-tête

```
FACTURE DE SITUATION N° [numéro]
Situation n° [X]
Date : [JJ/MM/AAAA]
Période : [du JJ/MM au JJ/MM/AAAA]
Référence contrat/devis : [n°] du [date]
Objet : [mission]
Projet : [nom et adresse]
```

## 1. Tableau d'avancement

Cœur de la facture : il montre, par ligne, le montant acquis à la situation précédente, le montant acquis à ce jour, et la différence de la période.

**Mode par phase** (exemple : situation n° 1)

| Phase | Montant contractuel HT | % cumulé précédent | % cumulé à ce jour | Cumul précédent HT | Cumul à ce jour HT | Avancement de la période HT |
|-------|-----------------------|-------------------|-------------------|-------------------|-------------------|----------------------------|
| ESQ | 1 500,00 € | 0 % | 100 % | 0,00 € | 1 500,00 € | 1 500,00 € |
| APS | 2 250,00 € | 0 % | 100 % | 0,00 € | 2 250,00 € | 2 250,00 € |
| APD | 2 250,00 € | 0 % | 80 % | 0,00 € | 1 800,00 € | 1 800,00 € |
| PRO | 3 000,00 € | 0 % | 0 % | 0,00 € | 0,00 € | 0,00 € |
| … | … | … | … | … | … | … |
| **Total** | **15 000,00 €** | | | **0,00 €** | **5 550,00 €** | **5 550,00 €** |

**Mode forfait global**

| Désignation | Montant contractuel HT | % cumulé précédent | % cumulé à ce jour | Cumul à ce jour HT |
|-------------|-----------------------|-------------------|-------------------|-------------------|
| Mission de maîtrise d'œuvre | XX XXX,XX € | X % | X % | X XXX,XX € |

**Mode temps passé**

| Intervenant | Taux horaire HT (contrat) | Heures de la période | Montant période HT |
|-------------|--------------------------|---------------------|-------------------|
| Architecte | [à préciser] € | XX h | X XXX,XX € |
| [Collaborateur] | [à préciser] € | XX h | X XXX,XX € |
| | | **Total période** | **X XXX,XX € HT** |

Joindre en annexe le relevé détaillé des heures. Si le devis fixait un plafond d'heures, indiquer le cumul consommé / plafond.

## 2. Récapitulatif de facturation (cumulé)

Exemple fictif — situation n° 1 :

```
    Montant cumulé acquis HT à ce jour :             5 550,00 €

    À déduire — factures déjà émises (HT) :
      Acompte F-2026-001 du [date] :               - 4 500,00 €
                                                    ──────────────
    Total déjà facturé HT :                         - 4 500,00 €

    Montant net HT de la présente situation :         1 050,00 €
    TVA 20 % :                                          210,00 €
    ═══════════════════════════════════════════════════════════════
    MONTANT NET TTC À RÉGLER :                        1 260,00 €

    Reste à facturer sur la mission (HT) :            9 450,00 €   (15 000,00 − 5 550,00)
```

Exemple fictif — situation n° 2 (ESQ à ACT 100 %, VISA 50 %, DET 50 %) :

```
    Montant cumulé acquis HT à ce jour :            12 375,00 €
    À déduire :
      Acompte F-2026-001 :                         - 4 500,00 €
      Situation n° 1 F-2026-004 :                  - 1 050,00 €
    Total déjà facturé HT :                         - 5 550,00 €
    Montant net HT de la présente situation :         6 825,00 €
    TVA 20 % :                                        1 365,00 €
    MONTANT NET TTC À RÉGLER :                        8 190,00 €
```

Ce récapitulatif montre la traçabilité complète, avec la référence exacte de chaque facture précédente. Les déductions se font **en HT** ; la TVA est calculée sur le net HT de la situation. Architecte en franchise en base : pas de ligne TVA, mention art. 293 B.

## 3. Conditions de règlement

Date d'échéance, RIB, et mentions de paiement adaptées au client (escompte ; pénalités + indemnité de 40 € pour un client professionnel uniquement) — voir `references/mentions-legales.md` § 3. Client public : Chorus Pro, délai et intérêts moratoires du § 6.

## 4. Mentions légales

Voir `references/mentions-legales.md`.
