# Facture de solde — structure complète

> Les chiffres ci-dessous prolongent l'**exemple fictif** de `/facture-acompte` et `/facture-situation` (honoraires initiaux 15 000,00 € HT ; acompte F-2026-001 ; situations F-2026-004 et F-2026-007). Ils montrent la mécanique de calcul ; ils ne constituent ni un taux ni une répartition de référence.

## En-tête

```
FACTURE DE SOLDE N° [numéro]
Date : [JJ/MM/AAAA]
Référence contrat/devis : [n°] du [date]
Objet : [mission]
Projet : [nom et adresse]
Date de réception des travaux / d'achèvement de la mission : [JJ/MM/AAAA]
```

Mention visible : **FACTURE DE SOLDE — DERNIÈRE FACTURE DE LA MISSION**

## 1. Récapitulatif de la mission

| Phase / Prestation | Montant contractuel HT | Avancement final | Montant final HT |
|-------------------|----------------------|-----------------|------------------|
| ESQ — Esquisse | 1 500,00 € | 100 % | 1 500,00 € |
| APS — Avant-projet sommaire | 2 250,00 € | 100 % | 2 250,00 € |
| … | … | … | … |
| **Total mission initiale** | **15 000,00 €** | | **15 000,00 €** |

Si la mission s'arrête avant son terme (mission partielle, résiliation), l'avancement final de certaines phases peut être inférieur à 100 % : facturer ce qui a été réalisé et, le cas échéant, l'indemnité prévue au contrat — à faire confirmer par l'utilisateur.

## 2. Ajustements (uniquement s'ils sont prévus au contrat ou signés)

**a) Ajustement des honoraires sur le coût des travaux** — seulement si le contrat le prévoit, et selon sa clause (ex. forfait arrêté à l'APD, ou honoraires recalculés sur le coût définitif). Exemple fictif, contrat prévoyant un recalcul au taux convenu de 10 % sur le coût définitif :

```
Montant prévisionnel des travaux (contrat) :     150 000,00 € HT
Montant définitif des travaux :                  162 000,00 € HT
Honoraires initiaux (10 % × 150 000) :            15 000,00 € HT
Honoraires recalculés (10 % × 162 000) :          16 200,00 € HT
Ajustement :                                     + 1 200,00 € HT
```

En marché public, la rémunération définitive suit le Code de la commande publique et le marché (en principe fixée par avenant après l'APD) : ne pas recalculer à la réception sans base contractuelle.

**b) Avenants signés**

| Avenant | Date | Objet | Montant HT |
|---------|------|-------|-----------|
| Avenant n° 1 | [date] | Mission OPC complémentaire | 2 000,00 € |
| | | **Total avenants** | **2 000,00 €** |

**Montant total définitif HT** = mission initiale + ajustement + avenants = 15 000,00 + 1 200,00 + 2 000,00 = **18 200,00 €**

## 3. Historique de facturation

Tableau complet de toutes les factures (et avoirs) émis sur la mission :

| N° | Date | Type | Montant HT | Montant TTC | Statut de paiement |
|----|------|------|-----------|------------|--------------------|
| F-2026-001 | [date] | Acompte | 4 500,00 € | 5 400,00 € | [Réglée / En attente] |
| F-2026-004 | [date] | Situation n° 1 | 1 050,00 € | 1 260,00 € | [à préciser] |
| F-2026-007 | [date] | Situation n° 2 | 6 825,00 € | 8 190,00 € | [à préciser] |
| **Total déjà facturé** | | | **12 375,00 €** | **14 850,00 €** | |

Le statut de paiement est informatif : le solde se calcule sur les montants **facturés**. Les factures non réglées restent dues en plus du solde (les signaler dans le rapport).

## 4. Calcul du solde

```
    Montant total définitif de la mission HT :       18 200,00 €
      dont mission initiale :                         15 000,00 €
      dont ajustement contractuel :                  + 1 200,00 €
      dont avenants :                                + 2 000,00 €

    Total déjà facturé HT :                        - 12 375,00 €
                                                    ──────────────
    Solde restant dû HT :                              5 825,00 €
    TVA 20 % :                                         1 165,00 €
    ═══════════════════════════════════════════════════════════════
    SOLDE NET TTC À RÉGLER :                           6 990,00 €
```

Architecte en franchise en base : pas de ligne TVA, mention *« TVA non applicable, art. 293 B du CGI »*.

## 5. Conditions de règlement

Date d'échéance, RIB, et mentions de paiement adaptées au client (escompte ; pénalités + indemnité de 40 € pour un client professionnel uniquement) — voir `references/mentions-legales.md` § 3. Client public : décompte via Chorus Pro, délais et intérêts moratoires du § 6.

## 6. Mention de clôture (facultative, à valider par l'utilisateur)

> *« La présente facture solde les honoraires dus au titre de la mission de maîtrise d'œuvre pour le projet [nom], sous réserve du règlement des factures antérieures restant dues. Aucune facture complémentaire ne sera émise au titre de cette mission, sauf avenant signé postérieurement. »*

## 7. Mentions légales

Voir `references/mentions-legales.md`.
