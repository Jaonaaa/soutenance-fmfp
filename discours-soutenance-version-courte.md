# Discours de la soutenance — version courte

## 1. Couverture

Bonjour aux membres du jury. Je vais vous présenter le projet mené pendant mon stage au Fonds Malgache de Formation Professionnelle, le FMFP. Il s’intitule « Conception d’un système intelligent de scoring, de recommandations et d’aide à la décision pour la gestion des financements de la formation professionnelle ». J’ai conçu une assistance pour faciliter l’analyse des demandes de financement et le suivi des corrections, en laissant la décision finale aux équipes.

*Transition* — Avant d’entrer dans le détail, voici le chemin que je vais suivre pour cette présentation.

## 2. Le fil de la présentation

Je pars du besoin, puis je présente la solution et sa construction. Je montre ensuite l’assistance en action, avant les preuves, les limites et la suite.

*Transition* — Je commence par les deux acteurs : l’entreprise et le FMFP.

## 3. Une demande de financement, deux besoins

À gauche, l’entreprise doit présenter un projet compréhensible. À droite, l’équipe du FMFP doit comprendre et vérifier le dossier. Un même dossier relie les deux côtés.

*Transition* — Reste à savoir comment une demande circule aujourd’hui, de la préparation au suivi.

## 4. Le parcours existe déjà

Le parcours compte six étapes, de la préparation au suivi. Le dossier répartit ses informations entre plusieurs rubriques : besoin, objectifs, modules, budget, pièces. Mon aide s’ajoute dans ce parcours, surtout à l’étape d’évaluation.

*Transition* — Ce parcours a un coût visible : le temps qu’il faut pour obtenir une décision.

## 5. Réserves et délais

Sur 129 dossiers dont les dates sont connues, le délai moyen est d’environ huit jours pour les 77 dossiers sans commentaire de réserve, contre dix-neuf jours pour les 51 dossiers avec au moins deux commentaires de réserve. Dans ces cas, le délai s’allonge avec le temps nécessaire à l’entreprise pour répondre et apporter les corrections demandées. L’assistance vise à repérer les problèmes plus tôt pour limiter les réserves évitables et les allers-retours qu’elles entraînent.

*Transition* — Les chiffres prennent tout leur sens avec un cas réel : celui de BEMA.

## 6. Une demande de formation textile

Prenons BEMA, une entreprise textile : douze agents à former à la sécurité et à la qualité des finitions. Son résultat attendu, « les équipes seront mieux formées », est trop vague pour être mesuré. On fixe donc une cible : au moins neuf contrôles sur dix correctement appliqués en situation.

*Transition* — Face à ce besoin, une question guide tout le projet.

## 7. Comment aider les entreprises à préparer des dossiers plus complets et cohérents, tout en facilitant leur analyse ?

La question : comment aider les entreprises à préparer des dossiers plus complets et cohérents, tout en facilitant leur analyse ? J’y réponds par trois objectifs : mieux orienter, mieux analyser, mieux suivre.

*Transition* — Pour y répondre, voici ce que j’ai pu réaliser pendant le stage.

## 8. Un périmètre à annoncer clairement

À gauche, ce qui est intégré : l’orientation, des contrôles et le suivi, avec une assistance surtout côté évaluateur. À droite, ce qui reste à étendre et à valider : la préparation guidée de bout en bout, la lecture des pièces et la pertinence métier.

*Transition* — Restait alors une décision technique majeure : où placer l’assistance dans la plateforme existante ?

## 9. Pourquoi un service interne ?

Premier choix : l’intégration directe, au couplage fort. Deuxième choix : le service externe, qui pose des questions de données et de coût. Troisième choix : la réécriture complète, longue et risquée. Face à ces trois options, j’ai retenu un service interne, qui préserve le parcours du FMFP.

*Transition* — Ce choix d’architecture ne s’est pas fait d’un coup : il a été construit par étapes.

## 10. Mon travail, du besoin à la solution

Pour construire ce service, j’ai avancé en cinq étapes : cadrer, éprouver, intégrer, tester, puis déployer. Chaque étape se faisait par itérations courtes, avec un backlog Trello et des revues régulières avec mon tuteur. Au cadrage, j’avais estimé la charge à 86 jours pour 84 jours ouvrés ; la réalisation a été plus longue, sans que je puisse la mesurer précisément. Au terme de ces étapes, deux risques restent ouverts : la confidentialité et la fiabilité du score.

*Transition* — Une fois le travail organisé, il fallait décider qui fait quoi entre la plateforme et le nouveau service.

## 11. Des responsabilités séparées

Pour que le service reste interne sans toucher au parcours officiel, les rôles sont séparés. À gauche, la plateforme garde l’accès et le parcours : écrans, droits, grille, suivi. À droite, le service analytique apporte les contrôles et l’assistance, à partir des données du dossier, qu’il consulte en lecture seule. Il n’écrit donc rien dans le dossier : la plateforme conserve les écritures. Une seule réserve : ses appels à un modèle de langage externe restent à valider pour la confidentialité.

*Transition* — Cette répartition prend tout son sens quand on suit BEMA, en commençant par l’orientation.

## 12. Avant le dépôt : trouver une orientation

Première fonctionnalité : le conseiller de guichet, qui oriente l’entreprise vers les dispositifs adaptés avant même le dépôt. BEMA lui décrit son besoin. Le conseiller écarte les dispositifs incompatibles, puis explique sa proposition : les requêtes individuelles et un appel à projets ouvert. Il oriente, sans promettre ni éligibilité ni financement.

*Transition* — Une fois orientée, BEMA passe à la rédaction de son dossier, et c’est là qu’intervient une deuxième aide.

## 13. Le conseiller IA éclaire le dossier

Deuxième fonctionnalité : le conseiller IA, qui relit le dossier et propose des objectifs mesurables avant l’envoi. BEMA demande un conseil sur son dossier. Le conseiller relie le résultat attendu au cahier des charges et propose une cible mesurable : neuf contrôles sur dix lors d’un examen en fin de formation. À elle de la vérifier.

*Transition* — Le dossier détaille le projet, mais il doit aussi s’appuyer sur des pièces justificatives, à commencer par le CV du formateur.

## 14. Le CV du formateur : quatre points à corriger

Ce contrôle, troisième fonctionnalité, vérifie la structure des pièces avant leur dépôt. J’ai testé le contrôle avec un CV incomplet. Il signale quatre points à corriger : dates, sections, mise en page et signature. Il vérifie la structure du document, pas les compétences du formateur. Je remplace ensuite le fichier.

*Transition* — Une fois ce CV corrigé, il reste à contrôler les autres annexes du dossier.

## 15. Vérifier les trois annexes avant l’envoi

Les trois annexes du dossier sont bien présentes : le plan annuel, la lettre de demande et le CV, désormais conforme. Le contrôle affiche alors « Dossier cohérent ». Attention, ce n’est pas une décision de financement : c’est un repère pour l’entreprise, et la demande reste d’ailleurs en brouillon. Pour voir ce parcours en situation, place à la démonstration. Nous suivrons d’abord l’entreprise, qui prépare et corrige sa demande, puis nous passerons de l’autre côté, avec l’évaluateur du FMFP qui l’analyse.

*Démonstration vidéo* — voir [`video-demo-script.md`](video-demo-script.md).

*Transition* — Après cette démonstration, il faut être honnête sur ce que les essais ne prouvent pas encore.

## 16. Ce que les essais ne prouvent pas encore

Le modèle prédictif a une limite. Sur 100 rejets réels, il en retrouve environ 40 au test classique, mais seulement 5 à 8 sur des dossiers plus récents : il ne faut pas s’y fier pour détecter les rejets. L’utilité des autres aides pour les équipes reste à mesurer.

*Transition* — Ces limites ne doivent pas rester théoriques : la vraie question est de mesurer l’apport réel de l’assistance.

## 17. Comment mesurer l’apport de l’assistance ?

Je propose un pilote : comparer des dossiers similaires, avec et sans assistance. On suivrait trois choses : la qualité du dépôt (complétude, réserves évitables), la qualité de l’aide (constats corrects, problèmes importants manqués) et l’effort de traitement (temps actif hors attentes, cycles de correction). Ce pilote reste à mener.

*Transition* — Ce pilote servira ensuite à décider quoi améliorer, puis quoi déployer.

## 18. Bilan des livrables et prochaines étapes

En production : l’historique, la messagerie et le tableau de bord. En préproduction, c’est-à-dire en test sur le serveur du FMFP : le score, les assistants et les dossiers comparables. Pour le contrôle du CV et les alertes, l’activation reste à confirmer. Je commencerais par valider ces aides avec les équipes, puis j’approfondirais l’aide au dépôt.

*Transition* — Pour conclure, je reprends ce que ce stage m’a apporté, au-delà des fonctionnalités livrées.

## 19. L’apport du stage

J’ai conçu, intégré et testé ces aides, de l’orientation à l’évaluation, à partir de données de dossiers réels. Les essais confirment leur fonctionnement technique ; il reste à mesurer leur effet sur la qualité des dossiers et le temps de travail. J’ai aussi appris à les intégrer dans un parcours déjà utilisé. L’IA éclaire le dossier, l’humain garde la décision. Merci pour votre attention.
