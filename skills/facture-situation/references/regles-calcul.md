# Règles de calcul — facture de situation

## Formules

1. **Montant cumulé acquis d'une ligne** = arrondi(Montant contractuel de la ligne × % avancement cumulé, 2).
   - Mode temps passé : montant de la période = Σ (heures × taux horaire contractuel) ; montant cumulé acquis = cumul de toutes les périodes facturables.
2. **Montant cumulé acquis total** = somme des lignes.
3. **Total déjà facturé HT** = somme HT de toutes les factures précédentes de la mission (acompte + situations) − avoirs éventuels.
4. **Net HT de la situation** = Montant cumulé acquis total − Total déjà facturé HT.
5. **TVA** = arrondi(Net HT × taux, 2) — taux normal 20 % pour des honoraires d'architecte ; aucune TVA si l'architecte est en franchise en base.
6. **TTC** = Net HT + TVA (exactement, sans écart d'arrondi).
7. **Reste à facturer HT** = Montant total de la mission HT − Montant cumulé acquis total.

## Traitement de l'acompte

- **Règle par défaut** (si le contrat ne dit rien) : déduction globale et cumulative. L'acompte fait partie du « déjà facturé » ; il est donc absorbé par les premières situations, sans calcul de prorata.
- **Si le contrat prévoit une autre imputation** (ex. acompte déduit par fraction sur chaque situation, ou uniquement sur la facture de solde) : appliquer la règle du contrat et l'écrire en clair dans le récapitulatif.
- Si le net HT est **nul ou négatif** parce que l'acompte n'est pas encore absorbé : aucune facture n'est due pour l'instant. Ne pas émettre d'avoir (un avoir corrige une facture erronée ou un trop-facturé définitif, pas un acompte en cours d'imputation).
- **Marché public** : l'avance n'est pas un « déjà facturé » ; elle est remboursée par précompte sur les acomptes selon le Code de la commande publique et le CCAP. Appliquer le CCAP.

## Validation avant génération

- [ ] La liste des factures précédentes est complète (numéros, dates, montants HT) et sa somme est juste
- [ ] Aucun % d'avancement n'a régressé par rapport à la situation précédente (sinon : demander pourquoi ; une régression se traite par un avoir motivé)
- [ ] Aucun % ne dépasse 100 % ; le cumul acquis ne dépasse pas le montant total du contrat (+ avenants signés)
- [ ] Le net HT est strictement positif (sinon, voir « Traitement de l'acompte »)
- [ ] TTC = HT + TVA au centime près
- [ ] Le numéro de facture suit la série de l'agence sans trou
- [ ] Les mentions obligatoires adaptées au profil (B2C / B2B / public) sont présentes ; les données manquantes sont en `[à préciser]`
