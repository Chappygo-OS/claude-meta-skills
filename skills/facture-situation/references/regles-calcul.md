# Règles de calcul — facture de situation

1. **Montant cumulé** = Montant contractuel × % avancement cumulé
2. **À facturer cette situation** = Montant cumulé − Total déjà facturé (toutes factures précédentes)
3. **TVA** = Montant à facturer HT × 0.20
4. **TTC** = HT + TVA
5. Toujours arrondir au centime
6. Vérifier que `TTC = HT + TVA` exactement (pas d'écart d'arrondi)

## Validation avant génération

- [ ] La somme des "déjà facturé" correspond bien aux factures précédentes
- [ ] Le % d'avancement est cohérent (pas de régression par rapport à la situation précédente)
- [ ] Le montant à facturer est positif (sinon c'est un avoir, pas une facture de situation)
- [ ] Toutes les mentions obligatoires sont présentes
