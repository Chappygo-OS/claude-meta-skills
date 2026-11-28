# Devis (proposition d'honoraires) — structure complète

> Tous les montants, taux, pourcentages et délais de ce fichier sont des **gabarits** (`X`, `[à préciser]`) ou des **exemples non normatifs**. Les honoraires d'architecte sont libres : ils sont fixés par l'architecte et acceptés par le client. Ne jamais appliquer un chiffre de ce fichier sans l'accord explicite de l'utilisateur.

## Informations à collecter

En plus de l'identité émetteur / client (`references/mentions-legales.md` §§ 0–1) :
- **Objet du devis** : nature du projet (construction neuve, réhabilitation, extension, aménagement…), adresse, surface approximative, mission complète ou partielle.
- **Mode de facturation** : forfait / par phase / temps passé / combiné.
- **Base de rémunération** (fournie par l'utilisateur) :
  - honoraires en % : taux et montant prévisionnel des travaux HT, et règle d'ajustement (forfait arrêté à l'APD, révision au montant définitif des travaux, ou aucune) ;
  - forfait : montant HT ;
  - temps passé : intervenants et taux horaires HT, volume d'heures estimé.
- **Répartition par phase** (si mode par phase) : pourcentages choisis par l'architecte.
- **Durée de validité du devis** : à demander (aucune durée légale par défaut).
- **Échéancier de paiement** : à demander.
- **Missions optionnelles / prestations exclues**.
- **Frais annexes** (tirages, déplacements, débours) : inclus ou facturés en sus ?

## Structure du document

### En-tête

```
DEVIS N° [numéro]
Date : [JJ/MM/AAAA]
Validité : [à préciser]
Objet : [description courte de la mission]
Projet : [nom et adresse du projet]
```

### 1. Objet de la mission

Paragraphe décrivant la nature et le périmètre de la mission : type de projet, surface approximative, nature de la mission (complète, partielle, complémentaire), phases incluses et exclues.

### 2. Détail des prestations

**Mode forfait global**

| Désignation | Montant HT |
|-------------|-----------|
| Mission de maîtrise d'œuvre [complète / partielle] pour [objet] | X XXX,XX € |

**Mode par phase**

Ne retenir que les phases réellement incluses dans la mission. Libellés usuels (repris de la loi MOP, aujourd'hui intégrée au Code de la commande publique, et largement utilisés en marché privé) ; ajouter le cas échéant DIAG (diagnostic, en réhabilitation), PC/DPC (dossier de permis de construire, souvent isolé en marché privé), EXE (études d'exécution), OPC, etc.

| Phase | Désignation | % honoraires | Montant HT |
|-------|-------------|-------------|-----------|
| ESQ | Esquisse | X % | X XXX,XX € |
| APS | Avant-projet sommaire | X % | X XXX,XX € |
| APD | Avant-projet définitif | X % | X XXX,XX € |
| PRO | Études de projet | X % | X XXX,XX € |
| DCE | Dossier de consultation des entreprises | X % | X XXX,XX € |
| ACT | Assistance pour la passation des contrats de travaux | X % | X XXX,XX € |
| VISA | Visa des études d'exécution | X % | X XXX,XX € |
| DET | Direction de l'exécution des contrats de travaux | X % | X XXX,XX € |
| AOR | Assistance aux opérations de réception | X % | X XXX,XX € |
| | **Total honoraires** | **100 %** | **XX XXX,XX €** |

Règles :
- Les pourcentages sont **ceux de l'architecte**. Aucune répartition n'est réglementaire, ni en marché privé ni en marché public. Si l'utilisateur n'en a pas, lui demander s'il veut partir d'une proposition, présentée explicitement comme « exemple courant, non normatif, à ajuster » et soumise à sa validation avant génération.
- Vérifier : somme des % = 100 % ; somme des montants = total (écart d'arrondi reporté sur la dernière phase).
- Si honoraires en % des travaux, ajouter : *« Base de calcul : montant prévisionnel des travaux de [montant] € HT. »* puis la règle d'ajustement **choisie par l'utilisateur**, par ex. *« Le forfait de rémunération sera arrêté à l'issue de l'APD sur la base du coût prévisionnel des travaux »* ou *« Les honoraires seront ajustés au montant définitif des travaux »*. Ne pas imposer de règle par défaut. En marché public, la rémunération définitive est fixée selon les règles du Code de la commande publique et du marché (en principe par avenant après l'APD — à vérifier dans le CCAP).

**Mode temps passé**

| Intervenant | Taux horaire HT | Estimation heures | Montant estimé HT |
|-------------|-----------------|-------------------|-------------------|
| Architecte | [à préciser] € | XX h | X XXX,XX € |
| [Collaborateur / dessinateur-projeteur] | [à préciser] € | XX h | X XXX,XX € |

Mention : *« Facturation sur justificatif du temps passé. Le volume d'heures indiqué est une estimation ; [préciser s'il s'agit d'un plafond ou non]. »*

### 3. Missions optionnelles (si applicable)

Prestations proposées mais non incluses dans le prix de base (ex. OPC, relevé de l'existant, coordination d'études techniques confiées à des tiers). Ne lister que ce que l'utilisateur propose réellement ; les montants viennent de lui.

| Désignation | Montant HT |
|-------------|-----------|
| [Mission optionnelle] | X XXX,XX € |

### 4. Récapitulatif

```
                    Sous-total HT prestations de base :    XX XXX,XX €
                    Sous-total HT missions optionnelles :   X XXX,XX €  (si retenues)
                    ──────────────────────────────────────────────────
                    Total HT :                             XX XXX,XX €
                    TVA [taux] % :                          X XXX,XX €
                    ══════════════════════════════════════════════════
                    Total TTC :                            XX XXX,XX €
```

Si l'architecte est en franchise en base : pas de ligne TVA, total = HT, mention *« TVA non applicable, art. 293 B du CGI »*.

### 5. Conditions de paiement

Échéancier **défini par l'utilisateur**. Gabarit :

| Échéance | Phase / Événement | % du total | Montant TTC |
|----------|-------------------|-----------|------------|
| [événement] | [Acompte / Situation n° X / Solde] | X % | X XXX,XX € |
| … | … | … | … |
| | **Total** | **100 %** | **XX XXX,XX €** |

Vérifier que la somme des % = 100 % et la cohérence avec les phases (les situations suivent l'avancement réel). Ajouter le délai de paiement des factures et, pour un client professionnel, les mentions de pénalités et d'indemnité de 40 € (`references/mentions-legales.md` § 3). **Client public** : pas d'acompte à la signature (rien n'est payé avant service fait) ; seule une avance est possible, selon le CCAP et le Code de la commande publique (§ 6 du même fichier).

### 6. Conditions générales (points à couvrir)

Périmètre de la mission (inclus / exclu), conditions de modification (avenant), propriété intellectuelle et droit d'auteur sur les plans et documents, assurance professionnelle (attestation jointe), médiateur de la consommation et droit de rétractation éventuel (client particulier), règlement des litiges (saisine préalable du conseil régional de l'Ordre si prévue, juridiction compétente). Rédiger à partir des choix de l'utilisateur ; signaler `[à préciser]` sinon.

### 7. Acceptation

```
Fait à [Ville], le [Date]

Le Client,                              L'Architecte,
Bon pour accord                         [Nom]

Signature :                             Signature :
```

---

## Exemple de prompt utilisateur et réponse attendue

**Utilisateur** : « Fais-moi un devis pour la mission de maîtrise d'œuvre complète de la rénovation Martin. Montant travaux estimé 150 000 € HT. Mes honoraires sont à 10 % des travaux, répartis par phase. »

**Claude** : le taux de 10 % est celui fourni par l'utilisateur → total honoraires 15 000,00 € HT. Avant de générer, demande : la répartition par phase (ou propose un exemple non normatif à valider), la règle d'ajustement des honoraires, la durée de validité, l'échéancier, le type de client (particulier ici → médiateur, rétractation si signature hors agence) et les informations émetteur manquantes. Génère ensuite le devis avec les champs encore inconnus en `[à préciser]`.
