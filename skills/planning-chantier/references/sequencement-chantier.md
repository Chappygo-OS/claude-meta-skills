# Séquencement d'un chantier — repères pour ordonnancer les lots

Repères de maîtrise d'œuvre pour reconstituer l'enchaînement des travaux et
proposer des durées **quand les pièces du projet ne les donnent pas**. Ce ne
sont pas des règles : l'ordre réel dépend du système constructif, du
découpage en lots du marché, du phasage et des entreprises. Toute valeur tirée
de ce document est une **hypothèse** à inscrire dans `hypotheses` du
`config.json` et à faire valider par l'utilisateur.

## 0. Ce qu'il faut savoir avant de séquencer

Demander (ou lire dans les pièces) :
- **Neuf, extension ou réhabilitation / rénovation** — l'ordre diffère fortement (§ 1 et § 2).
- **Système constructif** : maçonnerie / béton, ossature bois, structure métallique, toiture en pente (charpente + couverture) ou toiture-terrasse (étanchéité).
- **Type d'opération** : maison individuelle, logements collectifs, ERP, tertiaire, équipement — et site occupé ou non.
- **Découpage** : lots séparés (numéros et intitulés du marché), entreprise générale, ou macro-lots. Utiliser la numérotation du marché, jamais une numérotation type.
- **Période de préparation** prévue au marché (études d'exécution, visas, approvisionnements) avant les travaux.

## 1. Ordre technique de principe — construction neuve

Logique « du gros au fin », avec deux jalons qui conditionnent le second œuvre
(hors d'eau, hors d'air).

1. **Préparation / installation de chantier** (clôture, base vie, panneau) — présente sur toute la durée ; repli en fin de chantier.
2. **Terrassement / VRD préalable** : décapage, fouilles, réseaux enterrés, attentes.
3. **Gros œuvre / structure** : fondations → dallage ou plancher bas → structure verticale → planchers / chaînages. → *jalon : fin du gros œuvre / clos structurel*.
4. **Toiture** :
   - en pente : charpente puis couverture + zinguerie + évacuations EP ;
   - toiture-terrasse : étanchéité (souvent dès la dalle haute coulée).
   → **jalon : HORS D'EAU**.
5. **Menuiseries extérieures** + occultations (et façades / bardage selon le projet). → **jalon : HORS D'AIR** (bâtiment clos).
6. **Second œuvre** (après hors d'air) :
   - réseaux en attente (électricité, plomberie, CVC, ventilation) **avant** fermeture des cloisons et doublages ;
   - cloisons / doublages / isolation ;
   - plafonds (après passage des réseaux en plafond) ;
   - chapes, menuiseries intérieures ;
   - revêtements de sols durs (carrelage) et faïences ;
   - peinture / revêtements muraux ;
   - sols souples (en général après peinture) ;
   - finitions techniques : appareillage, équipements sanitaires, émetteurs, mise en service, essais.
7. **Ascenseur, équipements spécifiques** selon délais d'approvisionnement.
8. **VRD de finition / aménagements extérieurs** : voirie, bordures, espaces verts.
9. **Nettoyage** de fin de chantier.
10. **OPR, puis réception** (prononcée par le maître d'ouvrage) ; levée des réserves ensuite.

Variantes à respecter : en ossature bois ou métal, la structure, la toiture et
les menuiseries s'enchaînent plus vite et le hors d'air arrive plus tôt ; en
préfabrication, le chemin critique passe souvent par les études et la
fabrication en atelier.

## 2. Ordre technique de principe — réhabilitation / rénovation

1. **Diagnostics préalables** à obtenir avant tout démarrage : repérage amiante avant travaux et, selon l'âge et l'usage du bâtiment, plomb ou autres — en cas de présence, prévoir le désamiantage (entreprise certifiée, plan de retrait, délais réglementaires de transmission) **avant** démolitions. Ne pas estimer ces délais sans les pièces : `[à préciser]`.
2. **Installation de chantier, protections**, et en site occupé : phasage, cloisonnement, accès séparés.
3. **Curage / dépose / démolitions**.
4. **Confortements et reprises structurelles** (étaiement, reprises en sous-œuvre, ouvertures dans murs porteurs, renforcement de planchers) — souvent sur le chemin critique.
5. **Clos et couvert** : couverture / étanchéité, menuiseries extérieures, façades / ITE.
6. **Second œuvre et lots techniques** dans le même ordre qu'en neuf (§ 1, point 6), en tenant compte des existants conservés.
7. **Nettoyage, OPR, réception** — éventuellement par phases si le marché prévoit des réceptions partielles.

Les aléas de découverte (réseaux, structure, pollution) sont plus fréquents :
provisionner une marge et l'écrire dans les hypothèses.

## 3. Antériorités classiques (qui attend quoi)

- Toiture **après** structure prête à la recevoir.
- Menuiseries extérieures **après** hors d'eau (et appuis / tableaux prêts).
- Cloisons et second œuvre **après** hors d'air.
- Réseaux en attente **avant** fermeture des doublages / cloisons (sinon reprise).
- Plafonds **après** passage des réseaux en plafond.
- Carrelage / faïence **avant** peinture de finition, sols souples **après** peinture (usage courant, à adapter).
- Appareillage et mise en service **en fin**, après peinture.
- VRD de finition **après** les phases lourdes (éviter de dégrader les abords).

## 4. Lots souvent scindés en plusieurs interventions

- **Lots techniques (électricité / plomberie / CVC)** : 1ʳᵉ passe (réseaux en attente, incorporations dans le gros œuvre si besoin) + 2ᵉ passe (appareillage, finitions, mise en service).
- **VRD** : terrassement / réseaux au début, voirie / espaces verts à la fin.
- **Menuiseries intérieures** : huisseries posées avec les cloisons, portes et habillages en finition.

Le contenu exact de chaque lot dépend du CCTP : le vérifier (ex. le carrelage
peut être un lot propre ou rattaché à un autre lot selon le marché).

## 5. Ordres de grandeur (seulement à défaut de données du projet)

Ne pas présenter ces fourchettes comme des durées de référence : elles varient
avec la surface, le système constructif, l'effectif des entreprises, les
approvisionnements et la saison. Les utiliser uniquement pour une première
esquisse, les inscrire dans `hypotheses` et demander leur validation.

| Opération (ordre de grandeur, hors préparation) | Durée indicative de travaux |
|-------------------------------------------------|-----------------------------|
| Petite extension, rénovation d'un logement | quelques semaines à ~4 mois |
| Maison individuelle neuve | ~6 à 12 mois |
| Petit bâtiment neuf (ERP / tertiaire de quelques centaines de m²) | ~6 à 12 mois |
| Opération plus importante (logements collectifs, R+2 et plus) | souvent > 12 mois |

Les durées par lot doivent venir en priorité des devis, des marchés (délais
d'exécution par lot), de l'OPC ou des entreprises.

## 6. Contraintes calendaires à toujours interroger

- **Congés et fermetures** : beaucoup d'entreprises du bâtiment ferment quelques semaines en été (souvent en août) et pendant les fêtes de fin d'année ; les dates varient selon les entreprises et les régions → **demander**, ne pas supposer. Marquer les semaines confirmées dans `conges`.
- **Intempéries** : gros œuvre, toiture, façades et VRD sont sensibles (gel, pluie, vent). Provisionner une marge si le planning traverse l'hiver, et l'écrire dans les hypothèses. Le nombre de jours d'intempéries contractuels relève du marché (`[à préciser]`).
- **Jours fériés** (métropole) : 1ᵉʳ janvier, lundi de Pâques, 1ᵉʳ mai, 8 mai, Ascension, lundi de Pentecôte, 14 juillet, 15 août, 1ᵉʳ novembre, 11 novembre, 25 décembre ; en Alsace-Moselle s'ajoutent le Vendredi saint et le 26 décembre ; jours fériés spécifiques en outre-mer.
- **Délais d'approvisionnement** : menuiseries sur mesure, charpente / structure préfabriquée, ascenseur, équipements techniques — demander les délais aux entreprises et décaler la pose en conséquence.
- **Site occupé** (logement habité, ERP ou bureaux en activité) : phasage, interventions bruyantes en horaires contraints, maintien des accès et de la sécurité incendie.
- **Ordre ou délais imposés par le marché**, coactivité, contraintes de voisinage ou de voirie (arrêtés d'occupation du domaine public).
- **Contrôles et mises en service** : essais, attestations et visites réglementaires éventuelles (ex. attestation de conformité électrique pour la mise en service d'une installation neuve ; commission de sécurité pour un ERP avant ouverture) — à placer avant la date d'usage visée.

## 7. Jalons à faire figurer (selon le projet)

- Démarrage du chantier (`cle`).
- Fin du gros œuvre / de la structure (`cle`).
- Hors d'eau (`cle`) — en neuf ou si la toiture est reprise.
- Hors d'air (`cle`).
- Semaines fermées (`conges`).
- OPR et réception (`reception`) — la date de réception est une décision du maître d'ouvrage : la noter « prévisionnelle ».

## 8. Cas « dossier de consultation » (DCE)

Si la source est un CCTP / DPGF de consultation, les **entreprises ne sont pas
encore désignées** : renseigner « À désigner » dans la colonne *Entreprise* et
le signaler dans les hypothèses. Les noms et durées seront mis à jour dès la
signature des marchés.
