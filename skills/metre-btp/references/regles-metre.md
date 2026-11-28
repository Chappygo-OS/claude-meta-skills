# Règles de métré par ouvrage

Règles de calcul à appliquer à la lecture des plans. Elles valent pour tout type de bâtiment (logement, ERP, tertiaire) et toute opération (neuf, réhabilitation, aménagement). Quand le CCTP, la DPGF ou le mode de métré imposé par la consultation fixe une autre règle, **c'est lui qui s'applique** : le signaler dans l'onglet HYPOTHÈSES.

## Principes généraux

- **Aucune valeur par défaut.** Hauteurs, finitions, épaisseurs, types de cloisons et convention de déduction viennent des plans, du CCTP ou de l'utilisateur. À défaut : hypothèse numérotée (H-n) proposée et validée, ou statut À CONFIRMER.
- **Une ligne = un ouvrage, un local, une unité.** Ne pas mélanger deux finitions ou deux hauteurs sur une même ligne.
- **Cotes avant mesure graphique.** Une cote écrite prime toujours sur une mesure prise sur l'image. La mesure graphique n'est admise que sur un plan à l'échelle fiable (échelle graphique ou cote de contrôle vérifiée) et reste en statut MESURÉ À L'ÉCHELLE.
- **Contrôle d'échelle.** Avant toute mesure graphique, mesurer une cote connue et comparer ; signaler l'écart constaté.

## Surfaces de locaux

- Relever la surface annotée de chaque local et **noter de quelle surface il s'agit** si le plan l'indique (surface habitable, surface utile, surface de plancher, surface au sol). Ces surfaces ne sont pas équivalentes :
  - la surface habitable (art. R156-1 du code de la construction et de l'habitation) exclut notamment les parties de locaux d'une hauteur inférieure à 1,80 m et déduit murs, cloisons, marches et cages d'escalier, gaines, embrasures de portes et de fenêtres ;
  - une surface à revêtir peut donc différer de la surface annotée (combles, sous-pentes, embrasures, emprise des gaines, placards).
- Si aucune surface n'est annotée : la calculer à partir des cotes intérieures (statut CALCULÉ, formule en observation), sinon À CONFIRMER.
- Contrôle : somme des locaux vs surface totale du niveau ; signaler l'écart et sa cause probable (circulations oubliées, gaines, surface de nature différente).

## Démolition / dépose

- Identifier les ouvrages à démolir **d'après la légende du plan**. Le code couleur courant en France (jaune = à démolir, rouge = à construire) n'est pas universel : sans légende, demander.
- Cloisons démolies : ml lus/mesurés × hauteur existante réelle (relevée ou communiquée) → m². Sans hauteur : ml seulement, m² À CONFIRMER.
- Distinguer la nature de l'ouvrage si elle est indiquée (cloison légère, maçonnerie, élément porteur). Un élément porteur à démolir est signalé en observation : il relève d'une étude structure, pas du seul métré.
- Déposes d'équipements (sanitaires, portes, revêtements) : comptées à l'unité ou au m² selon le plan existant.

## Cloisons et doublages

- Unité : m² **mesurés sur une seule face** (ml d'axe × hauteur de la cloison). Les finitions des deux faces sont comptées dans les lots Peintures / Revêtements muraux, local par local.
- Hauteur : selon le CCTP ou l'utilisateur — jusqu'en sous-face de dalle (cas fréquent quand une performance acoustique ou coupe-feu est exigée) ou arrêtée sous faux-plafond (avec ou sans complément acoustique dans le plénum). Ne jamais choisir à la place de l'utilisateur.
- Les cloisons de types différents (épaisseur, ossature, parement, performance) sont sur des lignes distinctes, uniquement si le type est indiqué sur le plan ou au CCTP ; sinon « type à définir ».
- **Doublages (dont isolation thermique par l'intérieur)** : ml des murs donnant sur l'extérieur ou sur un local non chauffé, **mesurés sur la face intérieure, local par local**, × hauteur du doublage. Ce n'est pas le périmètre extérieur du bâtiment. Les retours en tableaux de baies, s'ils sont traités, forment une ligne séparée en ml ou m².
- Vides (baies, portes) : appliquer la convention de déduction retenue (voir plus bas).

## Convention de déduction des vides

Les règles de déduction des ouvertures varient selon les modes de métré, les corps d'état et les CCTP (seuil de surface au-delà duquel on déduit, prise en compte ou non des tableaux). Il n'existe pas de règle unique applicable à tous les projets.

- Demander la convention à l'utilisateur (ou la lire dans le CCTP / la DPGF).
- À défaut, présenter **la quantité brute** (vides non déduits) **et, sur une ligne séparée en négatif, la surface des vides**, avec la liste des baies concernées et leurs dimensions. L'utilisateur ou l'économiste applique ensuite le seuil de son choix.
- Ne jamais appliquer silencieusement un seuil.

## Peintures et revêtements muraux

- Surface murale d'un local = linéaire développé des parois du local × **hauteur réellement traitée**, vides selon la convention retenue.
- Hauteur traitée : jusqu'au plafond fini, ou jusqu'au faux-plafond (éventuellement avec un léger dépassement si le CCTP le prévoit) quand il y en a un. Ce n'est **pas** la hauteur dalle à dalle quand un faux-plafond masque le haut des murs.
- Déduire les zones recevant un autre revêtement (faïence, crédence, lambris) : la faïence est comptée en Revêtements muraux sur sa hauteur propre, lue au plan ou au carnet de finitions.
- Chaque face d'une cloison est comptée dans le local qu'elle borde.
- Peinture de plafond : uniquement les plafonds peints (plâtre, plaques, béton) ; un faux-plafond en dalles finies n'est pas peint.

## Plafonds et faux-plafonds

- Le type de plafond vient du plan de plafonds, de la légende ou du CCTP — **jamais du type de pièce**. Sans information : « type à définir ».
- Surface = emprise réelle du plafond concerné dans le local, en général égale à la surface au sol, moins les zones sans faux-plafond (trémies, zones conservées, retombées) si le plan les montre.
- Les locaux humides peuvent nécessiter un parement adapté : le signaler comme point à vérifier au CCTP, sans l'imposer.

## Sols

- Surface par revêtement = **surface au sol des locaux concernés**, calculée local par local. Ce n'est pas la somme des plafonds : les emprises diffèrent (gaines, placards, trémies, zones sans faux-plafond, emmarchements, sous-pentes).
- Le revêtement vient du plan, de la légende, du carnet de finitions ou de l'utilisateur. Sans information : « revêtement à définir ».
- Préparations de support (ragréage, chape, dépose de l'existant) : lignes séparées, seulement si prévues ou demandées.
- **Plinthes** : ml = périmètre du local − largeurs des passages de portes ; exclure les murs revêtus de faïence jusqu'au sol si c'est le cas.
- Seuils et barres de transition : à l'unité, entre deux revêtements différents, si demandés.

## Portes et menuiseries intérieures

- Relever la dimension annotée de **chaque** porte (ex. « 83×204 » : largeur nominale × hauteur, en cm). Ne pas déduire la largeur du type de local ni d'une autre porte.
- Regrouper ensuite par dimension et par type (battante simple, double, coulissante, à galandage, châssis vitré) pour le récapitulatif.
- Caractéristiques particulières (coupe-feu, acoustique, oculus, serrure spécifique) : seulement si elles sont indiquées sur le plan ou au CCTP.
- Cote illisible : ligne avec « dim. à confirmer », statut À CONFIRMER.

## Menuiseries extérieures

- Compter sur les plans de niveau **et** croiser avec les façades et les coupes si elles sont fournies.
- Dimensions (largeur × hauteur) seulement si annotées ; sinon « dim. à confirmer ». Une mesure graphique sur façade reste en statut MESURÉ À L'ÉCHELLE.
- Nature (fenêtre, porte-fenêtre, châssis fixe, porte d'entrée) et matériau seulement si indiqués.

## Sanitaires, équipements, électricité, CVC

- Compter unité par unité ce qui est **représenté** sur les plans (WC, lavabos, douches, éviers, appareils, prises, luminaires, unités intérieures…).
- Ne pas ajouter d'équipements « habituels » non dessinés ; s'ils semblent manquer, le signaler comme question.
- Réseaux (alimentation, évacuation, câblage, gaines) : non quantifiables sur un plan d'architecte en général → les mentionner en « à définir par le BET ou l'entreprise », sans quantité inventée.

## Mobilier et agencement

- Plans de travail, banquettes, rangements, habillages : relevés local par local, en ml (ou en u pour les éléments unitaires), avec la désignation lue sur le plan.
- Ne pas confondre un mobilier fixe (à métrer) et un mobilier mobile figuré pour l'aménagement (à exclure sauf demande).
