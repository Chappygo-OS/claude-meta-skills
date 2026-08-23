# Facture de situation (avancement) — structure complète

## En-tête

```
FACTURE DE SITUATION N° [F-AAAA-NNN]
Situation n° [X]
Date : [JJ/MM/AAAA]
Période : [du JJ/MM au JJ/MM/AAAA]
Référence contrat/devis : [N°] du [date]
Objet : [mission]
Projet : [nom et adresse]
```

## 1. Tableau d'avancement

C'est le cœur de la facture de situation : il montre l'avancement cumulé et le montant à facturer pour cette situation.

**Mode par phase**

| Phase | Désignation | Montant contractuel HT | % avancement cumulé | Montant cumulé HT | Déjà facturé HT | À facturer HT |
|-------|-------------|----------------------|--------------------|--------------------|-----------------|---------------|
| ESQ | Esquisse | 1 500,00 € | 100% | 1 500,00 € | 1 500,00 € | 0,00 € |
| APS | Avant-Projet Sommaire | 2 250,00 € | 100% | 2 250,00 € | 2 250,00 € | 0,00 € |
| APD | Avant-Projet Définitif | 2 250,00 € | 80% | 1 800,00 € | 0,00 € | 1 800,00 € |
| PRO | Projet | 3 000,00 € | 0% | 0,00 € | 0,00 € | 0,00 € |
| ... | ... | ... | ... | ... | ... | ... |
| | **TOTAUX** | **15 000,00 €** | | **5 550,00 €** | **3 750,00 €** | **1 800,00 €** |

**Mode forfait global**

| Désignation | Montant contractuel HT | % avancement | Montant cumulé HT | Déjà facturé HT | À facturer HT |
|-------------|----------------------|-------------|-------------------|-----------------|---------------|
| Mission de maîtrise d'œuvre | 15 000,00 € | 45% | 6 750,00 € | 4 500,00 € | 2 250,00 € |

**Mode temps passé**

| Intervenant | Taux horaire HT | Heures période | Montant période HT |
|-------------|-----------------|---------------|-------------------|
| Architecte DPLG | 95,00 € | 24 h | 2 280,00 € |
| Dessinateur | 55,00 € | 16 h | 880,00 € |
| | | **Total période** | **3 160,00 € HT** |

Joindre en annexe le relevé détaillé des heures si mode temps passé.

## 2. Récapitulatif de facturation

```
    Montant cumulé HT à ce jour :                    5 550,00 €

    Déductions :
      Acompte (F-2025-001 du 15/01/2025) :         - 4 500,00 € HT
      Situation n°1 (F-2025-002 du 15/02/2025) :         0,00 € HT
                                                    ──────────────────
    Montant net HT de la présente situation :         1 800,00 €
    TVA 20% :                                           360,00 €
    ═══════════════════════════════════════════════════════════════
    MONTANT NET TTC À RÉGLER :                        2 160,00 €
```

Ce récapitulatif est essentiel : il montre la traçabilité complète de la facturation, avec les références exactes des factures précédentes.

## 3. Conditions de règlement

Identiques à la facture d'acompte : date d'échéance, RIB, mentions pénalités — voir `references/mentions-legales.md`.

## 4. Mentions légales

Voir `references/mentions-legales.md`.
