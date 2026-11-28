# Règles de calcul — facture de solde

## Formules

1. **Montant total définitif HT** = Montant contractuel initial HT (au prorata réalisé si la mission s'arrête avant son terme) + ajustement contractuel éventuel + Σ avenants signés HT.
2. **Total déjà facturé HT** = Σ HT de toutes les factures précédentes de la mission (acompte + situations) − Σ avoirs HT.
3. **Solde HT** = Montant total définitif HT − Total déjà facturé HT.
4. **TVA** = arrondi(Solde HT × taux, 2) — taux normal 20 % pour des honoraires d'architecte ; aucune TVA si l'architecte est en franchise en base.
5. **TTC** = Solde HT + TVA (exactement).
6. Si le solde HT est **négatif** : trop-facturé → émettre un **avoir** du montant correspondant (pas une facture de solde). S'il est **nul** : pas de facture ; confirmer la clôture par courrier si l'utilisateur le souhaite.

Les calculs se font en HT ; ne jamais soustraire des montants TTC calculés à des taux de TVA différents.

## Validation avant génération

- [ ] Toutes les factures et tous les avoirs précédents sont listés ; leurs montants HT sont vérifiés
- [ ] Chaque écart avec le montant initial est justifié par un avenant signé ou par une clause d'ajustement du contrat (sinon : `[à préciser]` et question à l'utilisateur)
- [ ] Le solde HT est strictement positif
- [ ] Déjà facturé + solde = montant total définitif, au centime près
- [ ] TTC = HT + TVA au centime près
- [ ] Le numéro de facture suit la série de l'agence sans trou
- [ ] Les mentions obligatoires adaptées au profil (B2C / B2B / public) sont présentes ; les données manquantes sont en `[à préciser]`
