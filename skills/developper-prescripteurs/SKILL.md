---
name: developper-prescripteurs
description: "Construire et entretenir un réseau de prescripteurs pour une agence d'architecture, d'architecture intérieure ou de maîtrise d'œuvre : cartographie des prescripteurs possibles (agents immobiliers, notaires, entreprises du bâtiment, bureaux d'études, cuisinistes, banques et courtiers, géomètres, anciens clients…), priorisation notée, échange de valeur sans rémunération occulte, messages d'approche, rythme de suivi et fichier de suivi conforme au RGPD. Utiliser quand l'agence dépend trop d'un seul canal, que le bouche-à-oreille s'essouffle, ou avant de démarcher un nouveau partenaire. Ne met en place aucune commission ni rétrocession, n'envoie aucun message et ne remplace pas un avis du conseil régional de l'Ordre."
---

# Développer un réseau de prescripteurs

Un prescripteur est une personne qui rencontre vos futurs clients **avant** vous, au moment où leur projet se forme, et qui peut leur citer votre nom. Pour une agence de maîtrise d'œuvre, c'est souvent la source de demandes la mieux qualifiée, mais aussi la plus exposée aux règles déontologiques : indépendance vis-à-vis des entreprises, rémunération unique payée par le client, absence de collusion. Ce skill transforme une liste de contacts en un programme suivi, priorisé et défendable devant l'Ordre.

## Ce que produit ce skill

- Une **cartographie** des familles de prescripteurs pertinentes pour l'agence, avec le moment où chacune croise le futur client.
- Une **grille de priorisation notée** (6 critères dont un critère éliminatoire de déontologie) et une liste courte de 5 à 15 prescripteurs à travailler d'abord.
- Pour chaque famille retenue : l'**échange de valeur** (ce que le prescripteur y gagne, sans argent), ce qui est exclu et pourquoi.
- Des **messages d'approche** (courriel, appel, message LinkedIn) et un **message de retour** après recommandation.
- Un **rythme de suivi** et une **fiche de suivi** (colonnes fixes) conforme aux règles CNIL de la prospection B2B.
- Longueur indicative : 4 à 7 pages + la fiche de suivi. Format exact : `references/modele-livrable.md`.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Type de structure (architecte inscrit à l'Ordre, architecte d'intérieur, maître d'œuvre, BET) | Indispensable | Poser la question : les règles déontologiques citées ne s'appliquent qu'aux architectes |
| Projets visés (type, taille, client : particulier / professionnel privé / public) et zone | Indispensable | Poser la question |
| Origine des 10 à 30 derniers projets signés (qui a recommandé) | Indispensable | Hypothèse « répartition inconnue » ; ajouter la colonne « source » au suivi (`analyser-ventes-agence`) |
| Prescripteurs déjà connus (nom de la structure, relation, recommandations passées) | Utile | Partir de la cartographie générique ; rien n'est inventé |
| Liens d'intérêts déclarés à l'Ordre (parenté, participation, salariat dans une entreprise du bâtiment) | Indispensable si architecte | Demander ; un lien non déclaré bloque tout partenariat avec la structure concernée |
| Temps disponible par mois pour le réseau | Utile | Hypothèse : 4 heures par mois, signalée |
| Outil de suivi (tableur, CRM) | Utile | Tableur aux colonnes de `references/modele-livrable.md` |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois. Si le brief y répond, ne pas les reposer.

## Cadre

Trois apports, résumés avec nos mots (détails : `references/cadre.md`) :

1. **Ivan Misner, processus VCP** (*Networking Like a Pro*, avec D. Alexander et B. Hilliard, Entrepreneur Press, 2009) : une relation de recommandation passe par la **visibilité**, puis la **crédibilité**, avant la **rentabilité** (recevoir des recommandations). Sauter les étapes échoue. Ce skill en tire le statut de chaque prescripteur dans la fiche de suivi.
2. **Maister, Green & Galford, *The Trusted Advisor*** (2000) : équation de confiance T = (C + R + I) / S — crédibilité, fiabilité, intimité, divisées par l'orientation vers soi. Un prescripteur recommande quelqu'un qui ne le mettra pas en défaut devant son propre client ; tout signe d'intérêt personnel (S) détruit la confiance.
3. **Robert Cialdini, réciprocité** (*Influence*, 1984) : on rend ce qu'on a reçu. Ici, la réciprocité passe par des services professionnels et des recommandations justifiées, **jamais** par une contrepartie financière ou un avantage caché.

Le cadre déontologique et RGPD (`references/deontologie-rgpd.md`) prime sur ces méthodes : quand une tactique de réseau entre en tension avec le Code de déontologie, la tactique est abandonnée.

## Procédure

### Étape 1 — Partir des recommandations réelles
- **Objectif** : savoir qui recommande déjà l'agence, et pour quels projets.
- **Actions** : pour les derniers projets signés et les demandes récentes, relever la source déclarée par le client. Regrouper par famille. Repérer les « prescripteurs dormants » (une recommandation, jamais remerciés).
- **Règles** : une source non relevée reste « inconnue », jamais déduite. Si plus de la moitié des signatures vient d'une seule personne, le signaler comme risque de dépendance.
- **Terminé quand** : un tableau source → nombre de demandes → nombre de signatures est rempli à partir des données de l'utilisateur, avec les inconnues comptées.

### Étape 2 — Cartographier les familles de prescripteurs
- **Objectif** : lister qui croise le futur client avant l'architecte.
- **Actions** : partir de la carte de `references/cadre.md` (section 3) ; pour chaque famille, noter le **moment** où elle rencontre le client (achat du bien, financement, succession, devis travaux, projet de cuisine, division foncière…) et le type de client concerné.
- **Règles** : écarter les familles qui ne croisent pas la cible déclarée (ex. promoteurs pour une agence 100 % particuliers). Pour l'acheteur public, il n'y a pas de prescripteur : renvoyer vers `repondre-marche-public`.
- **Terminé quand** : 4 à 8 familles sont retenues, chacune avec son moment de contact et son type de client.

### Étape 3 — Contrôler l'indépendance avant de noter
- **Objectif** : écarter d'emblée ce qui exposerait l'architecte.
- **Actions** : pour chaque famille et chaque prescripteur nommé, appliquer le **filtre déontologique** de `references/deontologie-rgpd.md` (section 2) : flux d'argent, lien d'intérêt, promesse de désigner une entreprise, partage d'informations clients.
- **Règles** : tout schéma où l'agence **reçoit** une somme ou un avantage d'une entreprise, d'un fournisseur ou d'un cuisiniste qu'elle recommande ou dont elle analyse les offres → exclu (Code de déontologie, art. 3, 8, 13 et 46, version consolidée au 21 juillet 2026). Tout schéma où l'agence **verse** une commission à un apporteur → non recommandé ; le skill n'en propose pas et renvoie vers le conseil régional de l'Ordre si l'utilisateur insiste. Un lien d'intérêt non déclaré → partenariat suspendu jusqu'à la déclaration (loi 77-2, art. 18 ; Code, art. 15 et 29).
- **Terminé quand** : chaque famille porte la mention « compatible », « compatible sous conditions (lesquelles) » ou « exclue ».

### Étape 4 — Noter et prioriser
- **Objectif** : choisir où passer les premières heures.
- **Actions** : noter les prescripteurs ou familles avec la **grille de priorisation** (`references/cadre.md`, section 4) : volume de clients cibles croisés, précocité dans le projet, adéquation avec les projets visés, relation existante, coût de la relation en temps, et le critère éliminatoire « indépendance ».
- **Règles** : à score égal, préférer la relation existante (la visibilité est déjà acquise). Retenir au plus 15 prescripteurs actifs pour 4 heures par mois ; au-delà, le suivi ne sera pas tenu.
- **Terminé quand** : une liste courte classée A (priorité), B (entretien), C (veille) existe, avec le score de chacun.

### Étape 5 — Définir l'échange de valeur par famille
- **Objectif** : répondre à la question du prescripteur : « qu'est-ce que j'y gagne, et quel risque je prends en vous recommandant ? ».
- **Actions** : pour chaque famille retenue, remplir le tableau d'échange de valeur (`references/cadre.md`, section 5) : bénéfice pour le prescripteur, bénéfice pour son client, preuve que l'agence peut apporter, ce qui est exclu.
- **Règles** : le bénéfice doit être professionnel et vérifiable (réponse rapide sur une faisabilité, dossier de permis complet, estimation de travaux pour un dossier de financement, références montrables). Pas de cadeau de valeur, pas de rétrocession, pas de promesse d'attribuer un lot. Un service gratuit rendu au prescripteur reste borné (durée, contenu) et n'engage pas l'agence sur un avis qu'elle n'a pas pu fonder.
- **Terminé quand** : chaque famille A et B a un échange de valeur écrit, sans flux financier.

### Étape 6 — Rédiger les messages
- **Objectif** : obtenir un premier échange, pas une recommandation immédiate.
- **Actions** : adapter les modèles de `references/messages-types.md` : premier contact (courriel ou LinkedIn), script d'appel de 2 minutes, proposition de rencontre, remerciement après recommandation, retour d'information au prescripteur.
- **Règles** : un message = une demande (un rendez-vous de 20 minutes, une visite de chantier). Mentionner un fait précis lié au prescripteur. Aucun dénigrement d'un confrère ou d'un concurrent (Code, art. 18 et 19). Le retour d'information sur un projet recommandé respecte le **secret professionnel** (Code, art. 14) : avec l'accord du client, ou en termes génériques (« nous avons pu échanger, merci »).
- **Terminé quand** : chaque famille A a au moins un message d'approche et un message de remerciement prêts, vouvoiement compris.

### Étape 7 — Fixer le rythme et la fiche de suivi
- **Objectif** : faire passer chaque prescripteur de V à C à R (VCP) par des contacts réguliers.
- **Actions** : proposer un rythme par classe (A, B, C) que l'utilisateur ajuste selon son temps ; prévoir des « prétextes utiles » (réception de chantier, nouvelle référence, changement de règle d'urbanisme locale vérifié). Construire la fiche de suivi aux colonnes de `references/modele-livrable.md`.
- **Règles** : le rythme est une proposition du skill, pas une norme. La fiche ne contient que des données professionnelles nécessaires ; mentions d'information et droit d'opposition prévus dès le premier message ; durée de conservation fixée (`references/deontologie-rgpd.md`, section 3).
- **Terminé quand** : la fiche de suivi est prête, avec les statuts V / C / R et la prochaine action datée pour chaque prescripteur A.

### Étape 8 — Prévoir la mesure
- **Objectif** : savoir dans six mois quels prescripteurs apportent des demandes qualifiées et des signatures.
- **Actions** : définir 3 indicateurs calculés à partir des données de l'agence (demandes par source, signatures par source, honoraires signés par source) et la date de revue.
- **Règles** : aucun objectif chiffré présenté comme norme du secteur ; seulement des objectifs fixés par l'utilisateur. L'analyse détaillée relève de `analyser-ventes-agence`.
- **Terminé quand** : la section « Mesure » du livrable indique quoi relever, où, et quand le revoir.

### Mode revue (réseau existant)
Si l'agence a déjà des prescripteurs suivis : reprendre la fiche de suivi, recalculer les scores (étape 4) avec les recommandations réellement reçues, repasser le filtre d'indépendance (étape 3) sur chaque relation, puis ajuster classes et rythme. Un prescripteur A sans aucune demande depuis deux revues redescend en B, sauf raison connue.

### Mode interactif
Si l'utilisateur préfère avancer pas à pas : une étape par message, résumé avant la suivante, contestation des réponses faibles (« il nous enverra sûrement des clients » sans fait observé). Ne pas imposer ce mode quand le brief est complet.

## Questions bloquantes types

À adapter et à poser en un seul message, seulement si le brief n'y répond pas :
1. Êtes-vous architecte inscrit à l'Ordre (ou société d'architecture), architecte d'intérieur, maître d'œuvre ?
2. Sur vos 10 à 30 derniers projets signés, qui vous a recommandé (même approximativement) ?
3. Quels projets voulez-vous davantage (type, taille, clients, zone) ?
4. Avez-vous un lien familial, financier ou salarié avec une entreprise du bâtiment ou un fournisseur ?
5. Combien d'heures par mois pouvez-vous réellement consacrer au réseau ?

## Ce que le skill refuse de produire

- Un barème de commissions, de rétrocessions ou de « cadeaux d'apport ».
- Un accord d'échange de clients avec une entreprise comportant une promesse d'attribution.
- Un message qui compare l'agence à un confrère nommé ou qui le dénigre.
- Une fiche de suivi contenant des informations sur les projets des clients recommandés.
- Une liste de prescripteurs « trouvés en ligne » présentée comme vérifiée sans URL ni date.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| L'agence recevrait une somme ou un avantage d'une entreprise, d'un fournisseur, d'un cuisiniste | Exclu (art. 3, 8, 13, 46) — proposer un échange non financier |
| Le prescripteur demande une commission | Ne pas la proposer ; expliquer le cadre ; renvoyer vers le conseil régional de l'Ordre pour toute question |
| Une entreprise propose « on se renvoie les clients » | Possible seulement sans engagement d'attribution : l'avis sur ses offres reste objectif (art. 3) et la mise en concurrence décidée avec le client |
| Lien de parenté, participation ou salariat avec une entreprise du bâtiment | Vérifier la déclaration à l'Ordre et l'information du client (art. 15, 29) avant toute action |
| L'utilisateur n'est pas architecte inscrit | Signaler que le Code de déontologie ne s'applique pas tel quel ; garder la transparence envers le client et le droit commun |
| Plus de 50 % des signatures viennent d'une seule personne | Risque de dépendance : 2 familles nouvelles en priorité A |
| Moins de 4 heures par mois | 5 prescripteurs A maximum, pas de classe B active |
| Le prescripteur veut des nouvelles d'un projet recommandé | Accord du client d'abord (secret, art. 14) |
| Adresse de contact générique (contact@, info@) | Règles de prospection B2B nominative non applicables, mais rester sobre et identifiable |

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. Aucun flux d'argent ni avantage entre l'agence et un prescripteur, dans un sens comme dans l'autre ; chaque famille porte son statut déontologique.
2. Les articles du Code de déontologie cités correspondent à la version consolidée vérifiée (`references/deontologie-rgpd.md`) ; sinon « à vérifier ».
3. Aucun prescripteur, chiffre ou résultat inventé ; les structures nommées viennent de l'utilisateur ou sont vérifiées en ligne (URL + date).
4. La fiche de suivi prévoit information, opposition et durée de conservation.
5. Aucun message ne dénigre un confrère ni ne révèle d'information couverte par le secret.

## Intégrité des données

- Séparer **observé** (source + date), **déclaré** (par l'utilisateur), **hypothèse**, **recommandation**.
- Vérifier en ligne toute entité nommée et tout chiffre déterminant ; noter URL et date de consultation.
- Écrire « à relever » plutôt qu'un chiffre plausible. Jamais de source, de citation ou de référence inventée ; une note de bas de page ne légitime pas une donnée inventée.
- Garder hors de tout document partagé les données internes (honoraires, marges, données personnelles des clients).
- Préparer n'est pas envoyer : aucun message n'est envoyé, aucun contact n'est ajouté à un outil sans validation de l'utilisateur.

## Limites

- Ne tranche pas un cas déontologique douteux : seul le conseil régional de l'Ordre peut l'éclairer ; un avocat pour le contentieux.
- Ne fait pas la réponse à une demande reçue : `repondre-demande-entrante`, puis `qualifier-demande-projet` et `preparer-premier-rendez-vous`.
- Ne fabrique pas les preuves à montrer aux prescripteurs : `valoriser-references`.
- Ne traite pas la commande publique : `repondre-marche-public`.
- Ne mesure pas la performance des sources dans le détail : `analyser-ventes-agence`.
- Pour une séquence de courriels à grande échelle et ses règles CNIL : `creer-sequences-email-marketing` (série marketing).
