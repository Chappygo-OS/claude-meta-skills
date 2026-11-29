# Cadre — intérieur d'ambiance

État au 29/11/2026. Sources indiquées pour chaque fait ; « à vérifier » quand le benchmark ne l'a pas confirmé. Ce document n'est pas un avis juridique.

## 1. Deux modes

| Mode | Base | Ce qui est figé | Ce qui change | Risque principal |
|---|---|---|---|---|
| **A — planche d'ambiance → vue** | Capture de maquette (vue blanche), perspective, photo de pièce vide | Volumes, ouvertures, hauteur, point de vue | Matières, mobilier, lumière, décoration | Le modèle « complète » la pièce : ouverture ajoutée, plafond plus haut, pièce agrandie |
| **B — restylage d'une photo** | Photo d'une pièce existante | Tout ce qui est structurel et réel : murs, ouvertures, radiateurs, poutres, sol si conservé | Revêtements, mobilier, luminaires | Dérive des dimensions, éléments techniques effacés, image prise pour l'état futur réel |

## 2. Faits outils (benchmark du 29/11/2026)

| Fait | Source |
|---|---|
| Nano Banana 2.1 : jusqu'à 14 images d'entrée, dont jusqu'à 10 objets et 4 personnages ; Nano Banana Pro : 6 objets, 5 personnages, 3 références de style | aistudio.google.com, docs image-generation (consultées le 29/11/2026) |
| Gabarits Google : « modifie uniquement [élément]… garde tout le reste exactement identique » ; transfert de style « en préservant la composition d'origine » ; décrire aussi en mots les détails critiques | idem |
| La sortie Nano Banana garde par défaut le ratio de l'entrée | idem |
| OpenAI : numéroter chaque image et lui donner un rôle (palette, texture, médium), dire comment elles se combinent ; une modification par tour ; répéter les invariants ; recomposer pour des pixels identiques | developers.openai.com, guide image-prompting GPT Image 2.5/2.6 |
| ChatGPT Images 2.6 : images de référence enregistrées réutilisables ; annotations ; outil Sélection pas toujours précis | testingcatalog.com (05/11/2026) ; openai.com (04/11/2026) ; help.openai.com/en/articles/11084440 |
| Nombre maximal d'images d'entrée côté OpenAI non publié | developers.openai.com (**à vérifier**) |
| Restylage intérieur : Nano Banana 2.1 recommandé (multi-références, « change only… ») ; ChatGPT à égalité sur le remplacement de matériaux | Synthèse bench modèles ; desktoparchitect.com (13/06/2026) — confiance moyenne, tests sur des versions antérieures (NB2/Pro, GPT Image 2) |

## 3. Faiblesses connues en intérieur

| Faiblesse | Source | Parade |
|---|---|---|
| Dimensions et hauteurs sous plafond modifiées, fenêtres et portes déplacées ou redimensionnées, murs retirés, mobilier qui ne tient pas | Forum Chief Architect (chieftalk.chiefarchitect.com, sujet 45722) | Liste de conservation + repère d'échelle + contrôle |
| Produits de marque qui apparaissent | Bench marché, cas d'usage « intérieur » | Exclure les marques dans le prompt, recadrer les logos des références |
| Mobilier flottant, cadres de porte déformés | Maverickframe, « AI Rendering Reality Check 2026 » (lu via résumé secondaire) | Contrôle de passe |
| Erreurs de comptage d'éléments répétés | fal.ai (06/05/2026) | Compter ouvertures, suspensions, chaises |
| Dérive au fil des tours | Guide OpenAI | Repartir de la dernière image validée ; recomposer |
| Effets de bord (couleur, légendes non demandées, logos repris des références) | meltflexai.com (21/10/2026) | Une modification par passe ; « aucun texte » ; références recadrées |

## 4. Grille de plausibilité du mobilier

| Critère | Comment vérifier | Plausible si |
|---|---|---|
| Échelle verticale | Hauteur apparente du meuble rapportée à la hauteur de porte mesurée sur la base | Cohérente avec la dimension déclarée du meuble |
| Échelle horizontale | Longueur du meuble rapportée à la largeur d'une ouverture connue | Cohérente avec la dimension déclarée |
| Circulations | Passages devant portes, fenêtres, plan de travail | Conformes aux largeurs fixées avec le client (aucune norme imposée par ce skill ; l'accessibilité relève d'une étude dédiée) |
| Contact | Pieds au sol, meubles adossés, rien ne traverse un mur | Aucun meuble flottant ni traversant |
| Éléments techniques | Radiateurs, prises visibles, gaines, tableau | Toujours présents et dégagés |
| Lumière | Ombres et reflets cohérents avec les fenêtres | Pas de source de lumière impossible |

## 5. Conformité selon la finalité

| Finalité | Mention sous l'image | Points d'attention |
|---|---|---|
| Client (rendez-vous, avant-projet) | « Image d'intention générée par IA, non contractuelle : dimensions, matériaux et mobilier à confirmer sur plans et échantillons » | Expliquer ce qu'est l'image (Code de déontologie, art. 36) ; informer de l'usage de l'IA (rapport CNOA mai 2026, relayé le 23/07/2026) |
| Réseaux, site, plaquette | « Image générée par IA — projet non réalisé » | Ne jamais présenter un projet non réalisé comme réalisé (CNOA) ; AI Act art. 50(4) probablement applicable aux images photoréalistes diffusées (lignes directrices C(2026) 5054, §113 : les bâtiments et lieux pouvant plausiblement exister entrent dans la définition) — interprétation, à confirmer |
| Concours | Selon le règlement | Vérifier le règlement : aucun règlement français type n'a été trouvé, un concours canadien exclut les images retouchées par IA générative (CAPA, 10/12/2025) |
| Vente ou location (annonce, VEFA) | « Image générée par IA, non contractuelle — aménagement virtuel » + pièce reconnaissable | C. conso L121-1 et L121-2 : la présentation trompeuse sur les caractéristiques essentielles du bien est une pratique trompeuse ; « non contractuel » ne corrige pas une impression d'ensemble trompeuse (analyse courante, non vérifiée sur une décision) ; en VEFA, seule la notice descriptive est contractuelle (Cass. 3e civ., 18 mai 2017, n° 16-16.627, source secondaire) |
| Interne | Aucune obligatoire | Archiver quand même |

Points communs :
- Un cabinet qui utilise ces outils est « déployeur » au sens de l'AI Act (lignes directrices §12–14). L'article 50 s'applique depuis le 2 août 2026. Une étiquette ne rend pas licite une image trompeuse ni une contrefaçon (§128–129).
- Images OpenAI : C2PA + SynthID, pas de filigrane visible ; Gemini : SynthID + C2PA, filigrane visible désactivable depuis août 2026 sauf obligation légale. Ces marques disparaissent souvent à la capture d'écran : elles ne remplacent pas la mention.

## 6. Droits et données

- **Références de tiers** (photos de magazines, de sites, d'autres agences) : les téléverser pour les transformer est une reproduction ; publier le résultat, une adaptation ; sans autorisation, contrefaçon (CPI L122-4, règle générale — à vérifier au cas par cas). Préférer ses propres photos, des échantillons photographiés par l'agence, ou des descriptions en mots.
- **Mobilier de designer et marques** : la protection des créations de mobilier par le droit d'auteur ou des dessins et modèles, et celle des marques, n'a pas été vérifiée dans le benchmark (**à vérifier**). Règle prudente du skill : aucune pièce reconnaissable, aucune marque, aucun logo.
- **« À la manière de » un architecte ou designer vivant nommé** : à éviter ; une sortie qui reprend des éléments expressifs identifiables peut être contrefaisante (rapport CSPLA, 9 juillet 2026) ; le Code de déontologie interdit la contrefaçon d'une œuvre architecturale (art. 24).
- **Données** : une photo d'intérieur habité contient souvent des données personnelles (visages, photos de famille, courrier, écrans). Les retirer avant envoi ; accord du client ; compte professionnel, réutilisation pour l'entraînement désactivée quand c'est possible (CNIL, Q/R IA générative, 18/07/2024) ; secret professionnel (Code de déontologie, art. 14).
- **Droit d'auteur sur la sortie** : une image « générée et utilisée telle quelle » a peu de chances d'être protégée ; la sélection seule ne suffit pas ; garder les preuves de l'apport humain (prompts détaillés, itérations, retouches) (rapport CSPLA, 9 juillet 2026).

## 7. Quand ne pas utiliser l'IA

- Vue qui doit être exacte en dimensions (validation d'un agencement sur mesure, cuisine à fabriquer) → maquette et moteur de rendu, plans cotés.
- Document de vente présenté comme l'état réel du bien.
- Après trois échecs sur le même point de géométrie.
