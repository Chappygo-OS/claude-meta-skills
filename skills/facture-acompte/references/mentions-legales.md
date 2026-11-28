# Mentions légales — devis et factures d'architecte (France)

Fichier commun aux skills `devis-architecte`, `facture-acompte`, `facture-situation`, `facture-solde`.

> **Règle d'or** : ne jamais inventer une donnée (SIRET, n° d'Ordre, assureur, IBAN, taux, délai, numéro de facture). Toute information manquante s'affiche en clair `[à préciser]` dans le document, et le rapport final liste ces champs. Les chiffres réglementaires (seuils, taux, dates) évoluent : les présenter comme « en vigueur à la date du document, à vérifier ».

Bases légales principales : Code de commerce art. L441-9 (mentions de facture), L441-10 et D441-5 (délais, pénalités, indemnité de 40 €) ; CGI art. 289 et annexe II art. 242 nonies A (mentions fiscales) ; Code des assurances art. L243-2 (attestation d'assurance) ; loi n° 77-2 du 3 janvier 1977 sur l'architecture, art. 16 (assurance obligatoire) ; Code de déontologie des architectes (décret n° 80-217), art. 11 (convention écrite préalable).

## 0. Profil à qualifier avant de rédiger

Demander (ou déduire du contexte) — ces réponses changent les mentions :

| Question | Impact |
|---|---|
| Forme d'exercice : architecte en nom propre (EI), micro-entrepreneur, société d'architecture (SARL, SAS, SELARL…) ? | Mentions d'identité, « EI », capital, RCS |
| TVA : assujetti ou franchise en base (art. 293 B CGI) ? Option pour la TVA « d'après les débits » ? | Ligne TVA, mention d'exonération, mention « débits » |
| Client : particulier (B2C), professionnel privé (B2B), acheteur public (marché public) ? | Pénalités, indemnité 40 €, délais, Chorus Pro, médiation |
| Lieu de l'immeuble (France métropolitaine, DOM, étranger) ? | Taux et territorialité de la TVA |
| Série de numérotation déjà utilisée par l'agence et dernier numéro émis ? | Continuité de la séquence |

## 1. Identité et mentions communes (devis et factures)

**Émetteur**
- Architecte en nom propre : nom et prénom précédés ou suivis de « Entrepreneur individuel » ou « EI » (art. R526-27 C. com.), adresse, SIREN/SIRET.
- Société d'architecture : dénomination, forme juridique, montant du capital social, adresse du siège, SIREN, et mention RCS + ville si la société y est immatriculée.
- N° de TVA intracommunautaire (si assujetti).
- Titre d'architecte et n° d'inscription au tableau de l'Ordre (+ conseil régional) : profession réglementée, information attendue du client — le faire figurer sur tous les documents.
- **Assurance** : l'architecte doit être assuré (loi 77-2, art. 16 ; responsabilité décennale, art. L241-1 C. assur.). L'**attestation d'assurance est jointe aux devis et factures** (art. L243-2 C. assur., issu de la loi n° 2015-990) et **jointe au contrat** (loi 77-2, art. 16). Indiquer aussi en clair : « Assurance professionnelle : [assureur], contrat n° [à préciser], couverture géographique [à préciser] ».

**Client**
- Professionnel : dénomination, adresse (et adresse de facturation si différente) ; n° de TVA intracommunautaire du client s'il est assujetti.
- Particulier : nom, prénom, adresse.
- Acheteur public : entité, service, n° d'engagement juridique / bon de commande et code service Chorus Pro s'ils sont communiqués.

**Prestations et montants**
- Date d'émission, numéro.
- Désignation précise des prestations, quantité, prix unitaire HT, taux de TVA, réductions éventuelles.
- Totaux HT, TVA (par taux), TTC.

## 2. Mentions spécifiques au devis

- Durée de validité : **à demander** à l'utilisateur (aucune durée légale par défaut ; si non fournie, afficher `[à préciser]`).
- Bloc signature « Bon pour accord » + date.
- Un devis n'est pas un contrat de maîtrise d'œuvre complet. Le Code de déontologie (art. 11) impose une **convention écrite préalable** définissant missions et rémunération : pour une mission de MOE complète, recommander `/contrat-moe` (ou `/lettre-mission` pour une mission courte) et y annexer le devis.
- **Client particulier** :
  - Coordonnées du **médiateur de la consommation** dont relève l'architecte (art. L616-1 C. conso ; l'Ordre a désigné un médiateur pour la profession — coordonnées à vérifier sur architectes.org).
  - Si le contrat est conclu **hors établissement** (au domicile du client, par ex.) : information sur le droit de rétractation de 14 jours et formulaire type (art. L221-5 et L221-18 C. conso) — à vérifier selon les circonstances de signature.

## 3. Mentions spécifiques aux factures

- Date de la prestation ou période concernée (pour une facture d'acompte : date de versement de l'acompte si elle est connue).
- Numéro du bon de commande s'il a été émis par le client.
- **Date d'échéance** du paiement.
- Conditions d'escompte, ou la mention *« Pas d'escompte pour paiement anticipé. »*
- **Client professionnel (B2B) uniquement** :
  - Délai de paiement convenu, dans la limite de 60 jours à compter de la date d'émission de la facture, ou 45 jours fin de mois si c'est convenu ; à défaut de clause, 30 jours après l'exécution de la prestation (art. L441-10 C. com.).
  - Taux des pénalités de retard : taux choisi par l'architecte, au minimum **3 fois le taux d'intérêt légal** ; à défaut de taux convenu, taux de refinancement de la BCE majoré de 10 points (art. L441-10 C. com.). Ne pas inscrire de chiffre de mémoire : demander le taux ou écrire la formule.
  - **Indemnité forfaitaire pour frais de recouvrement de 40 €** (art. D441-5 C. com.), due pour chaque facture payée en retard.
  - Formule type : *« En cas de retard de paiement, des pénalités sont exigibles de plein droit au taux de [taux à préciser] (art. L441-10 C. com.), ainsi qu'une indemnité forfaitaire de 40 € pour frais de recouvrement (art. D441-5 C. com.). »*
- **Client particulier (B2C)** : ni pénalités L441-10, ni indemnité de 40 € (régime réservé aux relations entre professionnels). En cas de retard : intérêts au taux légal après mise en demeure (art. 1231-6 C. civ.). Ne pas reproduire la formule B2B.
- **Acheteur public** : voir § 6.
- RIB / IBAN (recommandé).

### Nouvelles mentions liées à la facturation électronique (art. 242 nonies A ann. II CGI, loi n° 2023-1322 art. 91)

Obligatoires selon le calendrier de la réforme (service-public.gouv.fr, à vérifier : grandes entreprises et ETI dès le 1er septembre 2026, PME et micro-entreprises au 1er septembre 2027). Les inclure dès maintenant ne pose aucun problème :
1. SIREN du client (si le client est une entreprise).
2. Adresse de livraison / de réalisation si elle diffère de l'adresse du client (pour un architecte : adresse du projet).
3. Nature des opérations : « Prestations de services ».
4. « Option pour le paiement de la taxe d'après les débits » — uniquement si l'architecte a exercé cette option.

## 4. TVA

- **Taux normal 20 %** pour les honoraires d'architecte, y compris en rénovation de logement : les taux réduits de 10 % / 5,5 % visent les travaux facturés par les entreprises, pas une mission de maîtrise d'œuvre facturée séparément par l'architecte. Cas particuliers (contrat global, opérations spécifiques) : faire valider par l'expert-comptable (BOFiP BOI-TVA-LIQ-30-20-90).
- **Territorialité** : les prestations d'architecte se rattachent à un immeuble et sont imposables au lieu de situation de l'immeuble (art. 259 A 2° CGI). Immeuble en France → TVA française, même si le client est étranger. Immeuble hors de France → pas de TVA française ; régime du pays concerné (autoliquidation éventuelle) à vérifier avec l'expert-comptable.
- **DOM** : taux spécifiques (8,5 % en Guadeloupe, Martinique, La Réunion ; TVA non applicable en Guyane et à Mayotte) — à vérifier.
- **Autoliquidation sous-traitance BTP** (art. 283-2 nonies CGI) : vise les travaux de construction ; en principe pas les prestations intellectuelles d'architecte. Ne pas l'appliquer sans validation de l'expert-comptable.
- **Exigibilité** : pour les prestations de services, la TVA est exigible à l'**encaissement** (acomptes compris), sauf option pour les débits.
- **Franchise en base (art. 293 B CGI)** : pas de TVA facturée ; mention obligatoire *« TVA non applicable, art. 293 B du CGI »* ; le montant à payer est le montant HT. Seuils pour les prestations de services en 2025-2026 : **37 500 €** de chiffre d'affaires annuel (seuil majoré **41 250 €**) — valeurs à vérifier à la date du document (l'abaissement à 25 000 € prévu en 2025 a été abandonné ; chaque loi de finances peut les modifier). La franchise dépend du statut de **l'architecte émetteur**, jamais de celui du client.
- **Calcul** : `TVA = arrondi(HT × taux, 2)` ; `TTC = HT + TVA`. Arrondir au centime ; le total TTC affiché doit être exactement égal à HT + TVA.

## 5. Numérotation

- Factures : numérotation **unique, chronologique et continue** (sans trou) au sein d'une même série. Plusieurs séries sont admises (ex. une série par année avec préfixe AAAA). **Reprendre la série déjà utilisée par l'agence** ; le format `F-AAAA-NNN` n'est qu'une proposition par défaut. Si le numéro suivant n'est pas connu, le demander — ne jamais le deviner.
- Une facture émise ne se modifie ni ne se supprime : on la corrige par un **avoir** (document rectificatif numéroté, qui référence la facture corrigée).
- Devis : numérotation libre (pas d'obligation légale) ; proposer `D-AAAA-NNN` si l'utilisateur n'a pas de format.

## 6. Clients publics (marchés publics)

- Facturation obligatoirement **électronique via Chorus Pro** pour les acheteurs publics : le .docx ne sert que de pièce de travail.
- Délai de paiement : **30 jours** pour les pouvoirs adjudicateurs (art. R2192-10 CCP) ; délais dérogatoires pour certains acheteurs (établissements publics de santé, entreprises publiques) — à vérifier dans le marché.
- Retard : intérêts moratoires de plein droit au taux BCE majoré de 8 points (art. R2192-31 CCP) + indemnité forfaitaire de 40 € (art. D2192-35 CCP). Pas de clause « BCE + 10 points » sur une facture publique.
- Vocabulaire : en marché public, l'« **avance** » est le versement avant exécution (art. R2191-3 et s. CCP ; conditions et taux minimum à vérifier, souvent majorés pour les PME ; voir CCAG art. 11.1) ; un « **acompte** » est le paiement de prestations déjà réalisées. Rien n'est payé avant service fait, hors avance.
- Le CCAG de référence pour une mission d'architecte est en principe le **CCAG-MOE 2021** (maîtrise d'œuvre : acomptes mensuels, projet de décompte final, décompte général — art. 11) ; certains marchés d'études visent le CCAG-PI 2021. Toujours lire le CCAP du marché, qui prime (périodicité des acomptes, pièces justificatives, avance).

## 7. Calendrier de la facturation électronique (état à novembre 2026, à vérifier)

- Depuis le **1er septembre 2026** : toutes les entreprises doivent pouvoir **recevoir** des factures électroniques ; grandes entreprises et ETI doivent les **émettre**.
- **1er septembre 2027** : obligation d'**émission** pour les PME, TPE et micro-entreprises (la plupart des agences d'architecture).
- Conséquence : le .docx produit par ces skills reste utilisable comme facture B2B jusqu'à la date d'obligation d'émission de l'architecte ; ensuite, la facture B2B doit être émise au format structuré via une plateforme agréée, et le .docx ne sert plus que de pièce de travail ou de copie lisible. Les opérations B2C relèvent du e-reporting.

## 8. Style et mise en page (référence commune)

- Format A4, marges 2 cm haut/bas, 2,5 cm gauche/droite
- Police Arial, 10 pt corps, 11 pt titres de section
- En-tête émetteur, cartouche document (numéro + date), bloc client aligné à droite
- Tableau des prestations : en-têtes bleu clair (#D5E8F0)
- Récapitulatif HT/TVA/TTC aligné à droite en bas de tableau
- Pied de page : mentions condensées (identité, SIREN, TVA intracom., n° d'Ordre, assurance), RIB/IBAN sur les factures
- Champs non renseignés : `[à préciser]` en surbrillance, jamais une valeur inventée

## 9. Convention de nommage des fichiers

`[TYPE]-[NUMÉRO]-[NomClient].[ext]` — ex. `Devis-D-2026-001-Martin.docx`, `Facture-F-2026-003-Martin.docx`.
