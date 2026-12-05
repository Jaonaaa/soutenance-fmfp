# Soutenance : discours et scénario de démonstration

**Version locale :** 19 diapositives, discours validé le 29 novembre 2026. Ce document est le texte de référence reporté dans les notes orateur Canva. **Synchronisation Canva : en retard. La version locale a été modifiée après le 29 novembre 2026 (narration et transitions des diapositives 1 à 10) ; Canva n’a pas encore été mis à jour (voir le suivi en fin de document).**

Ces phrases sont des repères, pas un texte à réciter. Garder les faits importants et les précautions, mais parler avec ses propres mots et à son rythme. Les repères orateur ne sont pas à lire. Faire une courte pause sur les diapositives qui ouvrent une partie. Prononcer les lettres F-M-F-P séparément. Sur la diapositive 5, arrondir les durées à l’oral ; les chiffres exacts restent affichés.

La démonstration garde le même cas textile, d’abord côté entreprise puis côté évaluateur, dans une vidéo muette de 5 min 45 commentée en direct. Les pièces sont fictives. Le brouillon n’est pas soumis ; le commentaire évaluateur est enregistré sans envoi et la grille reste vide. Les temps indiqués correspondent à une parole à 125 mots par minute.

Sources : [mémoire révisé](https://docs.google.com/document/d/1RErKYxmuakrnbvYlpcl3dBbDCQG5QqD0sEkyAWJItVc/edit).

## 01. Couverture

Durée indicative : 38 s

Bonjour aux membres du jury. Je vais vous présenter le projet que j’ai mené pendant mon stage au Fonds Malgache de Formation Professionnelle, le FMFP. Il s’intitule « Conception d’un système intelligent de scoring, de recommandations et d’aide à la décision pour la gestion des financements de la formation professionnelle ». J’ai conçu une assistance pour faciliter l’analyse des demandes de financement et le suivi des corrections, en laissant la décision finale aux équipes.

Transition : Voyons le fil de cette présentation.

Repère orateur — ne pas lire : Saluer le jury, annoncer le stage et le titre du sujet, puis en résumer l’objectif.

## 02. Le fil de la présentation

Durée indicative : 19 s

Je partirai du besoin, puis je présenterai la solution et sa construction. Je montrerai ensuite l’assistance en action, avant les preuves, les limites et la suite.

Transition : Je commence par les deux acteurs principaux : l’entreprise et l’équipe du FMFP.

Repère orateur — ne pas lire : Annoncer une progression, sans réciter le sommaire.

## 03. Une demande de financement, deux besoins

Durée indicative : 17 s

À gauche, l’entreprise, qui doit présenter un projet compréhensible. À droite, l’équipe du FMFP, qui doit comprendre et vérifier le dossier. Un même dossier relie les deux côtés.

Transition : Ensuite, voyons le parcours d’une demande.

Repère orateur — ne pas lire : Présenter les utilisateurs avant les technologies.

## 04. Le parcours existe déjà

Durée indicative : 20 s

Le parcours compte six étapes, de la préparation au suivi. Le dossier répartit ses informations entre plusieurs rubriques : besoin, objectifs, modules, budget, pièces. Mon aide s’ajoute dans ce parcours, surtout à l’étape de l’évaluation.

Transition : Prenons d’abord les données du FMFP sur le traitement des dossiers.

Repère orateur — ne pas lire : Montrer où intervient l’assistance dans le système existant.

## 05. Réserves et délais

Durée indicative : 30 s

Sur 129 dossiers dont les dates sont connues, le délai moyen est d’environ huit jours pour les 77 dossiers sans commentaire de réserve, contre dix-neuf jours pour les 51 dossiers avec au moins deux commentaires de réserve. Dans ces cas, le délai s’allonge avec le temps nécessaire à l’entreprise pour répondre et apporter les corrections demandées. L’assistance vise à repérer les problèmes plus tôt pour limiter les réserves évitables et les allers-retours qu’elles entraînent.

Transition : Voyons un exemple concret de cela.

Repère orateur — ne pas lire : Comparer les deux groupes, puis relier les réserves évitables à l’objectif de l’assistance.

## 06. Une demande de formation textile

Durée indicative : 29 s

Prenons BEMA, une entreprise textile. Sa demande : former douze agents de production à la sécurité au travail et à la qualité des finitions. Son résultat attendu, c’est que ses équipes seront mieux formées. Mais ce résultat ne peut pas être mesuré, donc il pourrait entraîner une réserve, car on ne peut pas juger si la formation a été réussie. Nous fixons donc une cible : à la fin de la formation, lors de l’examen, au moins neuf contrôles sur dix doivent être correctement appliqués en situation. Suivre la formation ne prouve pas que les agents savent appliquer ces contrôles : c’est l’examen de fin de formation qui vérifie, en situation, si la cible est atteinte.

Transition : À partir de ce besoin, voici la question centrale de ce projet.

Repère orateur — ne pas lire : Présenter le cas comme le fil conducteur des exemples qui suivent.

## 07. Comment aider les entreprises à préparer des dossiers plus complets et cohérents, tout en facilitant leur analyse ?

Durée indicative : 21 s

Comment aider les entreprises à préparer des dossiers plus complets et cohérents, tout en facilitant leur analyse ? J’y réponds par trois objectifs : mieux orienter avant le dépôt, mieux analyser le dossier et mieux suivre ses corrections.

Transition : Voyons ce que j’ai pu réaliser pendant le stage, et ce qui reste ouvert.

Repère orateur — ne pas lire : Relier la problématique aux deux utilisateurs.

## 08. Un périmètre à annoncer clairement

Durée indicative : 26 s

À gauche, ce qui est intégré : l’orientation, des contrôles et le suivi, avec une assistance surtout côté évaluateur. À droite, ce qui reste à étendre et à valider : la préparation guidée de bout en bout, la lecture des pièces et la pertinence métier.

Transition : Il me restait à choisir l’architecture.

Repère orateur — ne pas lire : Assumer la différence entre la vision du projet et le périmètre réalisé.

## 09. Pourquoi un service interne ?

Durée indicative : 30 s

Au départ, je me suis appuyé sur des règles seules : des vérifications fixes, comme la présence d’un CV ou le droit de tirage. Elles sont faciles à vérifier, mais elles ne lisent pas le contenu des pièces. Pour aller plus loin, j’ai comparé trois façons d’ajouter une aide. D’abord, l’intégration directe dans la plateforme : elle ajouterait l’assistance au code existant, mais elle rendrait l’ensemble difficile à faire évoluer. Ensuite, un service externe, qui hébergerait le dossier chez un tiers, ce qui poserait des questions de données et de coûts. Enfin, la réécriture complète, qui serait longue et risquée. J’ai donc retenu une autre voie : un service interne, séparé de la plateforme. Il garde le parcours officiel du FMFP inchangé, les règles métier restent utiles, et l’assistance est beaucoup plus facile à faire évoluer.

Transition : Ce choix posé, j’ai organisé le travail par étapes.

Repère orateur — ne pas lire : Montrer le service interne, puis désigner les options à droite de la diapositive.

## 10. Mon travail, du besoin à la solution

Durée indicative : 31 s

Cinq étapes : cadrer, éprouver, intégrer, tester, déployer, par itérations courtes avec un backlog Trello et des revues avec mon tuteur. Au cadrage, j’estimais la charge à 86 jours de travail, pour un stage de 84 jours ouvrés. Je n’ai pas mesuré précisément le temps réellement passé sur chaque étape.

Transition : Voyons comment la plateforme et le service se partagent le travail.

Repère orateur — ne pas lire : Avancer par étapes et vérifier avant de poursuivre.

## 11. Des responsabilités séparées

Durée indicative : 29 s

À gauche, la plateforme garde l’accès et le parcours officiel : écrans, droits, grille, suivi. À droite, le service analytique apporte contrôles et assistance, à partir des données du dossier en lecture seule.
Transition : Reprenons le cas de BEMA pour voir concrètement cette aide dans le parcours.

Repère orateur — ne pas lire : Montrer la séparation entre la plateforme et le service analytique.

## 12. Avant le dépôt : trouver une orientation

Durée indicative : 24 s

BEMA décrit son besoin dans le conseiller de guichet. Le conseiller écarte les dispositifs incompatibles, puis explique sa proposition : les requêtes individuelles et un appel à projets ouvert. Il oriente, sans promettre ni éligibilité ni financement.

Transition : Passons maintenant à l’aide qui intervient directement dans le dossier.

Repère orateur — ne pas lire : Parler d’orientation, sans promettre l’éligibilité ni le financement.

## 13. Le conseiller IA éclaire le dossier

Durée indicative : 23 s

BEMA peut solliciter le conseiller IA pour un conseil sur son dossier. Il répond à partir des informations saisies dans le brouillon : il relie le résultat attendu au cahier des charges et propose une cible mesurable, neuf contrôles sur dix lors d’un examen en fin de formation. À BEMA de vérifier cette proposition.

Transition : Passons aux pièces du dossier.

Repère orateur — ne pas lire : Le chat répond à partir des informations saisies dans le brouillon.

## 14. Le CV du formateur : quatre points à corriger

Durée indicative : 22 s

Dans le dossier, le CV du formateur est incomplet. Le contrôle signale quatre points à corriger : dates, sections, mise en page et signature. Il vérifie la structure du document, pas les compétences du formateur. Tant que ces points ne sont pas corrigés, l’envoi du dossier reste bloqué.

Transition : Vérifions maintenant l’ensemble des annexes.

Repère orateur — ne pas lire : Montrer les quatre constats de structure, sans les confondre avec une évaluation des compétences.

## 15. Vérifier les trois annexes avant l’envoi

Durée indicative : 20 s

Dans le dossier de BEMA, les trois annexes sont présentes : plan annuel, lettre de financement et CV devenu conforme. Le contrôle final indique « Dossier cohérent », mais ce n’est pas une décision : la demande reste en brouillon avant la soumission finale. Passons maintenant à la démonstration. Nous allons d’abord voir le point de vue de l’entreprise sur ce même cas, puis celui de l’évaluateur.

Transition : Après cette démonstration, voyons ce que les essais ne prouvent pas encore.

Repère orateur — ne pas lire : Le statut « Dossier cohérent » décrit le contrôle de complétude, pas une décision de financement.

### Démonstration vidéo (5 min 45)

Lancer la vidéo (5 min 45 ; couverture de 0 à 1 s). Les repères sont relatifs à chaque séquence.

01 · Orientation

00:00–00:07 — L’entreprise textile BEMA veut former douze agents de production à la sécurité au travail et à la qualité des finitions.
00:07–00:14 — Elle utilise le conseiller de guichet, décrit son besoin et indique son budget.
00:14–00:22 — Le conseiller recommande ensuite le guichet des requêtes individuelles, et présente l’appel ouvert.
00:22–00:29 — Elle consulte ensuite les conditions de ce guichet, car chaque guichet a les siennes : cotisations à jour et droit de tirage suffisant, c’est-à-dire le montant qu’elle peut mobiliser.

[Transition · Préparer la demande · silence]

02 · Dépôt et contrôles

00:00–00:14 — BEMA choisit l’appel que le conseiller a recommandé. L’entreprise crée sa demande, donne un intitulé au projet et commence à remplir les rubriques.
00:14–00:27 — Elle indique d’abord les dates prévues de la formation, puis justifie son besoin. Dans les retombées attendues, elle écrit que les équipes seront mieux formées.
00:27–00:43 — BEMA choisit une formation en présentiel pour douze personnes. Dans le cahier des charges, elle décrit le module et fixe la cible de l’examen : au moins neuf contrôles sur dix correctement appliqués en situation.
00:43–00:57 — Elle répartit les participants, puis complète le budget : le coût de la formation, les frais pédagogiques, et la part de l’entreprise et celle du FMFP. Puis les annexes.
00:57–01:03 — Avant de continuer, BEMA demande au conseiller IA de relire son dossier.
01:03–01:12 — Le conseiller IA juge trop vague le résultat attendu de la rubrique « Retombées attendues » ; il rappelle la cible de neuf sur dix et signale le CV manquant.
01:12–01:25 — BEMA remplace le texte vague par cette cible dans « Retombées attendues ». La demande et le cahier des charges décrivent maintenant le même résultat, mesurable.
01:25–01:32 — Elle relance la vérification : le CV manquant empêche toujours l’envoi du dossier.
01:32–01:39 — L’entreprise ajoute un premier CV : le contrôle le marque aussitôt « à corriger ».
01:39–01:47 — La vérification signale quatre points à corriger, dont les dates et la signature.
01:47–02:02 — Les pièces étaient présentes, mais pas conformes. BEMA remplace donc le CV par une version qui suit le modèle demandé ; le contrôle porte sur la structure du document.
02:02–02:10 — Elle relance une dernière vérification : « Dossier cohérent ». C’est une indication sur l’ensemble du dossier, pas une décision finale. Ensuite, BEMA peut attendre un peu ou envoyer son dossier à l’équipe du FMFP. Dans cette démonstration, rien n’est envoyé.

[Transition · Place à l’évaluation · silence]

03 · Évaluation assistée

00:00–00:15 — Côté FMFP, l’évaluateur ouvre un dossier de test qui reprend le cas de BEMA, puis l’espace d’aide à l’évaluation, qui regroupe cinq outils pour préparer son avis.
00:15–00:35 — Le score indicatif donne un premier repère, en trois valeurs. 100 est la probabilité du modèle, arrondie. 89 applique ensuite les règles du FMFP : quelques remarques font baisser le score, sans l’éliminer. 29 sur 50 est l’avis de la grille : l’assistant d’évaluation ne peut pas encore tout noter, car certaines informations ne lui sont pas accessibles. Ce n’est pas un dossier mauvais : il manque des données, qui demandent une intervention humaine ou une recherche externe. Aucune de ces valeurs n’est la décision.
00:35–00:46 — Un critère est marqué « À compléter » : celui du plan annuel de formation. L’évaluateur ouvre le détail pour comprendre pourquoi.
00:46–01:02 — Il lit le plan et la lettre ; une preuve partielle doit être confirmée par l’évaluateur. Plus bas, chaque critère est relié à ses sources, et la grille reste vide.
01:02–01:12 — Il passe ensuite au contrôle de cohérence. Dans ce cas, l’outil ne signale aucun écart net entre la formation et son module.
01:12–01:22 — Il ouvre le module : poste visé, objectifs, compétences, puis participants et cible de neuf contrôles sur dix.
01:22–01:37 — Il consulte ensuite les dossiers comparables, déjà décidés. L’outil explique le rapprochement, par exemple une finalité de formation proche, sans en faire une preuve de qualité.
01:37–01:50 — Dans le calendrier prévu, il compare la durée : seize heures pour ce dossier, cent quarante pour le précédent. Le pourcentage de similarité mesure la ressemblance des textes, pas la qualité du dossier.
01:50–02:02 — Il demande à l’assistant d’évaluation ce qui étaye la pertinence et quoi vérifier. L’assistant d’évaluation répond à partir de la grille, avec les points à surveiller.
02:02–02:10 — Il ouvre la proposition d’appréciation. L’appréciation est le commentaire de l’évaluateur sur son jugement du dossier. L’outil peut la générer automatiquement par IA, mais l’évaluateur doit toujours relire et vérifier ce qui est correct. Ici, on voit les critères qu’une appréciation doit couvrir, en commençant par la pertinence.
02:10–02:29 — Dans la rubrique « Pertinence », il demande une reformulation en deux phrases, centrée sur la sécurité et les finitions, sans chiffre absent du dossier. L’outil propose un texte modifiable, que l’évaluateur vérifie avant de l’appliquer.
02:29–02:42 — Après relecture, il applique la proposition à la rubrique, puis l’insère comme appréciation, qu’il peut encore modifier. Il garde la main sur le texte.
02:42–02:54 — Il enregistre son commentaire en brouillon. La grille reste vide : l’outil a aidé à préparer l’avis, mais la décision suit le circuit habituel. Cette démonstration montre le parcours ; elle ne juge pas la qualité du dossier.

Après la vidéo : Après cette démonstration, voyons ce que les essais ne prouvent pas encore.

## 16. Ce que les essais ne prouvent pas encore

Durée indicative : 29 s

Le modèle prédictif a une limite. Sur 100 rejets réels, il en retrouve environ 40 au test classique, mais seulement 5 à 8 sur des dossiers plus récents. Il ne faut donc pas s’y fier pour détecter les rejets aujourd’hui. L’utilité des autres aides pour les équipes reste à mesurer lors des tests.

Transition : Il reste maintenant à mesurer leur effet sur le travail réel des équipes.

Repère orateur — ne pas lire : Les 5 à 8 sur 100 sont les rejets retrouvés par le modèle, parmi les dossiers réellement rejetés.

## 17. Comment mesurer l’apport de l’assistance ?

Durée indicative : 28 s

Je propose un pilote : comparer des dossiers similaires, avec et sans assistance. On suivrait trois choses : la qualité du dépôt, la qualité de l’aide et l’effort de traitement, c’est-à-dire le temps de travail réel de l’équipe, sans compter les jours d’attente. Ce pilote reste à mener, puis à suivre.

Transition : Ce pilote servira ensuite à décider ce qu’il faut améliorer, puis ce qu’il faut déployer.

Repère orateur — ne pas lire : Le pilote est une proposition à réaliser, pas un résultat déjà obtenu.

## 18. Bilan des livrables et prochaines étapes

Durée indicative : 31 s

En production, nous avons déjà l’historique, la messagerie et le tableau de bord. En préproduction, c’est-à-dire en test sur le serveur du FMFP : le score, les assistants et les dossiers comparables. Pour le contrôle du CV et les alertes, l’activation reste à confirmer. Je commencerais par valider ces aides avec les équipes, puis j’approfondirais l’aide au dépôt.

Transition : Je peux maintenant résumer l’apport du stage.

Repère orateur — ne pas lire : Distinguer état de mise en service et validation métier.

## 19. L’apport du stage

Durée indicative : 32 s

J’ai conçu, intégré et testé ces aides, de l’orientation à l’évaluation, à partir de données de dossiers réels. Les essais confirment leur fonctionnement technique ; il reste à mesurer leur effet sur la qualité des dossiers et le temps de travail. J’ai aussi appris à les intégrer dans des parcours déjà utilisés. Je retiens une idée simple : l’IA éclaire le dossier, l’humain garde la décision. Merci pour votre attention.

Repère orateur — ne pas lire : Terminer sur la contribution et sa limite, puis laisser le jury parler.

## Scénario de démonstration actuel

Le montage complet dure **5 min 45** et réunit trois prises avec deux cartons de transition muets, précédées d’une couverture de 0 à 1 s (`exports/final/Demo_FMFP_v6_transitions.mp4`).

- **Clip 1 · Orientation** : présenter le besoin textile, la proposition RIE39 et ses conditions. Une orientation ne vaut pas décision de financement.
- **Clip 2 · Dépôt et contrôles** : suivre le même brouillon, lire la réponse contextualisée du conseiller, préciser la cible, contrôler le CV volontairement incomplet, le remplacer par le CV fictif conforme et finir sur « Dossier cohérent ». Ne pas soumettre.
- **Clip 3 · Évaluation assistée** : montrer les sources de l’analyse, le contrôle de cohérence, les dossiers comparables, le chat et la reformulation de l’appréciation. Enregistrer le commentaire sans l’envoyer ; laisser la grille vide et ne prendre aucune décision.

Le texte de voix off calé sur les plans et les timecodes se trouve dans [`video-demo-script.md`](video-demo-script.md). Les règles de capture sont dans [`video/README.md`](video/README.md). Le critère 9/10 est une cible du scénario, pas un résultat de formation observé.

## Suivi de synchronisation Canva — 29 novembre 2026

- Présentation : « Soutenance Master.pptx » (`DAHbqu-TMDU`, 20 pages). La copie `DAHZmyx9m8I`, citée dans l’ancien `AGENTS.md`, n’existe plus.
- **Enregistré et relu le 29 novembre :** notes des pages 1 à 15 et 17 à 20. **Depuis, la version locale a changé pour les diapositives 1 à 10 : Canva ne reflète plus ces textes.** Les pages Canva 17 à 20 correspondent aux diapositives locales 16 à 19. La note de la page 5 garde la narration d’origine avec la nouvelle transition.
- **À faire à la main :** la page Canva 16 « Vérifications réalisées » est retirée du discours local, mais l’outil Canva ne sait pas supprimer une page. Elle garde son ancien texte ; la supprimer dans Canva, puis les numéros correspondront à ceux de la version locale.
- **Titre du jury :** la version locale et le mémoire donnent « Dr. » pour M. Mopolo ; Canva affiche encore « Pr » et devra être aligné à la prochaine synchronisation.
- **Visuel de la diapositive 10 :** `public/img/revision-retour-10.svg` est une image figée qui dit encore « réalisation plus longue » et « écart non quantifié ». Elle doit être régénérée à partir de sa source ; le texte local a été corrigé.
- Seules les notes du présentateur ont été modifiées ; les pages elles-mêmes (visuels, numéros imprimés 15/20, 17/20…) n’ont pas été touchées.
