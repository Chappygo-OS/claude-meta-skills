# Séquencement d'un chantier — repères pour ordonnancer les lots

Document de référence à lire pour reconstituer l'enchaînement des travaux et
estimer les durées. À adapter au projet : ce sont des repères de maîtrise
d'œuvre, pas des règles figées. Les durées dépendent fortement de la taille et
de la complexité du projet.

## 1. Ordre technique de principe (bâtiment neuf)

L'enchaînement suit la logique « du gros au fin », avec deux jalons structurants
(hors d'eau, hors d'air) qui conditionnent le démarrage du second œuvre.

1. **Installation de chantier** (clôture, base vie, panneau) — présente sur
   toute la durée. Repli en fin de chantier.
2. **VRD / terrassement préalable** : décapage, fouilles en masse, réseaux
   humides sous bâtiment, attentes. (Le VRD se termine par les finitions :
   voirie, bordures, espaces verts, en fin de chantier.)
3. **Gros œuvre** : fondations → dallage → élévations / structure verticale →
   structure horizontale / chaînages. → *jalon : fin du gros œuvre*.
4. **Charpente** (bois ou métal).
5. **Couverture** + zinguerie + évacuations EP. → **jalon : HORS D'EAU**.
6. **Menuiseries extérieures** (pose) + occultations. → **jalon : HORS D'AIR**
   (le bâtiment est clos : le second œuvre peut démarrer à l'abri).
7. **Second œuvre** (après hors d'air) :
   - Réseaux en attente : électricité, plomberie, chauffage, VMC — **avant**
     fermeture des cloisons/doublages.
   - Cloisons / doublages / isolation.
   - Plafonds suspendus.
   - Menuiseries intérieures (blocs-portes, habillages).
   - Carrelages / faïences, puis chapes/sols souples.
   - Peinture / revêtements muraux (toile de verre).
   - Finitions techniques : appareillage électrique, pose des sanitaires,
     radiateurs, mise en service, essais (CONSUEL pour l'électricité).
8. **VRD de finition** : voirie, bordures, emmarchements, espaces verts.
9. **Nettoyage** de fin de chantier (tous lots).
10. **OPR / Réception (AOR)** puis levée des réserves.

## 2. Antériorités classiques (qui attend quoi)

- Charpente **après** gros œuvre (murs/arase prêts).
- Couverture **après** charpente.
- Menuiseries extérieures **après** hors d'eau (et appuis/maçonnerie prêts).
- Cloisons et second œuvre **après** hors d'air.
- Réseaux en attente **avant** fermeture des doublages/cloisons (sinon reprise).
- Carrelage/faïence **avant** peinture (protéger, puis peindre).
- Plafonds **après** passage des réseaux en plafond.
- Appareillage et mise en service **en toute fin**, après peinture.
- VRD finition **après** hors d'air (éviter de dégrader les abords en phase GO).

## 3. Lots fréquemment scindés en plusieurs interventions

- **Lot technique (élec / plomberie / CVC)** : 1ʳᵉ passe (réseaux en attente) +
  2ᵉ passe (appareillage, finitions, mise en service).
- **Lot gros œuvre** : gros œuvre en début, carrelages/faïences en finitions
  (souvent un sous-article du même lot).
- **VRD** : terrassement/réseaux au début, voirie/espaces verts à la fin.

## 4. Durées indicatives (à confirmer par l'OPC / les entreprises)

Pour un **petit bâtiment** (logement, extension, 1–2 classes, ~100–250 m²) :

| Poste | Durée indicative |
|-------|------------------|
| Installation | 1 sem. (puis présence continue) |
| Terrassement / VRD préalable | 1–2 sem. |
| Fondations | 1–2 sem. |
| Dallage | 1 sem. |
| Élévations / structure | 2–3 sem. |
| Charpente | 1–2 sem. |
| Couverture | 1–2 sem. |
| Menuiseries extérieures | 1–2 sem. |
| Cloisons / doublages / isolation | 2–3 sem. |
| Réseaux techniques (1ʳᵉ passe) | 2–3 sem. |
| Plafonds | 1–2 sem. |
| Menuiseries intérieures | 1–2 sem. |
| Carrelage / faïence | 1–2 sem. |
| Peinture / toile de verre | 2–3 sem. |
| Finitions techniques (2ᵉ passe) | 1–2 sem. |
| VRD finition | 1–3 sem. |
| Nettoyage + réception | 1–2 sem. |

Total typique : **~4 à 6 mois** (16–24 semaines calendaires) pour ce gabarit.
Pour un projet plus grand (R+1/R+2, ERP, plusieurs centaines de m²), augmenter
chaque poste et compter **8–14 mois**.

## 5. Contraintes calendaires à toujours interroger

- **Congés du bâtiment** : en France, fermeture quasi générale ~2 à 3 semaines
  en **août** (souvent semaines 32–34). À provisionner dès qu'un démarrage
  estival est annoncé — marquer ces semaines en pause (`conges`).
- **Période hivernale / intempéries** : gros œuvre, couverture et VRD sensibles
  (gel, pluie). Provisionner des aléas si le planning traverse décembre–février.
- **Jours fériés** : 1ᵉʳ janv., lundi de Pâques, 1ᵉʳ et 8 mai, Ascension,
  Pentecôte, 14 juillet, 15 août, 1ᵉʳ et 11 nov., 25 déc.
- **Délais d'approvisionnement longs** : menuiseries alu/bois sur mesure,
  charpente, ascenseur, équipements spécifiques — commander tôt, parfois 8–12
  semaines. À refléter par un décalage de la pose.
- **Site occupé** : école/ERP en activité, logement habité → phasage,
  interventions hors présence du public, nuisances (bruit, poussière).
- **Ordre imposé par le marché** ou contraintes de coactivité entre entreprises.

## 6. Jalons à faire figurer

- Démarrage du chantier (type `cle`).
- Fin du gros œuvre (`cle`).
- Hors d'eau (`cle`).
- Hors d'air (`cle`).
- Congés / fermeture éventuelle (`conges`).
- Réception – AOR (`reception`).

## 7. Cas « dossier de consultation » (DCE)

Si la source est un CCTP/DPGF de consultation, les **entreprises ne sont pas
encore désignées** : renseigner « À désigner » dans la colonne *Entreprise* et
le signaler dans la notice. Les noms seront ajoutés dès réception des
devis/marchés.
