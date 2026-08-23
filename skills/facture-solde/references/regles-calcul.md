# Règles de calcul — facture de solde

1. **Solde HT** = Montant total définitif − Somme de toutes les factures précédentes HT
2. Vérifier que le solde est positif. Si négatif, c'est un trop-perçu → générer un avoir (pas une facture de solde).
3. **TVA** = Solde HT × 0.20
4. **TTC** = Solde HT + TVA

## Validation avant génération

- [ ] Toutes les factures précédentes sont listées et leurs montants vérifiés
- [ ] Le montant définitif est justifié (avenant ou ajustement du montant des travaux)
- [ ] Le solde est positif
- [ ] La somme (déjà facturé + solde) = montant total définitif
- [ ] Toutes les mentions obligatoires sont présentes
