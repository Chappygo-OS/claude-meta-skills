# Facture de solde — structure complète

## En-tête

```
FACTURE DE SOLDE N° [F-AAAA-NNN]
Date : [JJ/MM/AAAA]
Référence contrat/devis : [N°] du [date]
Objet : [mission]
Projet : [nom et adresse]
```

Mention visible : **FACTURE DE SOLDE — DERNIÈRE FACTURE DE LA MISSION**

## 1. Récapitulatif de la mission

| Phase / Prestation | Montant contractuel HT | Avancement final | Montant final HT |
|-------------------|----------------------|-----------------|------------------|
| ESQ — Esquisse | 1 500,00 € | 100% | 1 500,00 € |
| APS — Avant-Projet Sommaire | 2 250,00 € | 100% | 2 250,00 € |
| ... | ... | ... | ... |
| **Total mission** | **15 000,00 €** | **100%** | **15 000,00 €** |

## 2. Ajustements (si applicable)

Si les honoraires étaient basés sur un % du montant des travaux et que le montant définitif diffère du prévisionnel :

```
Montant prévisionnel des travaux (devis) :       150 000,00 € HT
Montant définitif des travaux (réception) :       162 000,00 € HT
Différence :                                     + 12 000,00 € HT

Honoraires prévisionnels (10%) :                   15 000,00 € HT
Honoraires définitifs (10%) :                      16 200,00 € HT
Ajustement :                                      + 1 200,00 € HT
```

Si des avenants ont été signés :

| Avenant | Objet | Montant HT |
|---------|-------|-----------|
| Avenant n°1 du [date] | Mission OPC complémentaire | 2 000,00 € |
| | **Total avenants** | **2 000,00 € HT** |

## 3. Historique de facturation

Tableau complet de toutes les factures émises sur cette mission :

| N° Facture | Date | Type | Montant HT | Montant TTC | Statut |
|-----------|------|------|-----------|------------|--------|
| F-2025-001 | 15/01/2025 | Acompte (30%) | 4 500,00 € | 5 400,00 € | Réglée |
| F-2025-003 | 15/03/2025 | Situation n°1 | 3 750,00 € | 4 500,00 € | Réglée |
| F-2025-006 | 15/06/2025 | Situation n°2 | 4 500,00 € | 5 400,00 € | Réglée |
| **Total déjà facturé** | | | **12 750,00 €** | **15 300,00 €** | |

## 4. Calcul du solde

```
    Montant total définitif de la mission HT :       16 200,00 €
    (dont ajustement sur montant travaux définitif : + 1 200,00 €)

    Total déjà facturé HT :                        - 12 750,00 €
                                                    ──────────────
    Solde restant dû HT :                             3 450,00 €
    TVA 20% :                                            690,00 €
    ═══════════════════════════════════════════════════════════════
    SOLDE NET TTC À RÉGLER :                           4 140,00 €
```

## 5. Conditions de règlement

Date d'échéance, RIB, mentions pénalités — identique aux autres factures, voir `references/mentions-legales.md`.

## 6. Mention de clôture

> *"La présente facture solde la totalité des honoraires dus au titre de la mission de maîtrise d'œuvre pour le projet [nom]. Aucune facture complémentaire ne sera émise au titre de cette mission, sauf avenant signé postérieurement."*

## 7. Mentions légales

Voir `references/mentions-legales.md`.
