# Educasium Skills

65 skills IA gratuites, publiées par [Educasium](https://educasium.com/ressources) (organisme de formation certifié Qualiopi) : l'administratif d'une agence d'architecture (chantier, devis et factures, contrats, urbanisme), les images d'architecture avec ChatGPT ou Nano Banana, la vente des missions, le marketing et des outils généraux pour mieux travailler avec l'IA.

Chaque skill s'installe dans Claude (Claude.ai ou Claude Code). Une version à copier-coller existe aussi pour ChatGPT ou Gemini sur la page de chaque skill : [educasium.com/ressources](https://educasium.com/ressources).

> Ce dépôt s'appelait `claude-meta-skills`. Les anciens liens redirigent ici.

<!-- screenshot: Image principale — un split montrant un texte IA brut à gauche et le même texte humanisé à droite. Ou un collage de 4 outputs (une présentation, un wizard de décision, un rapport de fact-check, un prompt). Fichier suggéré : docs/images/hero.png -->

---

## Ce que vous obtenez

| Skill | Comment l'utiliser | Ce qu'elle fait |
|-------|-------------------|-----------------|
| `/humanizer` | `/humanizer [collez votre texte]` | Supprime les tournures robotiques. Le texte sonne comme vous. |
| `/fact-checker` | `/fact-checker [collez votre article]` | Vérifie chaque affirmation. Signale ce qui est faux, périmé ou invérifiable. |
| `/prompt-master` | `/prompt-master [vos idées en vrac]` | Transforme des pensées désorganisées en prompt structuré pour n'importe quel outil IA. |
| `/process-interviewer` | `/process-interviewer [ce que vous voulez créer]` | Pose les bonnes questions avant de construire quoi que ce soit. Évite des heures de corrections. |
| `/decision-toolkit` | `/decision-toolkit [votre décision]` | Cadre en 9 angles pour les grandes décisions. Vous guide — ne décide pas à votre place. |
| `/frontend-slides` | `/frontend-slides [votre sujet ou fichier]` | Crée une présentation animée dans votre navigateur. Un seul fichier, aucune installation. |
| `/find-skills` | `/find-skills [ce que vous voulez faire]` | Cherche parmi 90 000+ skills communautaires avant de construire depuis zéro. |
| `/mcp-builder` | `/mcp-builder [lien vers une doc API]` | Connecte Claude à n'importe quel logiciel qui a une API. Pour les profils plus techniques. |
| `/design-critic` | `/design-critic [collez un plan, une coupe, un rendu...]` | Critique un projet d'architecture sur 2 à 4 points précis, ancrés dans ce qui est visible — jamais un avis générique. |
| `/cr-chantier` | `/cr-chantier [notes de votre réunion de chantier]` | Génère un compte rendu de réunion de chantier (.docx) conforme aux usages français. |
| `/pv-reception` | `/pv-reception [détails de la réception des travaux]` | Génère un PV de réception (.docx) avec ou sans réserves, déclenche les garanties légales. |
| `/rapport-visite-chantier` | `/rapport-visite-chantier [ce que vous avez constaté]` | Génère un rapport de visite de chantier (.docx), plus léger qu'un CR. |
| `/suivi-reserves` | `/suivi-reserves [liste ou mise à jour des réserves]` | Génère et met à jour un tableau de suivi des réserves (.xlsx) avec mise en forme conditionnelle. |
| `/planning-chantier` | `/planning-chantier [CCTP, devis, ou description des lots]` | Génère un planning de chantier (Gantt .xlsx) conforme aux usages français. |
| `/metre-btp` | `/metre-btp [plans en image ou PDF]` | Lit des plans et en extrait un métré structuré (.xlsx), prêt à chiffrer. |
| `/estimation-financiere-btp` | `/estimation-financiere-btp [métré à valoriser]` | Chiffre un métré avec des prix unitaires marché France (.xlsx). |
| `/devis-architecte` | `/devis-architecte [mission et mode de facturation]` | Génère un devis d'honoraires d'architecte (.docx), conforme aux mentions légales françaises. |
| `/facture-acompte` | `/facture-acompte [devis, %, événement déclencheur]` | Génère une facture d'acompte (.docx). |
| `/facture-situation` | `/facture-situation [avancement, factures déjà émises]` | Génère une facture de situation avec traçabilité complète (.docx/.xlsx). |
| `/facture-solde` | `/facture-solde [montant définitif, historique de facturation]` | Génère la facture de clôture de mission (.docx). |
| `/contrat-moe` | `/contrat-moe [type de projet, mode d'honoraires]` | Génère un contrat de maîtrise d'œuvre complet (.docx). |
| `/lettre-mission` | `/lettre-mission [mission courte, livrables]` | Génère une lettre de mission pour un engagement ponctuel (.docx). |
| `/avenant-contrat` | `/avenant-contrat [référence contrat, modification]` | Génère un avenant modifiant un contrat existant (.docx). |
| `/mise-en-demeure` | `/mise-en-demeure [facture, retard]` | Génère une relance graduée pour facture impayée (.docx). |
| `/permis-construire` | `/permis-construire [projet, zone ABF ?]` | Génère les documents d'appui pour un PC/PCMI : checklist, notice, bordereau. |
| `/declaration-prealable` | `/declaration-prealable [nature des travaux]` | Génère les documents d'appui pour une déclaration préalable (Cerfa 16702 / 16703) : checklist, notice. |
| `/permis-demolir` | `/permis-demolir [bâtiment à démolir, motifs]` | Génère les documents d'appui pour un PD : checklist, notice de démolition. |
| `/permis-amenager` | `/permis-amenager [lotissement, lots]` | Génère les documents d'appui pour un PA : checklist, notice de présentation. |
| `/controler-image-ia` | `/controler-image-ia [image ou demande]` | Contrôle une image IA avant usage : fidélité au projet, mentions, archivage, verdict. |
| `/rendu-esquisse` | `/rendu-esquisse [image ou demande]` | Esquisse ou capture de maquette → image d’intention fidèle. |
| `/avant-apres-renovation` | `/avant-apres-renovation [image ou demande]` | Photo existante → avant/après de rénovation, même cadrage. |
| `/insertion-paysagere-permis` | `/insertion-paysagere-permis [image ou demande]` | Insertion PC6/DP6 : l’IA prépare et fond, photos PC7/PC8 réelles. |
| `/interieur-ambiance` | `/interieur-ambiance [image ou demande]` | Planche d’ambiance → vue intérieure, ou restyle d’une pièce. |
| `/variantes-materiaux-lumiere` | `/variantes-materiaux-lumiere [image ou demande]` | Variantes de matériaux, saisons, heures et nuit sur une même vue. |
| `/plan-vers-vue-3d` | `/plan-vers-vue-3d [image ou demande]` | Plan ou élévation → axonométrie ou vue aérienne d’intention. |
| `/habiller-image` | `/habiller-image [image ou demande]` | Personnages, végétation locale et véhicules à la bonne échelle. |
| `/planche-presentation` | `/planche-presentation [image ou demande]` | Planche de concours ou client, règlement vérifié. |
| `/images-reseaux-sociaux` | `/images-reseaux-sociaux [image ou demande]` | Images pour les réseaux : formats, mention IA, statut du projet. |
| `/repondre-demande-entrante` | `/repondre-demande-entrante [demande reçue]` | Répond vite à une demande entrante : qualification, sans prix prématuré. |
| `/qualifier-demande-projet` | `/qualifier-demande-projet [demande, budget]` | Note une demande et décide : rendez-vous, compléments, orientation ou refus. |
| `/preparer-premier-rendez-vous` | `/preparer-premier-rendez-vous [projet, date]` | Brief, guide de questions et note post-rendez-vous. |
| `/presenter-proposition-honoraires` | `/presenter-proposition-honoraires [proposition, client]` | Options de mission et valeur des phases, le prix en dernier. |
| `/traiter-objections-honoraires` | `/traiter-objections-honoraires [objection du client]` | Réponses exactes aux objections de prix, sans remise réflexe. |
| `/relancer-devis` | `/relancer-devis [devis, date d'envoi]` | Relances utiles, règle de sortie et clôture du dossier. |
| `/repondre-marche-public` | `/repondre-marche-public [DCE ou avis]` | Go/no-go, candidature, offre sur les critères, débriefing. |
| `/valoriser-references` | `/valoriser-references [projet livré]` | Fiches références, études de cas, témoignages et droits d'image. |
| `/developper-prescripteurs` | `/developper-prescripteurs [agence, territoire]` | Réseau de prescripteurs priorisé, sans commission. |
| `/analyser-ventes-agence` | `/analyser-ventes-agence [vos données de devis]` | Entonnoir, motifs de perte et honoraires, à partir de vos données. |

---

## Comment installer

> **Quelle version de Claude utilisez-vous ?**
> - **claude.ai** (navigateur) → suivez les instructions ci-dessous, c'est la voie principale
> - **Claude Code** (application bureau ou terminal) → voir la section [Claude Code](#claude-code)

---

### Claude.ai — Installation en 3 étapes

<!-- screenshot : Écran Customize > Skills de Claude.ai avec le bouton "+" visible et une skill déjà installée dans la liste. Fichier suggéré : docs/images/claudeai-skills-screen.png -->

**1. Téléchargez le fichier ZIP de la skill**

| Skill | Télécharger |
|-------|-------------|
| `/humanizer` | [humanizer.zip](dist/humanizer.zip) |
| `/fact-checker` | [fact-checker.zip](dist/fact-checker.zip) |
| `/prompt-master` | [prompt-master.zip](dist/prompt-master.zip) |
| `/process-interviewer` | [process-interviewer.zip](dist/process-interviewer.zip) |
| `/decision-toolkit` | [decision-toolkit.zip](dist/decision-toolkit.zip) |
| `/frontend-slides` | [frontend-slides.zip](dist/frontend-slides.zip) |
| `/find-skills` | [find-skills.zip](dist/find-skills.zip) |
| `/mcp-builder` | [mcp-builder.zip](dist/mcp-builder.zip) |
| `/design-critic` | [design-critic.zip](dist/design-critic.zip) |
| `/cr-chantier` | [cr-chantier.zip](dist/cr-chantier.zip) |
| `/pv-reception` | [pv-reception.zip](dist/pv-reception.zip) |
| `/rapport-visite-chantier` | [rapport-visite-chantier.zip](dist/rapport-visite-chantier.zip) |
| `/suivi-reserves` | [suivi-reserves.zip](dist/suivi-reserves.zip) |
| `/planning-chantier` | [planning-chantier.zip](dist/planning-chantier.zip) |
| `/metre-btp` | [metre-btp.zip](dist/metre-btp.zip) |
| `/estimation-financiere-btp` | [estimation-financiere-btp.zip](dist/estimation-financiere-btp.zip) |
| `/devis-architecte` | [devis-architecte.zip](dist/devis-architecte.zip) |
| `/facture-acompte` | [facture-acompte.zip](dist/facture-acompte.zip) |
| `/facture-situation` | [facture-situation.zip](dist/facture-situation.zip) |
| `/facture-solde` | [facture-solde.zip](dist/facture-solde.zip) |
| `/contrat-moe` | [contrat-moe.zip](dist/contrat-moe.zip) |
| `/lettre-mission` | [lettre-mission.zip](dist/lettre-mission.zip) |
| `/avenant-contrat` | [avenant-contrat.zip](dist/avenant-contrat.zip) |
| `/mise-en-demeure` | [mise-en-demeure.zip](dist/mise-en-demeure.zip) |
| `/permis-construire` | [permis-construire.zip](dist/permis-construire.zip) |
| `/declaration-prealable` | [declaration-prealable.zip](dist/declaration-prealable.zip) |
| `/permis-demolir` | [permis-demolir.zip](dist/permis-demolir.zip) |
| `/permis-amenager` | [permis-amenager.zip](dist/permis-amenager.zip) |
| `/controler-image-ia` | [controler-image-ia.zip](dist/controler-image-ia.zip) |
| `/rendu-esquisse` | [rendu-esquisse.zip](dist/rendu-esquisse.zip) |
| `/avant-apres-renovation` | [avant-apres-renovation.zip](dist/avant-apres-renovation.zip) |
| `/insertion-paysagere-permis` | [insertion-paysagere-permis.zip](dist/insertion-paysagere-permis.zip) |
| `/interieur-ambiance` | [interieur-ambiance.zip](dist/interieur-ambiance.zip) |
| `/variantes-materiaux-lumiere` | [variantes-materiaux-lumiere.zip](dist/variantes-materiaux-lumiere.zip) |
| `/plan-vers-vue-3d` | [plan-vers-vue-3d.zip](dist/plan-vers-vue-3d.zip) |
| `/habiller-image` | [habiller-image.zip](dist/habiller-image.zip) |
| `/planche-presentation` | [planche-presentation.zip](dist/planche-presentation.zip) |
| `/images-reseaux-sociaux` | [images-reseaux-sociaux.zip](dist/images-reseaux-sociaux.zip) |
| `/repondre-demande-entrante` | [repondre-demande-entrante.zip](dist/repondre-demande-entrante.zip) |
| `/qualifier-demande-projet` | [qualifier-demande-projet.zip](dist/qualifier-demande-projet.zip) |
| `/preparer-premier-rendez-vous` | [preparer-premier-rendez-vous.zip](dist/preparer-premier-rendez-vous.zip) |
| `/presenter-proposition-honoraires` | [presenter-proposition-honoraires.zip](dist/presenter-proposition-honoraires.zip) |
| `/traiter-objections-honoraires` | [traiter-objections-honoraires.zip](dist/traiter-objections-honoraires.zip) |
| `/relancer-devis` | [relancer-devis.zip](dist/relancer-devis.zip) |
| `/repondre-marche-public` | [repondre-marche-public.zip](dist/repondre-marche-public.zip) |
| `/valoriser-references` | [valoriser-references.zip](dist/valoriser-references.zip) |
| `/developper-prescripteurs` | [developper-prescripteurs.zip](dist/developper-prescripteurs.zip) |
| `/analyser-ventes-agence` | [analyser-ventes-agence.zip](dist/analyser-ventes-agence.zip) |

**2. Importez la skill dans Claude.ai**

1. Ouvrez [claude.ai](https://claude.ai)
2. Cliquez sur votre icône de profil en bas à gauche → **Customize**
3. Onglet **Skills** → bouton **+** → **Create skill**
4. Uploadez le fichier `.zip` téléchargé
5. La skill apparaît dans votre liste — activez le toggle

<!-- screenshot : Les 4 étapes d'installation sur Claude.ai : (1) menu Customize, (2) onglet Skills, (3) bouton Create skill, (4) skill activée avec toggle vert. Fichier suggéré : docs/images/install-steps.png -->

<img width="1021" height="336" alt="image" src="https://github.com/user-attachments/assets/89fcb427-2e36-4b52-81c8-e24c0bbc86e4" />


**3. Utilisez la skill**

Dans n'importe quelle conversation, tapez `/` suivi du nom de la skill :

```
/humanizer Voici mon texte à humaniser...
/fact-checker Vérifiez cet article...
/decision-toolkit Dois-je augmenter mes prix ?
```

<!-- screenshot : Une conversation Claude.ai avec le sélecteur de skills ouvert après avoir tapé "/", montrant les skills installées. Fichier suggéré : docs/images/slash-command-picker.png -->

> **Les skills installées via Customize sont actives dans toutes vos conversations** — pas seulement dans un projet spécifique.

---

### Claude Code

Pour l'application bureau Claude Code ou le terminal :

**Toutes les skills en une commande** *(Mac/Linux)*

```bash
curl -s https://raw.githubusercontent.com/Chappygo-OS/educasium-skills/main/install.sh | bash
```

**Une skill spécifique**

```bash
git clone https://github.com/Chappygo-OS/educasium-skills.git
cp -r educasium-skills/skills/humanizer ~/.claude/skills/
```

> **Windows** : copiez le dossier dans `C:\Users\VotreNom\.claude\skills\`

Relancez Claude Code puis utilisez `/skill-name` dans n'importe quelle conversation.

---

## Les skills en détail

### `/humanizer` — Supprime les tournures IA

Collez n'importe quel texte. Claude analyse 20 patterns IA (phrases creuses d'ouverture, mots pompeux, listes en règle de trois, abus de tirets cadratins, formules de clôture génériques…) et réécrit les passages problématiques. Montre exactement ce qui a changé et pourquoi.

> **À utiliser quand :** vous avez rédigé quelque chose avec de l'IA et ça sonne encore comme un communiqué de presse.

<!-- screenshot : Un output humanizer avant/après. Gauche : "La plateforme se veut un témoignage de l'innovation, offrant une expérience fluide et intuitive." Droite : "La plateforme charge vite et vous permet de faire X sans quitter l'écran." Section "Ce qui a changé" visible en dessous. Fichier suggéré : docs/images/skill-humanizer.png -->

---

### `/fact-checker` — Vérifie chaque affirmation

Extrait chaque déclaration vérifiable de votre texte et la contrôle contre des sources primaires. Rend un verdict pour chacune : ✅ Vrai · ⚠️ Plutôt vrai · 🔶 Mixte · ❓ Invérifiable · ❌ Faux · 🔄 Périmé.

> **À utiliser quand :** vous êtes sur le point de publier du contenu généré par IA, un post LinkedIn, une newsletter ou une présentation commerciale.

<!-- screenshot : Rapport Fact Checker montrant un tableau d'affirmations avec des badges de verdict colorés, une entrée ❌ Faux avec une correction suggérée et une URL source visible. Fichier suggéré : docs/images/skill-fact-checker.png -->

---

### `/prompt-master` — Corrigez vos prompts avant d'envoyer

Prend une entrée désorganisée et la restructure en prompt clair adapté à l'outil IA exact que vous utilisez (Claude, ChatGPT, o3, Cursor, Midjourney, etc.). Sait quelles techniques éviter selon l'outil.

> **À utiliser quand :** vous avez une demande complexe et Claude rate constamment la cible.

<!-- screenshot : Output Prompt Master montrant le bloc de prompt optimisé, suivi de "🎯 Cible : Claude Code · Une phrase expliquant ce qui a été optimisé." Fichier suggéré : docs/images/skill-prompt-master.png -->

---

### `/process-interviewer` — Planifiez avant de construire

Conduit un entretien structuré de 10 à 15 questions avant tout démarrage. Une question à la fois. Chaque question vient avec une réponse suggérée. Se termine par un cahier des charges complet que vous pouvez redonner à Claude pour construire.

> **À utiliser quand :** vous avez une idée floue et voulez la transformer en quelque chose de concret avant d'écrire une seule ligne de code ou un seul prompt.

<!-- screenshot : Un échange en cours d'entretien : Claude posant une question ciblée avec une réponse suggérée ("Je recommanderais X, parce que…"), et la réponse de l'utilisateur en dessous. Fichier suggéré : docs/images/skill-process-interviewer.png -->

---

### `/decision-toolkit` — Réfléchissez clairement aux grandes décisions

Vous guide à travers 9 angles d'analyse : test du départ à zéro, cartographie des parties prenantes, audit des biais cognitifs, test de timing, coût d'opportunité, pré-mortem, analyse de scénarios, minimisation des regrets, effets de second ordre. Génère un rapport Markdown ou un wizard HTML interactif à remplir comme un formulaire.

> **À utiliser quand :** vous faites face à une décision qui compte — prix, recrutement, pivot, partenariat — et que vous voulez penser clairement plutôt que suivre votre instinct.

<!-- screenshot : Le fichier decision-guide-template.html ouvert dans un navigateur, montrant l'écran Audit des biais avec des cases à cocher et la barre de progression en haut. Fichier suggéré : docs/images/skill-decision-wizard.png -->

---

### `/frontend-slides` — Créez une présentation dans votre navigateur

Génère une présentation HTML animée complète en un seul fichier autonome. Choisissez parmi 12 styles visuels (sombre et percutant, pastels doux, éditorial, cyber néon…) ou appliquez votre propre charte graphique. Navigation clavier, notes de présentateur et plein écran intégrés.

> **À utiliser quand :** vous avez besoin de slides et ne voulez pas ouvrir PowerPoint.

<!-- screenshot : Une slide terminée ouverte dans un navigateur — idéalement un preset visuellement distinctif (Bold Signal ou Dark Botanical), avec un compteur de slides et un indicateur de progression visibles. Fichier suggéré : docs/images/skill-frontend-slides.png -->

---

### `/find-skills` — Cherchez avant de construire

Recherche dans la bibliothèque communautaire skills.sh (90 000+ skills) par description de tâche. Retourne des résultats classés par nombre d'installations, affiche des métriques de qualité, et permet d'installer le meilleur choix en une commande. Si rien ne correspond, passe directement à `/process-interviewer`.

> **À utiliser quand :** vous voulez que Claude fasse quelque chose de nouveau et vous ne savez pas si quelqu'un l'a déjà construit.

<!-- screenshot : Output Find Skills montrant un tableau de résultats classés avec les noms des skills, les installations, et un choix "⭐ Recommandé" mis en évidence. Fichier suggéré : docs/images/skill-find-skills.png -->

---

### `/mcp-builder` — Connectez Claude à n'importe quel outil *(profil technique)*

Construit un serveur MCP fonctionnel à partir de la documentation d'une API. Output : un fichier serveur, un bloc de config JSON et un guide d'installation étape par étape. Fonctionne en TypeScript (par défaut) et Python. Gère tous les types d'authentification courants (clé API, Bearer, OAuth).

> **À utiliser quand :** vous voulez que Claude lise ou écrive des données dans un outil qui n'a pas d'intégration Claude native.

<!-- screenshot : Output MCP Builder montrant le fichier serveur TypeScript, le bloc de config JSON et les étapes d'installation numérotées. Fichier suggéré : docs/images/skill-mcp-builder.png -->

---

### `/design-critic` — Critique de conception architecturale *(niche métier)*

Donnez un plan, une coupe, une élévation ou un rendu. Claude identifie 2 à 4 problèmes précis, chacun rattaché à un axe de lecture (cohérence du concept, échelle et proportion, circulation, matérialité, contexte, ou faisabilité) et appuyé sur ce qui est visible dans le projet — jamais une critique générique. Trois tons disponibles : mentor (par défaut), harsh, ou encourageant.

> **À utiliser quand :** vous préparez une revue de jury, un rendu client ou un dépôt de permis, et voulez un regard extérieur qui ne se contente pas de dire « intéressant ».

<!-- screenshot : Un rapport Design Critic montrant 2-3 findings structurés (axe → constat → pourquoi ça compte → à tester), avec le plan ou le rendu annoté en référence. Fichier suggéré : docs/images/skill-design-critic.png -->

---

### `/cr-chantier` — Compte rendu de réunion de chantier *(niche métier — architectes)*

Donnez vos notes de réunion de chantier, même brutes ou dictées à l'oral. Claude structure le compte rendu en 8 sections (présents/absents, avancement par lot, décisions, réserves, planning, diffusion) et génère un .docx conforme aux usages français. Fait foi en l'absence de contestation sous 8 jours.

> **À utiliser quand :** vous sortez d'une réunion hebdomadaire de chantier et devez produire le CR.

---

### `/pv-reception` — PV de réception des travaux *(niche métier — architectes)*

Génère le procès-verbal qui constate l'achèvement des travaux, avec ou sans réserves. Déclenche les garanties légales (parfait achèvement 1 an, biennale 2 ans, décennale 10 ans) — la formulation juridique est reproduite telle quelle, pas paraphrasée.

> **À utiliser quand :** vous organisez la réception des travaux (OPR) et devez formaliser la décision et les réserves.

---

### `/rapport-visite-chantier` — Rapport de visite de chantier *(niche métier — architectes)*

Version allégée du CR pour une visite ponctuelle hors réunion hebdomadaire : contrôle d'avancement, vérification d'une réserve, constat d'un problème spécifique.

> **À utiliser quand :** vous passez sur le chantier en dehors du rythme des réunions et devez documenter ce que vous avez constaté.

---

### `/suivi-reserves` — Suivi des réserves / levée *(niche métier — architectes)*

Génère et met à jour un tableau vivant (.xlsx) de toutes les réserves d'un chantier, avec mise en forme conditionnelle par statut, feuille de synthèse à formules, et répartition par lot. Éditez-le au fil de l'eau : "la réserve n°3 est levée" met à jour le fichier existant.

> **À utiliser quand :** des réserves ont été émises (PV de réception ou CR) et doivent être suivies jusqu'à leur levée.

---

### `/planning-chantier` — Planning de chantier (Gantt) *(niche métier — architectes)*

Donnez un CCTP, un devis, un DPGF ou décrivez simplement les lots et contraintes. Claude reconstitue l'enchaînement technique (gros œuvre → charpente → couverture → hors d'eau → hors d'air → second œuvre → réception) et génère un Gantt .xlsx à 3 onglets : planning coloré par lot, jalons, notice d'hypothèses. Un retard signalé recale tout le planning en cascade.

> **À utiliser quand :** vous devez produire ou recaler un planning d'exécution de chantier.

<!-- screenshot : Le Gantt planning-chantier ouvert dans un tableur, montrant les barres colorées par lot, les semaines de congés grisées, et la ligne de jalons. Fichier suggéré : docs/images/skill-planning-chantier.png -->

---

### `/metre-btp` — Métré à partir de plans *(niche métier — architectes)*

Donnez des plans en image ou PDF (aménagement, coupe, démolition, façade). Claude en extrait un métré complet et structuré par lot — surfaces, cloisons, portes, plafonds, sols, sanitaires — avec les valeurs non lisibles marquées "à confirmer sur site" plutôt qu'inventées.

> **À utiliser quand :** vous avez des plans et devez en tirer un tableau de quantités chiffrables.

---

### `/estimation-financiere-btp` — Chiffrage BTP *(niche métier — architectes)*

Prend un métré (le vôtre, ou celui produit par `/metre-btp`) et le valorise avec des prix unitaires marché France (fourchette min/moy/max, sourcés Batiprix), ajustés par région et par TVA applicable.

> **À utiliser quand :** vous devez sortir une enveloppe budgétaire ou un chiffrage avant consultation d'entreprises.

---

### `/devis-architecte`, `/facture-acompte`, `/facture-situation`, `/facture-solde` — Facturation d'architecte *(niche métier — architectes)*

Le cycle complet de facturation d'une mission de maîtrise d'œuvre en France : devis (forfait, par phase ESQ→AOR, ou temps passé), facture d'acompte, factures de situation avec traçabilité complète de l'avancement, et facture de solde qui clôture la mission. Toutes les mentions légales obligatoires (Code de commerce, CGI) sont intégrées — numérotation continue, TVA, pénalités de retard, assurance décennale.

> **À utiliser quand :** vous facturez une mission d'architecte, de la proposition initiale jusqu'à la clôture.

<!-- screenshot : Une facture de situation montrant le tableau d'avancement par phase et le récapitulatif de facturation avec les déductions. Fichier suggéré : docs/images/skill-facture-situation.png -->

---

### `/contrat-moe`, `/lettre-mission`, `/avenant-contrat`, `/mise-en-demeure` — Relations contractuelles d'architecte *(niche métier — architectes)*

Le cycle contractuel complet d'un architecte en France : contrat de maîtrise d'œuvre complet (personnalisé selon le client et le projet, avec renvoi aux contrats-types de l’Ordre), lettre de mission pour les engagements courts, avenant pour toute modification en cours de mission, et relance graduée en 4 niveaux pour les impayés (jusqu'à la mise en demeure LRAR). Clauses adaptées par type de projet (neuf, réhabilitation, extension, aménagement intérieur).

> **À utiliser quand :** vous engagez, modifiez, ou devez faire respecter une mission d'architecte.

<!-- screenshot : Le tableau comparatif des modifications d'un avenant (rédaction initiale vs. nouvelle), avec l'incidence financière en dessous. Fichier suggéré : docs/images/skill-avenant.png -->

---

### `/permis-construire`, `/declaration-prealable`, `/permis-demolir`, `/permis-amenager` — Dossiers d'urbanisme *(niche métier — architectes)*

Les documents d'appui pour monter un dossier d'urbanisme en France — checklist des pièces personnalisée et notice descriptive pour chaque type de procédure (PC/PCMI, déclaration préalable, permis de démolir, permis d'aménager). Ne remplit pas les formulaires CERFA et ne produit pas les plans — seulement les documents de support (notice, checklist, bordereau). Prend en compte les spécificités zone ABF.

> **À utiliser quand :** vous montez un dossier de permis ou de déclaration et devez produire la checklist et la notice qui l'accompagnent.

<!-- screenshot : Une checklist de pièces à fournir en xlsx, avec les lignes ABF mises en évidence, à côté de la notice descriptive correspondante. Fichier suggéré : docs/images/skill-permis-construire.png -->

---

## Compatibilité

| Skill | Claude.ai | Claude Code |
|-------|:---------:|:-----------:|
| `/humanizer` | ✅ | ✅ |
| `/fact-checker` | ✅ Recherche web requise | ✅ |
| `/prompt-master` | ✅ | ✅ |
| `/decision-toolkit` | ✅ HTML s'affiche comme artefact | ✅ |
| `/frontend-slides` | ✅ HTML s'affiche comme artefact | ✅ |
| `/process-interviewer` | ✅ | ✅ |
| `/find-skills` | ⚠️ Recherche web requise | ✅ |
| `/mcp-builder` | ⚠️ Génération de code OK ; installation nécessite Claude Code | ✅ |
| `/design-critic` | ✅ | ✅ |
| `/cr-chantier` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/pv-reception` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/rapport-visite-chantier` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/suivi-reserves` | ✅ Nécessite le skill `xlsx` natif de Claude.ai | ✅ |
| `/planning-chantier` | ✅ Génération Python/openpyxl côté Claude.ai | ✅ |
| `/metre-btp` | ✅ Lecture d'images native | ✅ |
| `/estimation-financiere-btp` | ✅ | ✅ |
| `/devis-architecte` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/facture-acompte` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/facture-situation` | ✅ Nécessite le skill `docx`/`xlsx` natif de Claude.ai | ✅ |
| `/facture-solde` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/contrat-moe` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/lettre-mission` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/avenant-contrat` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/mise-en-demeure` | ✅ Nécessite le skill `docx` natif de Claude.ai | ✅ |
| `/permis-construire` | ✅ Nécessite les skills `docx`/`xlsx` natifs de Claude.ai | ✅ |
| `/declaration-prealable` | ✅ Nécessite les skills `docx`/`xlsx` natifs de Claude.ai | ✅ |
| `/permis-demolir` | ✅ Nécessite les skills `docx`/`xlsx` natifs de Claude.ai | ✅ |
| `/permis-amenager` | ✅ Nécessite les skills `docx`/`xlsx` natifs de Claude.ai | ✅ |

---

## Créé par

[Pablo Nastar](https://www.linkedin.com/in/pablo-nastar/) — Toulouse.

- **[ChappyGo](https://chappygo.com)** — Agence IA : nous aidons les PME à automatiser de vrais processus métier avec des agents IA — pas juste des chatbots.
- **[Educasium](https://educasium.com)** — Formations IA : apprenez à utiliser Claude, les agents IA et les outils no-code pour transformer votre façon de travailler.

---

Si ces skills vous font gagner du temps → ⭐ mettez une étoile au dépôt. Ça aide les autres à le trouver.
