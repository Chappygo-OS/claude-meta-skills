---
name: estimation-financiere-btp
description: >
  Génère une estimation financière indicative pour un projet de construction ou de rénovation
  (logement, ERP, tertiaire, neuf ou réhabilitation) à partir d'un métré (quantités par poste),
  notamment celui produit par le skill metre-btp. Produit un fichier Excel avec deux onglets :
  ESTIMATION DÉTAILLÉE (ligne par ligne, fourchette min/moy/max, origine de chaque prix) et
  SYNTHÈSE PAR LOT (totaux, pourcentages, TVA par taux). Priorité aux prix unitaires fournis par
  l'utilisateur ; à défaut, ordres de grandeur génériques datés, signalés comme non contractuels.
  Les hypothèses (localisation, coefficient régional, TVA, aléas) sont demandées ou affichées.
  Utiliser dès que l'utilisateur mentionne : estimation financière, chiffrage, budget travaux,
  prix unitaires BTP, fourchette de coûts, enveloppe budgétaire, coût prévisionnel,
  ou fournit un métré avec des quantités à valoriser. Également déclencher si l'utilisateur demande
  à "valoriser un métré", "chiffrer des quantités", ou "mettre des prix sur un tableau de métrés".
  Toujours utiliser ce skill pour tout projet BTP nécessitant une estimation financière structurée,
  même si l'utilisateur ne mentionne pas explicitement "estimation".
---

# Estimation financière BTP

Génère un fichier Excel d'estimation financière indicative pour tout projet de bâtiment (logement, ERP, bureaux, commerce ; neuf, réhabilitation, aménagement intérieur) à partir des quantités métrées par poste. L'estimation est un outil d'aide à la décision en phase études : elle ne remplace ni une consultation d'entreprises ni l'avis d'un économiste de la construction.

**Output :** fichier `.xlsx` avec 2 onglets — ESTIMATION DÉTAILLÉE + SYNTHÈSE PAR LOT

## Usage

```
/estimation-financiere-btp [métré / quantités par poste, ou le fichier produit par /metre-btp]
```

Exemples :
```
/estimation-financiere-btp Voici le métré : 45 m² cloisons neuves, 8 portes 83×204, 120 m² sol souple…
/estimation-financiere-btp Chiffre ce tableau de métrés pour des bureaux à Lyon, voici notre bordereau de prix
/estimation-financiere-btp Valorise le métré de la maison (rénovation, logement de plus de 2 ans)
```

**Not for** : produire le métré lui-même à partir de plans — passer par `/metre-btp` d'abord si les quantités ne sont pas encore connues.

## Instructions for Claude

### Step 1 — Collecter les informations (en une seule série de questions)

1. **Les quantités par poste.** Si le fichier vient de `/metre-btp`, reprendre l'onglet MÉTRÉ DÉTAILLÉ tel quel : colonnes POSTE, LOT, DÉSIGNATION, U, QUANTITÉ FINALE, STATUT (+ OBSERVATIONS), et l'onglet HYPOTHÈSES. Si les quantités arrivent sous une autre forme, les remettre dans ce format (POSTE `LL.NN`, lots numérotés comme dans `/metre-btp`). Une quantité en ml pour un ouvrage chiffré au m² (cloison, peinture) n'est pas convertie sans hauteur fournie par l'utilisateur.
2. **La source des prix unitaires**, par ordre de priorité :
   1. prix fournis par l'utilisateur (bordereau d'agence, retours d'appels d'offres récents, base de prix à laquelle il est abonné, devis) — à utiliser tels quels, avec leur date ;
   2. à défaut, les ordres de grandeur génériques de `references/prix-unitaires.md`, présentés comme **indicatifs et non sourcés**.
   Demander à l'utilisateur s'il dispose de ses propres prix avant d'utiliser le fichier de référence.
3. **Le type d'opération et l'usage** — neuf / réhabilitation / aménagement ; logement (résidence principale ou secondaire, date d'achèvement) / ERP / tertiaire / mixte. Nécessaire pour la TVA.
4. **La localisation** — département ou ville, pour l'hypothèse de coefficient régional.
5. **Le niveau de gamme attendu** — économique / standard / haut de gamme, qui oriente la position dans la fourchette.
6. **Provision pour aléas et imprévus** — pourcentage choisi par l'utilisateur, ou aucune. Ne pas en fixer une d'office.

Si une information manque, le dire et l'inscrire comme hypothèse visible (ex. « H-T1 : TVA 20 % appliquée faute de confirmation de l'usage »), plutôt que de la supposer en silence.

### Step 2 — Structure du fichier Excel

**Onglet 1 : ESTIMATION DÉTAILLÉE**

| POSTE | DÉSIGNATION | U | QTÉ | STATUT QTÉ | PU min (€ HT) | PU moy (€ HT) | PU max (€ HT) | TOTAL moy HT | TVA % | SOURCE PRIX |
|---|---|---|---|---|---|---|---|---|---|---|

Règles de structure :
- POSTE, DÉSIGNATION, U, QTÉ et STATUT QTÉ reprennent le métré sans modification (STATUT QTÉ = colonne STATUT de `/metre-btp`, ou « fourni » si les quantités viennent de l'utilisateur).
- Organiser par lots numérotés (01, 02, 03…), dans l'ordre du métré.
- Chaque lot commence par une ligne de titre (fond NAVY, texte blanc).
- Ligne de sous-total par lot (min / moy / max).
- En bas : TOTAL HT (min / moy / max), provision pour aléas si demandée, TVA **ventilée par taux**, TOTAL TTC.
- Les totaux sont des formules Excel, pas des valeurs figées.
- Si l'utilisateur fournit un prix unique, PU min = PU moy = PU max = ce prix.

**Onglet 2 : SYNTHÈSE PAR LOT**

| LOT | MONTANT MIN HT | MONTANT MOYEN HT | MONTANT MAX HT | % DU TOTAL (moy) | POSTES NON CHIFFRÉS |
|---|---|---|---|---|---|

Sous le tableau : liste des hypothèses (coefficient régional, gamme, TVA, aléas, date de valeur des prix) et liste des postes non chiffrés.

### Step 3 — Prix unitaires

- **Prix utilisateur** : SOURCE PRIX = « Prix utilisateur — [référence, date] ».
- **Prix du fichier de référence** : lire `references/prix-unitaires.md`. SOURCE PRIX = « Ordre de grandeur indicatif (réf. skill, [date de la table]) — à valider ». Appliquer le coefficient régional retenu (Step 4) et le signaler.
- **Aucun prix disponible** pour un poste (prestation spécifique, forfait réseaux, équipement particulier) : PU vides, mention « à chiffrer sur devis », ligne en jaune. Ne jamais inventer un prix ni un forfait.
- Ne jamais présenter un prix comme issu d'une base de prix nommée (Batiprix, etc.) si l'utilisateur n'a pas fourni cette base.
- Si les prix fournis sont anciens, proposer de les actualiser avec l'évolution d'un index de la construction (par exemple l'index BT01 « tous corps d'état » publié par l'INSEE) : PU actualisé = PU × (index récent / index à la date du prix). Le noter en hypothèse.

### Step 4 — Règles de calcul

**Quantités**
- Ce skill ne recalcule pas les quantités : il valorise celles du métré. Une quantité à 0 en statut À CONFIRMER donne un total de 0 : la ligne reste en jaune et apparaît dans « postes non chiffrés ». Le total affiché est alors **incomplet**, et l'avertissement doit le dire.
- Les lignes de déduction (quantités négatives, ex. vides déduits) sont valorisées au même PU que l'ouvrage dont elles sont déduites.

**Ajustement géographique et gamme**
- Coefficient régional : valeur fixée par l'utilisateur ; à défaut 1,00 affiché comme hypothèse. Les écarts entre régions existent (prix généralement plus élevés en Île-de-France et dans certaines métropoles) mais aucun pourcentage générique fiable ne peut être appliqué d'office.
- Gamme : économique → bas de fourchette, standard → milieu, haut de gamme → haut de fourchette ou au-delà (le signaler).

**TVA applicable (France métropolitaine)** — à confirmer par l'entreprise et, en cas de doute, par un conseil fiscal ; détail des conditions dans `references/tva-travaux.md`.
- **20 %** : taux normal. S'applique par défaut, notamment aux travaux sur locaux non affectés à l'habitation (bureaux, commerces, ERP non résidentiels), à la construction neuve, et aux travaux en logement exclus des taux réduits.
- **10 %** : travaux d'amélioration, de transformation, d'aménagement et d'entretien de **locaux à usage d'habitation achevés depuis plus de deux ans**, facturés par l'entreprise (CGI art. 279-0 bis), hors travaux qui concourent à la production d'un immeuble neuf et hors certains équipements.
- **5,5 %** : travaux d'amélioration de la qualité énergétique listés par le CGI (art. 278-0 bis A) sur ces mêmes logements, et travaux indissociablement liés, sous réserve des critères techniques fixés par le CGI.
- La qualification RGE de l'entreprise **n'est pas** une condition des taux réduits de TVA (elle conditionne certaines aides).
- Ventiler la TVA par ligne (colonne TVA %) : une même opération peut combiner 20 %, 10 % et 5,5 %. Si l'usage ou l'ancienneté du logement n'est pas confirmé, appliquer 20 % et l'inscrire en hypothèse.

**Ce qui N'EST PAS inclus** (à mentionner en avertissement, sauf si l'utilisateur les a fait chiffrer) : honoraires de maîtrise d'œuvre, études techniques (structure, thermique, acoustique, sols), contrôle technique et coordination SPS, assurances (dont dommages-ouvrage), installations de chantier, frais de consultation, déménagement ou déplacement du mobilier, signalétique, taxes d'urbanisme, provision pour aléas (si non demandée).

### Step 5 — Mise en forme Excel

Couleurs : NAVY `#1F3864` (en-têtes, titres de lots, lignes totaux) · BLEU CLAIR `#BDD7EE` (sous-totaux) · GRIS CLAIR `#F5F5F5` (alternance) · JAUNE `#FFF2CC` (« à confirmer » / « à chiffrer sur devis ») · ORANGE `#F4B942` (quantités en statut HYPOTHÈSE ou MESURÉ À L'ÉCHELLE, reprises du métré) · BLANC (lignes impaires).

Styles : titres de lots en gras blanc sur NAVY ; sous-totaux gras sur bleu clair ; TOTAL HT / TVA / TOTAL TTC gras sur NAVY ; colonnes PU min/max en italique gris ; colonne TOTAL moy HT en gras.

Largeurs recommandées : POSTE 8, DÉSIGNATION 40-50 caractères, U 6, QTÉ 8, STATUT QTÉ 14, PU min/moy/max 12 chacun, TOTAL moy HT 16, TVA % 7, SOURCE PRIX 40.

### Step 6 — Avertissement obligatoire

Toujours inclure en bas du fichier, en complétant les crochets :

> ESTIMATION INDICATIVE — Prix HT fourniture et pose, valeur [mois année], [origine des prix : prix utilisateur / ordres de grandeur génériques non contractuels].
> Hypothèses : coefficient régional [x], gamme [x], TVA [taux et motif], aléas [x % ou non inclus].
> [N] postes non chiffrés (quantité à confirmer ou prix sur devis) : le total est incomplet.
> À valider par une consultation d'entreprises (plusieurs offres par lot recommandées) ou par un économiste de la construction.
> Ne comprend pas : [liste des exclusions].

Puis présenter en conversation : total HT min / moy / max, TVA, total TTC moyen, les 3 lots les plus lourds, la liste des hypothèses et des postes non chiffrés.

## Valeurs inconnues

Si une quantité ou un prix ne peut pas être déterminé : quantité **0** ou PU vide, fond jaune, mention « à confirmer » ou « à chiffrer sur devis ». Ne jamais inventer une quantité, un prix ou un forfait.

## Skill integrations

- **`/metre-btp`** — produit le métré que ce skill valorise ; même numérotation de postes et de lots, mêmes statuts. Enchaîner naturellement l'un après l'autre.

## Reference files

- `references/prix-unitaires.md` — ordres de grandeur génériques par lot (min / moy / max), datés et non sourcés, à n'utiliser qu'à défaut de prix fournis par l'utilisateur.
- `references/tva-travaux.md` — taux de TVA applicables aux travaux, conditions, exclusions et formalités, avec les sources officielles.
