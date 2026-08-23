# Devis (proposition d'honoraires) — structure complète

## Informations spécifiques à collecter

En plus des informations communes (émetteur, client, mission) :
- **Objet du devis** (description de la mission proposée)
- **Mode de facturation** (forfait / par phase / temps passé / combiné)
- **Détail des prestations** avec prix unitaire
- **Montant estimé des travaux** (si honoraires calculés en % des travaux)
- **Taux d'honoraires** (si applicable, ex. 10% du montant des travaux)
- **Durée de validité du devis** (par défaut : 3 mois)
- **Conditions de paiement proposées** (échéancier type)
- **Missions optionnelles** (prestations complémentaires proposées mais non incluses dans le prix de base)

## Structure du document

### En-tête

```
DEVIS N° [D-AAAA-NNN]
Date : [JJ/MM/AAAA]
Validité : [durée, ex. 3 mois]
Objet : [description courte de la mission]
Projet : [nom et adresse du projet]
```

### 1. Objet de la mission

Paragraphe décrivant la nature et le périmètre de la mission proposée : type de projet (construction neuve, réhabilitation, extension...), surface approximative, nature de la mission (complète, partielle, complémentaire).

### 2. Détail des prestations

**Mode forfait global**

| Désignation | Montant HT |
|-------------|-----------|
| Mission complète de maîtrise d'œuvre pour [objet] | XX XXX,XX € |

**Mode par phase**

| Phase | Désignation | % honoraires | Montant HT |
|-------|-------------|-------------|-----------|
| ESQ | Esquisse — Études préliminaires | X% | X XXX,XX € |
| APS | Avant-Projet Sommaire | X% | X XXX,XX € |
| APD | Avant-Projet Définitif | X% | X XXX,XX € |
| PRO | Projet — Études de projet | X% | X XXX,XX € |
| DCE | Dossier de Consultation des Entreprises | X% | X XXX,XX € |
| ACT | Assistance pour la passation des Contrats de Travaux | X% | X XXX,XX € |
| VISA | Visa des études d'exécution | X% | X XXX,XX € |
| DET | Direction de l'Exécution des contrats de Travaux | X% | X XXX,XX € |
| AOR | Assistance aux Opérations de Réception | X% | X XXX,XX € |
| | **Total honoraires** | **100%** | **XX XXX,XX €** |

Ces pourcentages sont indicatifs (l'utilisateur peut les personnaliser). Si applicable, ajouter : *"Base de calcul : montant prévisionnel des travaux de [MONTANT] € HT. Les honoraires seront ajustés au montant définitif des travaux à la réception."*

**Mode temps passé**

| Intervenant | Taux horaire HT | Estimation heures | Montant estimé HT |
|-------------|-----------------|-------------------|-------------------|
| Architecte DPLG | XXX,XX € | XX h | X XXX,XX € |
| Dessinateur / Projeteur | XXX,XX € | XX h | X XXX,XX € |

Mention : *"Facturation sur justificatif du temps passé. Le montant indiqué est une estimation non contractuelle."*

### 3. Missions optionnelles (si applicable)

| Désignation | Montant HT |
|-------------|-----------|
| Mission OPC (Ordonnancement, Pilotage, Coordination) | X XXX,XX € |
| Relevé géomètre | X XXX,XX € |
| Étude thermique RE2020 | X XXX,XX € |

### 4. Récapitulatif

```
                    Sous-total HT prestations de base :    XX XXX,XX €
                    Sous-total HT missions optionnelles :   X XXX,XX €
                    ──────────────────────────────────────────────────
                    Total HT :                             XX XXX,XX €
                    TVA 20% :                               X XXX,XX €
                    ══════════════════════════════════════════════════
                    Total TTC :                            XX XXX,XX €
```

### 5. Conditions de paiement

Échéancier proposé (exemple pour mode par phase) :

| Échéance | Phase / Événement | % | Montant TTC |
|----------|-------------------|---|------------|
| À la signature | Acompte | 30% | X XXX,XX € |
| Validation APS | Situation n°1 | 20% | X XXX,XX € |
| Dépôt PC | Situation n°2 | 20% | X XXX,XX € |
| Début chantier | Situation n°3 | 20% | X XXX,XX € |
| Réception | Solde | 10% | X XXX,XX € |

Voir `references/mentions-legales.md` pour les mentions obligatoires (délai de paiement, escompte, pénalités de retard).

### 6. Conditions générales

Périmètre de la mission (inclus/exclu), conditions de modification du devis, propriété intellectuelle des plans et documents, assurance professionnelle (décennale + RC pro), tribunal compétent en cas de litige.

### 7. Acceptation

```
Fait à [Ville], le [Date]

Le Client,                              L'Architecte,
Bon pour accord                         [Nom]

Signature :                             Signature :
```

---

## Exemple de prompt utilisateur et réponse attendue

**Utilisateur** : "Fais-moi un devis pour la mission de maîtrise d'œuvre complète de la rénovation Martin. Montant travaux estimé 150 000€. Mes honoraires sont à 10% des travaux, répartis par phase."

**Claude** : génère un devis avec les 9 phases, calcul automatique des montants (15 000€ HT total), TVA, TTC, échéancier de paiement, et toutes les mentions obligatoires. Demande les infos émetteur si pas encore fournies.
