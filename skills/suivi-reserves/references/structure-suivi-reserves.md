# Suivi des Réserves / Levée — structure complète

## Repères juridiques (à rappeler, pas à inventer)

- Les **réserves** sont formulées à la réception par le maître d'ouvrage (art. 1792-6 Code civil). Avant la réception, on parle d'**observations / non-conformités** (CR, rapports de visite) : elles peuvent être suivies dans ce tableau, mais typées comme telles.
- **Garantie de parfait achèvement (GPA)** : 1 an à compter de la réception ; elle couvre les désordres réservés à la réception et ceux notifiés par écrit par le maître d'ouvrage pendant l'année. Délais de reprise fixés **d'un commun accord** entre maître d'ouvrage et entreprise ; à défaut d'accord ou d'exécution, travaux possibles aux frais et risques de l'entreprise après mise en demeure restée infructueuse (art. 1792-6).
- **Marché public (CCAG-Travaux 2021)** : à défaut de délai fixé dans la décision de réception, les réserves doivent être levées au plus tard trois mois avant l'expiration du délai de garantie (art. 41.6) ; délai de garantie d'un an à compter de la date d'effet de la réception, sauf stipulation contraire ou prolongation (art. 44).
- **Retenue de garantie** (si prévue au marché) — privé (loi n° 71-584) : libérée au plus tard un an après la réception, même si les réserves ne sont pas levées, sauf opposition motivée du maître d'ouvrage notifiée au consignataire ou à la caution par LRAR ; public (art. R2191-35 CCP) : remboursée dans les trente jours suivant l'expiration du délai de garantie, ou suivant la levée des réserves notifiées pendant ce délai si elle est postérieure.

## Informations à collecter

Informations projet communes plus :

- **Type de marché** : public / privé
- **Date de réception des travaux** (point de départ de la GPA) — `[à préciser]` si inconnue
- **Retenue de garantie** : oui / non / à préciser
- **Liste des éléments suivis**, chacun avec :
  - Numéro (repris du document source : `R-xx` pour une réserve du PV, `OBS-xx-yy` pour une observation de CR ou de visite, `GPA-xx` pour un désordre notifié après réception)
  - Type : Réserve de réception / Observation de chantier / Désordre notifié (GPA)
  - Date d'émission (date du PV, du CR ou de la notification)
  - Document source (ex. « PV de réception du [date] », « CR n°12 »)
  - Lot (n° et intitulé tels que dans le marché) et entreprise
  - Localisation dans l'ouvrage (bâtiment, niveau, local, élément)
  - Description précise et vérifiable
  - Gravité : Mineur / Majeur / Critique (classement interne, sans portée juridique)
  - Date limite de levée (si un délai en jours est donné, la calculer et le signaler)
  - Statut : En attente / En cours / Levée
  - Date de levée effective et document de constat (si applicable)
  - Observations

## Format de sortie

**Format par défaut : .xlsx** — le suivi des réserves est un tableau vivant, mis à jour régulièrement (filtres, tri, mise à jour facile).

Si l'utilisateur demande un .docx ou .pdf, le produire en complément ; le xlsx reste la source de référence.

## Structure du tableur (.xlsx)

### Feuille 1 : « Suivi des réserves »

En-tête en ligne 1 (fond bleu D5E8F0, texte gras), filtres automatiques, volets figés sous l'en-tête, données à partir de la ligne 2.

| Colonne | Contenu | Largeur approx. |
|---------|---------|-----------------|
| A | N° | 12 |
| B | Type | 20 |
| C | Date d'émission | 14 |
| D | Document source | 22 |
| E | Lot | 14 |
| F | Entreprise | 22 |
| G | Localisation | 22 |
| H | Description | 40 |
| I | Gravité | 11 |
| J | Date limite de levée | 14 |
| K | Statut | 12 |
| L | Date de levée | 14 |
| M | Alerte (formule) | 12 |
| N | Observations | 30 |

Colonne M (formule, ligne 2 recopiée vers le bas) :
`=SI(ET(K2<>"Levée";J2<>"";J2<AUJOURDHUI());"Hors délai";"")`
(en version anglaise d'Excel / openpyxl : `=IF(AND(K2<>"Levée",J2<>"",J2<TODAY()),"Hors délai","")`).

Listes déroulantes (validation de données) sur B, I et K avec les valeurs ci-dessus.

#### Mise en forme conditionnelle

Colonne Statut (K) :
- **En attente** → fond jaune (FFEB3B)
- **En cours** → fond orange clair (FFB74D)
- **Levée** → fond vert clair (81C784)

Colonne Alerte (M) : **Hors délai** → fond rouge clair (E57373), texte gras.

Colonne Gravité (I) :
- **Mineur** → texte vert
- **Majeur** → texte orange
- **Critique** → texte rouge, gras

### Feuille 2 : « Synthèse »

Formules réelles (noms de feuille entre apostrophes ; syntaxe anglaise pour openpyxl) :

| Indicateur | Valeur |
|-----------|--------|
| Total | `=COUNTA('Suivi des réserves'!A2:A1000)` |
| Levées | `=COUNTIF('Suivi des réserves'!K2:K1000,"Levée")` |
| En attente | `=COUNTIF('Suivi des réserves'!K2:K1000,"En attente")` |
| En cours | `=COUNTIF('Suivi des réserves'!K2:K1000,"En cours")` |
| Hors délai | `=COUNTIF('Suivi des réserves'!M2:M1000,"Hors délai")` |
| Taux de levée | `=IF(B2=0,0,B3/B2)` (format pourcentage) |
| Date de réception | [saisie manuelle — à préciser] |
| Fin de la garantie de parfait achèvement | `=IF(B8="","",EDATE(B8,12))` |
| Jours restants avant fin GPA | `=IF(B9="","",B9-TODAY())` |
| Retenue de garantie | [Oui / Non / à préciser] + rappel du régime applicable (privé : loi 71-584 ; public : art. R2191-35 CCP) |

(Adapter les références B2…B9 aux lignes réelles du tableau.)

### Feuille 3 : « Par lot »

| Lot | Entreprise | Total | Levées | En attente | En cours | Hors délai | Taux de levée |
|-----|-----------|-------|--------|------------|----------|------------|---------------|

Formules `COUNTIFS` sur les colonnes E (lot), K (statut) et M (alerte) de la feuille 1. Une ligne par lot présent dans les données — ne pas créer de lots fictifs.

## Structure du document (.docx / .pdf, si demandé en complément)

### 1. En-tête projet
Bloc d'identification standard.

### 2. Synthèse
Tableau récapitulatif (comme la feuille 2).

### 3. Détail
Tableau complet (comme la feuille 1).

### 4. Par lot
Tableau récapitulatif par lot.

### Pied de page
Mention : *« État des réserves arrêté au [date]. Prochain contrôle de levée prévu le [date ou à préciser]. »*

---

## Mise à jour

L'utilisateur revient régulièrement mettre à jour le suivi :
- « La réserve R-03 est levée » → statut « Levée », date de levée, et demander le document de constat (la levée se constate d'un commun accord, idéalement par écrit et contradictoirement)
- « Ajoute une nouvelle réserve » → nouvelle ligne avec numéro dans la bonne série
- « Où en sont les réserves du lot peinture ? » → filtrer et résumer

Si le fichier xlsx existe déjà dans la conversation (uploadé par l'utilisateur), l'éditer directement plutôt que d'en créer un nouveau.
