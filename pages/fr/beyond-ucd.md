# Au-delà de l'UCD : cadres et approches de design pour le Web3

[État des lieux](lay-of-the-land.md) a couvert les bases : le design centré sur l'utilisateur (UCD), les heuristiques d'utilisabilité de Nielsen, celles d'ethereum.org pour le Web3, les modèles d'autoconservation du Bitcoin Design Guide et les nombreuses façons de connecter apps et portefeuilles. Cet article va un cran plus loin. L'UCD demande si un écran est utilisable. Les cadres ci-dessous demandent si nous construisons le bon produit, s'il reste cohérent d'un portefeuille, d'une chaîne, d'une personne et d'une année à l'autre, et s'il reste sûr quand quelqu'un essaie de tromper l'utilisateur.

Nous avons mené cette recherche en direct pendant le [call nº 20](/calls ':ignore') (2026/12/16), avec un assistant IA comme point de départ, puis nous avons vérifié et réécrit les résultats. Chaque entrée comporte une courte définition, son importance dans le Web3, un exemple tiré de Cardano quand nous en avons trouvé un, et des lectures. Chacune porte aussi une étiquette :

- **Établi** : pratique bien connue, appuyée sur de nombreux travaux.
- **Émergent** : gagne du terrain, mais les modèles et les outils se stabilisent encore.
- **Risque de hype** : à suivre, mais les promesses devancent ce qui a été livré.

?> Ceci est une carte, pas un programme de cours. Choisissez l'entrée qui correspond au problème devant vous, et venez à un [call](join-calls.md) nous dire ce qui manque.

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="Au-delà de l'UCD : un tour rapide des neuf sections" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>Processus et stratégie</li>
<li data-t="38.04"><span class="n">2</span>Comportement et cognition</li>
<li data-t="52.57"><span class="n">3</span>Accessibilité et inclusion</li>
<li data-t="70.10"><span class="n">4</span>Design de contenu et rédaction UX</li>
<li data-t="86.22"><span class="n">5</span>Éthique et sécurité</li>
<li data-t="99.24"><span class="n">6</span>Design systems et opérations</li>
<li data-t="111.48"><span class="n">7</span>La recherche dans les communautés</li>
<li data-t="127.60"><span class="n">8</span>Évolutions natives du Web3</li>
<li data-t="138.56"><span class="n">9</span>Le design à l'ère de l'IA</li>
</ol>
</div>

## 1. Processus et stratégie : avant l'écran :id=_1-process-and-strategy-before-the-screen

L'UCD suppose que vous savez déjà quoi construire. Ces cadres agissent en amont : ils décident de ce qui mérite d'être construit et le relient à tout ce qui l'entoure.

### Double Diamond (double diamant) · Établi :id=double-diamond-·-established

**Ce que c'est :** deux tours d'ouverture puis de resserrement. D'abord explorer largement le problème et retenir le bon. Ensuite explorer largement les solutions et choisir quoi livrer.

**Pourquoi le Web3 en a besoin :** les équipes Web3 sautent souvent le premier diamant. Elles partent d'une brique technique (« une Hydra head », « un smart contract ») et y plaquent une interface, sans se demander d'abord quel problème humain elle résout.

**Exemple :** avant de concevoir un jeu de cartes en ligne sur Hydra, demandez-vous pourquoi les joueurs se méfient des plateformes en ligne : mélanges truqués, collusion, retraits gelés. Alors seulement, décidez que des distributions vérifiables et un jeu off-chain rapide sont la réponse.

**À lire :** Design Council, *Framework for Innovation* (le Double Diamond) ; Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch* (le Double Diamond « revisité »).

### Jobs-to-be-Done et Outcome-Driven Innovation · Établi :id=jobs-to-be-done-and-outcome-driven-innovation-·-established

**Ce que c'est :** les gens n'achètent pas des fonctionnalités ni des tokens. Ils « embauchent » un produit pour avancer dans une situation précise, et vous pouvez mesurer s'il y parvient au regard des résultats qu'ils recherchent.

**Pourquoi le Web3 en a besoin :** cela perce le biais des habitués de la crypto. Personne ne veut d'un « héritage décentralisé ». Les gens veulent que leur famille puisse payer le crédit de la maison sans une longue procédure juridique.

**Exemple :** avant qu'un portefeuille n'ajoute une fonctionnalité de plus, interrogez des personnes qui ont récemment changé de portefeuille : qu'est-ce qui leur a fait quitter l'ancien, et pour quoi ont-elles « embauché » le nouveau ?

**À lire :** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX et Continuous Discovery · Établi :id=lean-ux-and-continuous-discovery-·-established

**Ce que c'est :** au lieu de rédiger des spécifications détaillées dès le départ, enchaîner de courtes boucles d'hypothèse, d'expérience et d'apprentissage, avec un contact régulier avec les utilisateurs et une liste explicite des hypothèses risquées.

**Pourquoi le Web3 en a besoin :** les smart contracts coûtent cher à auditer et sont difficiles à modifier une fois déployés. Tester une idée avec un prototype cliquable avant d'écrire des validateurs en Aiken ou en Plutus peut faire gagner des mois.

**Exemple :** avant de construire un contrat de partage des redevances pour une app de musique, testez avec une « fausse porte » (un bouton qui mène à une page « bientôt disponible ») si les auditeurs remarquent, ou même se soucient, que les artistes sont payés on-chain.

**À lire :** Jeff Gothelf et Josh Seiden, *Lean UX* ; Teresa Torres, *Continuous Discovery Habits*.

### Design de services et blueprints · Établi :id=service-design-and-blueprinting-·-established

**Ce que c'est :** cartographier tout le parcours de l'utilisateur dans le temps, avec tout ce qui se passe en coulisses : autres personnes, smart contracts, indexeurs, services off-chain et événements du monde réel.

**Pourquoi le Web3 en a besoin :** les produits Web3 échouent aux coutures entre l'app, le portefeuille, le layer 2, l'entrée depuis la monnaie fiduciaire et le monde juridique ou physique. Aucun écran ne montre à lui seul ces coutures.

**Exemple :** tout produit dont le parcours s'étend sur des années ou implique plusieurs personnes. Un produit d'héritage ou d'épargne à long terme va de la configuration, à travers des années d'inactivité, jusqu'à un certificat de décès, aux demandes des héritiers et à la récupération d'un portefeuille. Un jeu sur Hydra va d'une mise d'entrée on-chain, à travers le jeu off-chain, jusqu'au règlement, et doit fonctionner à nouveau quand quelqu'un se déconnecte en cours de route.

**À lire :** Andy Polaine, Lavrans Løvlie et Ben Reason, *Service Design: From Insight to Implementation*.

### Lequel choisir :id=which-one-to-reach-for

| Cadre | Il l'emporte quand… |
|---|---|
| Double Diamond | L'équipe est ancrée sur une fonctionnalité technique et doit reformuler le problème de l'utilisateur |
| JTBD / ODI | Vous entrez sur un marché traditionnel (musique, épargne, succession) face aux habitudes du Web2 ou hors ligne |
| Lean UX | Le temps d'ingénierie est rare et des hypothèses risquées doivent être testées avant d'écrire des contrats |
| Design de services | L'expérience couvre plusieurs canaux, personnes, longues durées ou passages au monde réel |

## 2. Comportement et cognition : comment les gens décident vraiment :id=_2-behavior-and-cognition-how-people-actually-decide

### Modèles mentaux · Établi :id=mental-models-·-established

**Ce que c'est :** les gens prédisent le fonctionnement d'un système à partir de métaphores qu'ils connaissent déjà (un compte bancaire, du liquide dans un portefeuille, une pile de jetons), pas à partir de la structure réelle de ses données.

**Pourquoi le Web3 en a besoin :** le modèle eUTxO de Cardano comporte un montant minimal d'ADA bloqué avec les tokens, du collatéral, et des UTxO qui ne se dépensent qu'une fois. Il heurte le modèle du « solde de compte » que les gens apportent de la banque et des chaînes à comptes. Quand l'interface laisse voir cette tuyauterie, les utilisateurs cessent de croire ce qu'ils voient.

**Exemple :** un utilisateur qui détient 100 ADA et quelques tokens ne peut pas envoyer la totalité des 100 ADA, car une partie doit rester avec les tokens. L'interface devrait l'expliquer comme « ADA conservés avec vos tokens », et non afficher une erreur sur des valeurs minimales d'UTxO.

**À lire :** Don Norman, *The Design of Everyday Things* (chapitres 1 et 2) ; Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/) ; Mai et al., *User Mental Models of Cryptocurrency Systems* (SOUPS 2020).

### Charge cognitive · Établi :id=cognitive-load-·-established

**Ce que c'est :** la mémoire de travail est petite. Un bon design supprime l'effort qui vient de l'interface elle-même, pour que les gens consacrent leur attention à la décision qui compte vraiment.

**Pourquoi le Web3 en a besoin :** celui qui passe toute son attention à décoder des hashs, des montants en lovelace et des adresses de scripts n'en a plus pour remarquer que la transaction fait quelque chose qu'il ne voulait pas.

**Exemple :** découper la configuration d'un contrat complexe en étapes à une seule décision, au lieu d'un écran unique avec des époques, des adresses de scripts et des champs datum.

**À lire :** les travaux de John Sweller sur la théorie de la charge cognitive ; Jon Yablonski, [*Laws of UX*](https://lawsofux.com/) (la loi de Miller, la loi de Hick et d'autres).

### Design comportemental et friction · Établi :id=behavioral-design-and-friction-·-established

**Ce que c'est :** régler la friction à dessein. La retirer des actions sûres et courantes, et ajouter des « ralentisseurs » volontaires avant celles qui sont irréversibles et très risquées.

**Pourquoi le Web3 en a besoin :** le Web2 optimise tout pour un seul clic. Avec l'autoconservation, signer sans effort est un danger. La friction au bon endroit évite des désastres.

**Exemple :** les coups joués dans une Hydra head peuvent être instantanés et se passer de fenêtre du portefeuille. Changer l'héritier d'un portefeuille, ou envoyer un gros montant à une nouvelle adresse, mérite un écran de vérification, une pause ou un délai de réflexion.

**À lire :** Daniel Kahneman, *Thinking, Fast and Slow* (pensée rapide et lente) ; BJ Fogg, *Tiny Habits* (le Fogg Behavior Model).

### Calibrage de la confiance · Émergent dans le Web3 :id=trust-calibration-·-emerging-in-web3

**Ce que c'est :** concevoir des signaux pour que les gens ne fassent pas aveuglément confiance à une app malveillante, ni n'abandonnent une app légitime par peur.

**Pourquoi le Web3 en a besoin :** les protocoles « trustless » demandent quand même aux gens de faire confiance à un frontend, à un audit et à un chemin de récupération. Trop de confiance et trop peu sont deux échecs.

**Exemple :** un jeu qui utilise un aléa vérifiable peut afficher un simple reçu « vérifier cette donne » que chacun peut contrôler, au lieu de demander aux joueurs de croire à l'équité sur parole ou de lire un article de cryptographie.

**À lire :** Rachel Botsman, *Who Can You Trust?* ; la recherche en sécurité utilisable sur la façon dont les gens comprennent les cryptomonnaies (articles SOUPS et CHI).

## 3. Accessibilité et inclusion :id=_3-accessibility-and-inclusion

### WCAG 2.2 et accessibilité cognitive · Établi :id=wcag-22-and-cognitive-accessibility-·-established

**Ce que c'est :** rendre les interfaces perceptibles, utilisables, compréhensibles et robustes pour les personnes en situation de handicap visuel, moteur, auditif ou cognitif.

**Pourquoi le Web3 en a besoin :** copier une seed phrase, comparer d'infimes différences entre adresses, des fenêtres de portefeuille qui expirent et des états signalés par la seule couleur : tout cela échoue à l'accessibilité de base. Cela exclut les personnes âgées, qui sont souvent précisément celles qui ont une épargne à protéger.

**Exemple :** un texte très contrasté, des délais généreux pour les connexions au portefeuille, des résumés de transaction lisibles par un lecteur d'écran, et des kits de récupération imprimables.

**À lire :** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### Faible débit, offline-first et appareils d'entrée de gamme · Établi :id=low-bandwidth-offline-first-and-low-end-devices-·-established

**Ce que c'est :** concevoir pour des connexions instables, des données mobiles chères et des téléphones Android d'entrée de gamme.

**Pourquoi le Web3 en a besoin :** Cardano a de fortes communautés de terrain en Afrique, en Amérique latine et en Asie du Sud-Est, où les lourds paquets JavaScript, les requêtes constantes et les médias en haute résolution ne tiennent pas.

**Exemple :** une app média qui adapte la qualité audio à la connexion, met les métadonnées en cache et garde légères les étapes du portefeuille, pour que les auditeurs sur une connexion 3G lente ne soient pas laissés de côté.

**À lire :** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) et les guides Core Web Vitals ; l'Inclusive Design Research Centre.

### Langage simple, localisation et adéquation culturelle · Établi :id=plain-language-localization-and-cultural-fit-·-established

**Ce que c'est :** adapter les interfaces à d'autres langues, écritures, mises en page de droite à gauche et habitudes locales face à l'argent, au lieu de traduire à la machine le jargon crypto anglais.

**Pourquoi le Web3 en a besoin :** des mots comme « stake », « burn », « epoch » ou « gas » ne se traduisent pas, ou prennent un sens littéral alarmant dans d'autres langues.

**Exemple :** donner un pourboire, être mécène et acheter sont des actes sociaux différents selon les cultures. Une fonctionnalité de soutien aux créateurs devrait employer celui qui se lit naturellement sur chaque marché.

**À lire :** W3C, bonnes pratiques d'*Internationalization* ; Sasha Costanza-Chock, *Design Justice*, et les [principes du Design Justice Network](https://designjustice.org/read-the-principles).

## 4. Design de contenu et rédaction UX :id=_4-content-design-and-ux-writing

### Le design de contenu comme couche de sécurité · Établi :id=content-design-as-a-safety-layer-·-established

**Ce que c'est :** structurer l'information et rédiger le texte de l'interface pour que les gens comprennent ce qui va se passer avant d'agir.

**Pourquoi le Web3 en a besoin :** une grande partie de ce qui ne va pas dans l'UX du Web3 est un problème de langage. Les interfaces montrent les rouages du registre (datum, redeemer, CBOR, lovelace) au lieu de ce que l'utilisateur essaie de faire et de ce qui va se passer.

**Exemple :** « Signer la transaction pour mettre à jour l'inline datum » devient « Confirmez Alice comme bénéficiaire : elle reçoit 50 % après 12 mois d'inactivité ».

**À lire :** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### Un seul vocabulaire, partout · Établi :id=one-vocabulary-everywhere-·-established

**Ce que c'est :** garder un glossaire commun à l'app, aux messages du portefeuille, à la documentation et aux messages d'erreur, pour qu'une même chose n'ait jamais trois noms.

**Pourquoi le Web3 en a besoin :** quand l'app dit « Déposer », le portefeuille « Verrouiller dans le script » et l'explorateur « Appel de contrat », les gens paniquent et abandonnent.

**Exemple :** une app sur Hydra choisit « Rejoindre », « Votre solde à cette table » et « Encaisser », et les emploie dans l'app, dans la documentation et dans ses publications, jamais « Commit UTxO » ni « Fanout ».

**À lire :** Carrie Hane et Mike Atherton, *Designing Connected Content* ; des guides de style publics comme [celui de GOV.UK](https://www.gov.uk/guidance/style-guide) et Shopify Polaris.

## 5. Éthique et sécurité :id=_5-ethics-and-safety

### Audits de design trompeur · Établi :id=deceptive-design-audits-·-established

**Ce que c'est :** repérer et supprimer les astuces d'interface qui poussent les gens vers des engagements financiers, une dépendance ou des pertes de vie privée qu'ils n'ont pas voulus.

**Pourquoi le Web3 en a besoin :** les incitations des tokens tentent les équipes : comptes à rebours, frais et slippage cachés, blocages précochés et mécaniques de FOMO. En Europe, le règlement sur les services numériques restreint aussi les interfaces trompeuses sur les plateformes en ligne (article 25).

**Exemple :** l'audit d'un jeu ou d'une app de trading qui vérifie que les frais sont annoncés d'emblée, que les probabilités sont claires et que rien ne pousse à « racheter » juste après une perte.

**À lire :** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### Aperçu des transactions et signature lisible · Émergent, en voie de devenir la norme :id=transaction-previews-and-readable-signing-·-emerging-becoming-standard

**Ce que c'est :** montrer le changement exact des soldes et des autorisations avant toute signature.

**Pourquoi le Web3 en a besoin :** on demande aux gens de signer des données de transaction brutes qu'ils ne peuvent pas lire, et la « signature à l'aveugle » est l'une des principales voies des wallet drainers. Plusieurs portefeuilles EVM simulent désormais la transaction avant la signature. Sur Cardano, les portefeuilles montrent les entrées et les sorties, mais la lisibilité varie beaucoup.

**Exemple :** un aperçu qui dit « Vous envoyez 50 ADA · Vous recevez 50 jetons de table · Rien d'autre ne quitte votre portefeuille ». Un court message lisible peut aussi voyager avec la transaction sous forme de métadonnées, selon la [CIP-20](https://cips.cardano.org/cip/CIP-0020) (étiquette de métadonnées 674), que beaucoup de portefeuilles et d'explorateurs affichent.

**À lire :** les fonctions de simulation de transactions de portefeuilles comme Rabby ; la spécification CIP-20.

### Concevoir contre les attaquants · Émergent :id=designing-against-attackers-·-emerging

**Ce que c'est :** concevoir en supposant que des attaquants cloneront votre frontend, imiteront votre domaine ou remplaceront une adresse copiée dans le presse-papiers.

**Pourquoi le Web3 en a besoin :** un frontend compromis peut vider des portefeuilles même quand le smart contract n'a aucune faille.

**Exemple :** des noms vérifiés et des carnets d'adresses pour les créateurs, afin que les fans ne donnent jamais de pourboire à un compte sosie ; l'affichage des premiers et derniers caractères de chaque adresse, avec un avertissement clair quand une adresse est nouvelle pour l'utilisateur.

**À lire :** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. Design systems et design ops pour petites équipes :id=_6-design-systems-and-design-ops-for-small-teams

### Design tokens · Établi :id=design-tokens-·-established

**Ce que c'est :** stocker les couleurs, les espacements, la typographie et les rayons d'angle sous forme de variables, écrites une fois et utilisées aussi bien en CSS que dans les apps mobiles et les outils de design.

**Pourquoi le Web3 en a besoin :** les petites équipes livrent en même temps une app web, une app mobile compagnon et des widgets intégrables, et n'ont pas d'heures à perdre à synchroniser les styles à la main.

**Exemple :** un kit partagé de composants propres à Cardano (un bouton de connexion, une pastille d'adresse, un formateur de montants en ADA et en tokens, une notification d'état de transaction) que chaque projet habille à sa marque.

**À lire :** le W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/) ; les écrits de Nathan Curtis sur les design systems (EightShapes).

### Des design ops légères pour équipes open source · Établi :id=lean-design-ops-for-open-source-teams-·-established

**Ce que c'est :** des habitudes légères qui permettent à un ou deux designers d'épauler plusieurs équipes surtout composées d'ingénieurs : modèles d'issues partagés, critiques asynchrones enregistrées, bibliothèque de composants vivante.

**Pourquoi le Web3 en a besoin :** les jeunes équipes de Cardano sont surtout des développeurs qui travaillent de façon asynchrone sur Discord et GitHub. Les fichiers de design que personne n'entretient se périment vite.

**Exemple :** un modèle d'issue « revue de design » sur GitHub, de courtes démonstrations enregistrées au lieu de réunions, et des composants documentés dans un outil comme Storybook, à côté du code.

**À lire :** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> Des outils gratuits et open source comme [Penpot](https://penpot.app/) prennent en charge les design tokens et les composants, et peuvent être auto-hébergés (voir [État des lieux](lay-of-the-land.md)).

## 7. La recherche dans les communautés pseudonymes et décentralisées :id=_7-research-in-pseudonymous-and-decentralized-communities

### Tests à distance non modérés · Établi :id=unmoderated-remote-testing-·-established

**Ce que c'est :** les gens accomplissent des tâches sur un prototype ou une version testnet à leur rythme, en enregistrant l'écran et la voix, sans avoir à révéler qui ils sont.

**Pourquoi le Web3 en a besoin :** beaucoup d'utilisateurs de crypto tiennent à leur pseudonymat et vivent dans des fuseaux horaires différents. Exiger des appels vidéo planifiés, caméra allumée, biaise la participation.

**Exemple :** tester l'arrivée de nouveaux utilisateurs sur le testnet preprod de Cardano avec un groupe de membres pseudonymes de la communauté, chacun doté d'un portefeuille de test déjà approvisionné.

**À lire :** Erika Hall, *Just Enough Research* ; les guides du Nielsen Norman Group sur les tests d'utilisabilité à distance.

### Les données on-chain comme recherche comportementale · Émergent en UX :id=on-chain-data-as-behavioral-research-·-emerging-in-ux

**Ce que c'est :** combiner ce que montre le registre public (où les gens abandonnent, transactions échouées, usage répété) avec des entretiens, pour comparer ce que les gens font et ce qu'ils disent.

**Pourquoi le Web3 en a besoin :** l'analytique du Web2 s'arrête à la frontière du portefeuille et est souvent bloquée par les outils de protection de la vie privée. Le registre, lui, enregistre publiquement des comportements réels.

**Exemple :** utiliser un indexeur comme Koios pour voir combien de personnes terminent l'étape 1 de la configuration d'un contrat mais jamais l'étape 2, puis en interroger quelques-unes pour comprendre pourquoi.

**À lire :** Sam Ladner, *Mixed Methods*.

!> Les données on-chain sont publiques, mais elles restent personnelles. Agrégez-les, ne ciblez personne en particulier, et dites quand vous les utilisez.

### Co-conception menée par la communauté et attentive à la gouvernance · Émergent :id=community-led-and-governance-aware-co-design-·-emerging

**Ce que c'est :** intégrer les retours et les priorités de design aux calls ouverts de la communauté et à la gouvernance on-chain, au lieu de les laisser à un seul chef de produit.

**Pourquoi le Web3 en a besoin :** depuis que le hard fork Plomin (janvier 2025) a achevé la gouvernance CIP-1694, beaucoup d'outils de Cardano rendent des comptes aux DReps, au trésor et à sa communauté, et non à une seule entreprise.

**Exemple :** des calls ouverts qui appliquent une grille heuristique commune à de vraies apps de Cardano et publient les résultats, pour que les équipes puissent les citer dans leurs propositions à Catalyst ou au trésor.

**À lire :** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. Évolutions natives du Web3 ces dernières années, et où en est Cardano :id=_8-web3-native-shifts-of-the-last-few-years-and-where-cardano-stands

### Passkeys et entrée sans seed phrase · Émergent, adoption rapide :id=passkeys-and-seedless-onboarding-·-emerging-adopting-fast

**Ce que c'est :** utiliser la biométrie ou le code PIN de l'appareil (Face ID, empreinte digitale, Windows Hello), via le standard WebAuthn, pour déverrouiller ou signer, au lieu de noter 24 mots dès le premier jour.

**Pourquoi le Web3 en a besoin :** cela supprime la plus haute marche à l'entrée, l'angoisse de la seed phrase, et les passkeys résistent au phishing parce qu'elles sont liées au domaine du site.

**Sur Cardano :** aujourd'hui, les passkeys protègent surtout une clé conservée sur l'appareil, ou déverrouillent un portefeuille intégré. Vérifier la signature d'une passkey directement dans un smart contract exigerait que la courbe correspondante (P-256) soit disponible on-chain ; vérifiez donc l'état actuel des fonctions intégrées de Plutus avant de bâtir votre design dessus.

**À lire :** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/) ; les recommandations de la FIDO Alliance sur les passkeys.

### Abstraction de compte et portefeuilles programmables · Établi sur les chaînes EVM, différent sur Cardano :id=account-abstraction-and-programmable-wallets-·-established-on-evm-chains-different-on-cardano

**Ce que c'est :** remplacer une clé unique par un portefeuille aux règles programmables : clés de session, plafonds de dépenses, récupération sociale, actions groupées.

**Pourquoi le Web3 en a besoin :** les gens peuvent jouer sans signer chaque coup, ou récupérer un compte sans point de défaillance unique.

**Sur Cardano :** il n'y a pas de modèle de comptes à abstraire, donc les mêmes idées se construisent autrement. Les scripts natifs offrent multisig et verrous temporels, les validateurs Plutus et Aiken peuvent imposer des règles de dépense, et les CIP de liaison avec les portefeuilles, comme la [CIP-103](https://cips.cardano.org/cip/CIP-0103) (signature groupée) et la [CIP-106](https://cips.cardano.org/cip/CIP-0106) (multisig), étendent ce que les apps peuvent demander à un portefeuille. Les « Babel fees », qui permettraient de payer les frais dans d'autres tokens que l'ADA, ont été proposées mais ne sont pas actives.

**À lire :** la spécification ERC-4337 d'Ethereum, pour le côté EVM ; les CIP de Cardano ci-dessus.

### Intents et abstraction de chaîne · Émergent, risque de hype :id=intents-and-chain-abstraction-·-emerging-hype-risk

**Ce que c'est :** l'utilisateur énonce le résultat voulu (« échanger 100 tokens contre des ADA », « rejoindre cette table »), et un autre logiciel règle l'itinéraire, les ponts et le choix des UTxO.

**Pourquoi le Web3 en a besoin :** cela masque la tuyauterie en plusieurs étapes, les passages entre couches et la contention qui survient quand beaucoup de monde essaie de dépenser le même UTxO.

**Sur Cardano :** le modèle eUTxO décrit déjà les transactions par leurs sorties, et plusieurs DEX de Cardano utilisent depuis longtemps des « batchers » d'ordres : l'utilisateur place un ordre, et un batcher l'exécute. Hydra sort les interactions rapides de la chaîne principale dans le même esprit.

!> « L'abstraction de chaîne » peut cacher des solvers centralisés, une garde des fonds par un tiers ou un risque de pont. Abstraire les étapes, c'est bien. Cacher qui détient les fonds ne l'est pas, et l'interface doit toujours le révéler.

**À lire :** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. Le design à l'ère de l'IA :id=_9-design-in-the-ai-era

### Recherche et prototypage assistés par l'IA · Pratique établie :id=ai-assisted-research-and-prototyping-·-established-practice

**Ce que c'est :** utiliser des modèles de langage pour résumer des entretiens, regrouper les constats d'une revue heuristique, éprouver des textes d'interface et construire des prototypes fonctionnels en quelques heures.

**Pourquoi le Web3 en a besoin :** une petite équipe peut comparer trois versions d'un écran de transaction échouée, ou d'un parcours d'appairage de portefeuille, en un seul après-midi.

**Exemple :** cet article, qui a commencé par une recherche assistée par l'IA lors d'un call en direct, puis a été vérifié, corrigé et réécrit par des personnes.

**À lire :** les articles du Nielsen Norman Group sur l'IA dans le travail d'UX.

### UI générative · Émergent, risque de hype :id=generative-ui-·-emerging-hype-risk

**Ce que c'est :** des interfaces qu'une IA assemble à la volée pour l'objectif de l'utilisateur, au lieu d'écrans fixes.

**Pourquoi le Web3 en a besoin :** un utilisateur pourrait écrire « répartis mon épargne à 60/40 entre mes enfants à partir de 2030 » et obtenir une carte de confirmation sur mesure. Cela ne marche que si des règles strictes empêchent l'IA d'inventer une adresse ou un nombre.

**Exemple :** un assistant rédige la règle en langage simple. Un écran fixe et testé, et non l'IA, montre exactement ce qui sera signé.

**À lire :** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### Ce qui a encore besoin d'un humain · Établi :id=what-still-needs-a-human-·-established

Calibrer la confiance, fixer des limites éthiques, assumer la responsabilité de pertes irréversibles, et l'empathie envers les utilisateurs vulnérables. Une IA peut produire un écran de signature convaincant, mais elle ne peut pas rendre de comptes quand quelqu'un perd son épargne, et les attaquants utilisent les mêmes outils pour créer des pages de phishing convaincantes. Rien de ce qui déplace de la valeur ou change la garde des fonds ne devrait reposer sur une interface générée seule : il faut des contrôles déterministes, une friction délibérée et des tests avec de vraies personnes.

## Où nous allons ensuite :id=where-we-go-next

De tout ce qui précède, trois directions sont aujourd'hui les plus rentables pour ceux qui construisent sur Cardano :

1. **Design de contenu et modèles mentaux pour l'eUTxO et Hydra** (sections 2 et 4). La plupart des apps Cardano butent sur la même chose : traduire la réalité du registre (UTxO, ADA minimal, collatéral, cycle de vie d'une Hydra head) dans un langage que les gens comprennent déjà. Cela ne demande aucun changement de contrat et améliore chaque écran.
2. **Blueprints de services pour les parcours à plusieurs personnes ou de longue durée** (section 1). Beaucoup des problèmes les plus difficiles surviennent entre les écrans : sur des jours ou des années, entre le portefeuille et l'app, entre la chaîne et le monde réel. Un blueprint montre ces points de défaillance avant qu'ils ne soient construits.
3. **UX de sécurité et entrée sans seed phrase** (sections 5 et 8). Des aperçus de transaction lisibles et une entrée par passkey, c'est ainsi que l'autoconservation atteindra des gens qui ne noteront jamais 24 mots.

Ce sont les candidats pour nos prochains [calls](join-calls.md) et articles. Si vous construisez sur Cardano et que l'un d'eux est votre problème du moment, [venez nous le dire](https://45b.io/#links).

?> **À suivre :** [Produits vs apps](products-vs-apps.md), ce qui fait tourner un produit une fois la première subvention dépensée.
