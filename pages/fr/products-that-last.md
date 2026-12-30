# Des produits qui durent : concevoir pour la pérennité

[Produits vs apps](products-vs-apps.md) a énuméré les modèles économiques qui peuvent maintenir en vie un projet Cardano. Cet article vous aide à en choisir un, à le tester et à l'intégrer au design du produit. Une question le traverse : **qui paie, pour quoi, et est-ce assez pour continuer ?**

<div class="hvideo">
<iframe src="/explainers/products-that-last/" title="Des produits qui durent : un tour rapide des neuf sections" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="121.38">
<li data-t="15.79"><span class="n">1</span>De bons produits ferment aussi</li>
<li data-t="31.43"><span class="n">2</span>Ce que veut dire pérenne</li>
<li data-t="43.17"><span class="n">3</span>Qui paie, et pour quoi</li>
<li data-t="57.24"><span class="n">4</span>Quatre chemins</li>
<li data-t="69.14"><span class="n">5</span>Suivez des frais</li>
<li data-t="79.73"><span class="n">6</span>Concevez la demande</li>
<li data-t="91.13"><span class="n">7</span>Testez avant de construire</li>
<li data-t="101.62"><span class="n">8</span>Pas qu'une question d'argent</li>
<li data-t="111.40"><span class="n">9</span>Votre plan en une page</li>
</ol>
</div>

## D'où vient cet article :id=where-this-article-comes-from

Lors du [call nº 18](/calls/design-call-18-2026-12-11 ':ignore') (2026/12/11), nous avons demandé à plusieurs équipes comment un projet peut subvenir à ses besoins. Chacune a apporté une réponse différente, tirée de sa propre expérience :

- **Ken-Erik**, un CTO qui a mené plusieurs apps de l'idée au financement : trouvez des revenus avant d'écrire du code.
- **Nat, d'AdaLink** : construisez d'abord ce qui peut rapporter le plus tôt, et laissez-le payer l'étape suivante.
- **Adriano, de GameChanger** : partagez de petits frais avec tous ceux qui rendent la transaction possible.
- **Newman, de Gimbalabs** : notez ce que cela coûte, votre propre temps compris, puis bâtissez une activité autour du produit.
- **Niels** : les transactions ne sont que les rails. Quel est le train, et quelle valeur apporte-t-il aux gens ?
- **Lucas, de 45B** : concevez dès le départ le flux d'argent dans le produit, et laissez aux gens la place de payer ce qu'ils jugent juste.

La conversation avait commencé lors du [call nº 17](/calls/design-call-17-2026-12-09 ':ignore') et s'est poursuivie lors des [nº 20](/calls/design-call-20-2026-12-16 ':ignore'), [nº 21](/calls/design-call-21-2026-12-18 ':ignore') et [nº 23](/calls/design-call-23-2026-12-23 ':ignore'). Nous avons ensuite élargi la recherche. Les sources sont en lien là où nous les utilisons.

## 1. De bons produits ferment aussi :id=_1-good-products-still-close

En 2026, des produits Cardano bien connus se sont heurtés au même mur. Voici les raisons qu'ils ont eux-mêmes données :

- **TapTools**, une plateforme d'analyse, [a annoncé en juin](https://crypto.news/cardano-analytics-platform-taptools-to-shut-down-after-4-years/) sa fermeture progressive après le cinquième départ d'un cadre dans l'année. « Les coûts d'infrastructure sont réels. Les coûts de développement sont réels. Les coûts d'assistance sont réels. »
- **Blockfrost**, une API sur laquelle reposent de nombreuses apps Cardano, [ferme son service mainnet le 2027/1/31](https://crypto.news/blockfrost-cardano-mainnet-api-shutdown/). Elle avait demandé au trésor environ 9,8 millions d'ADA pour passer sous la propriété de la communauté, et la proposition a expiré sans assez de votes.
- **Eternl**, un portefeuille, [a déclaré en décembre](https://x.com/eternlwallet/status/2132380943549661566) que la voie prévue vers la pérennité n'avait pas fonctionné. Il ouvre ses fonctionnalités Pro à tous et prévoit à la place de petits frais de service par transaction.

Aucun n'a invoqué un manque d'utilisateurs. Les gens peuvent dépendre d'un produit sans que rien, dans ce produit, ne transforme cela en revenus.

Ce n'est pas qu'un problème de Cardano. Dans l'enquête 2024 de Tidelift, [60 % des mainteneurs open source](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) ont dit ne pas être payés pour leur travail.

## 2. Que veut dire « pérenne » pour vous ? :id=_2-what-does-quotsustainablequot-mean-for-you

Tous les projets n'ont pas à devenir une entreprise. Lors du call nº 20, Newman a décrit le « test du crayon » qu'utilisait son grand-père : notez ce que vous dépensez, puis ce que vous gagnez. Il a ensuite ajouté la ligne que la plupart des gens oublient : **votre propre temps**. Cela donne quatre endroits où peut se trouver un projet :

| Niveau | Ce que cela veut dire | Suffisant quand… |
|---|---|---|
| **Loisir** | Vous payez les factures vous-même | Cela prend quelques heures par semaine et vous y prenez plaisir |
| **À l'équilibre** | Les revenus couvrent les factures, pas votre temps | Vous avez un autre revenu, ou c'est encore le début |
| **Pérenne** | Les revenus couvrent les factures et le temps de chacun | Des gens dépendent du produit |
| **Prospère** | Il reste de l'argent pour épargner, améliorer et grandir | Vous voulez passer à l'échelle, ou survivre à une mauvaise année |

<div class="vscroll">
<video controls preload="metadata" playsinline poster="/explainers/pencil-test.jpg" src="/explainers/pencil-test.mp4"></video>
<ol class="vscroll-cards">
<li data-t="0.00"><img src="img/videos/pencil-title.jpg" alt="" loading="lazy"><p><span class="t">0:00</span>Un crayon et une heure d'honnêteté : votre produit sera-t-il encore là dans un an ?</p></li>
<li data-t="9.71"><img src="img/videos/pencil-bills.jpg" alt="" loading="lazy"><p><span class="t">0:09</span>D'abord, les factures : 300 € par mois.</p></li>
<li data-t="23.52"><img src="img/videos/pencil-time.jpg" alt="" loading="lazy"><p><span class="t">0:23</span>Puis la ligne que la plupart oublient : leur temps. Le coût réel est de 1 900 €.</p></li>
<li data-t="34.88"><img src="img/videos/pencil-income.jpg" alt="" loading="lazy"><p><span class="t">0:34</span>Six salles à 50 € rapportent 300 €. Les deux personnes travaillent gratuitement.</p></li>
<li data-t="43.30"><img src="img/videos/pencil-levels.jpg" alt="" loading="lazy"><p><span class="t">0:43</span>Quatre niveaux, du loisir au prospère. Ils sont à l'équilibre.</p></li>
<li data-t="60.09"><img src="img/videos/pencil-target.jpg" alt="" loading="lazy"><p><span class="t">1:00</span>Pour couvrir leur temps : 38 salles à 50 €, ou 10 à 190 €.</p></li>
<li data-t="68.32"><img src="img/videos/pencil-grant.jpg" alt="" loading="lazy"><p><span class="t">1:08</span>Une subvention de 11 400 € dure 38 mois, ou six si le temps compte.</p></li>
<li data-t="80.75"><img src="img/videos/pencil-turn.jpg" alt="" loading="lazy"><p><span class="t">1:20</span>À vous : factures, temps, revenus.</p></li>
</ol>
</div>

### Un exemple chiffré :id=a-worked-example

Deux personnes gèrent une app de billetterie pour de petites salles. Le projet est fictif et les chiffres sont ronds, par mois :

| | Coût |
|---|---|
| Hébergement et API | 120 € |
| Outils et abonnements | 30 € |
| Comptable et entité juridique | 150 € |
| **Factures** | **300 €** |
| Deux personnes, 40 heures chacune, à 20 € l'heure | 1 600 € |
| **Factures et temps** | **1 900 €** |

Six salles qui paient 50 € rapportent 300 €. Le projet est à l'équilibre, et les deux personnes travaillent gratuitement. Pour être pérennes à ce prix, il leur faut **38 salles**. À 190 € par mois, il leur en faut **10**.

Ajoutez maintenant une subvention de 11 400 €. En ne comptant que les factures, elle dure 38 mois. En comptant le temps des gens, elle dure **six** mois. C'est avec le second chiffre qu'il faut planifier.

Le test transforme « nous avons besoin de financement » en questions sur lesquelles une équipe peut travailler. Pouvons-nous trouver 38 salles ? Le produit vaut-il 190 € pour dix d'entre elles ? Pouvons-nous réduire les factures ?

## 3. Qui paie, et pour quoi ? :id=_3-who-pays-and-for-what

Un produit est rarement seul. Il s'inscrit dans une chaîne : l'infrastructure rend le produit possible, quelqu'un utilise le produit pour fournir un service, et le service aide les gens au bout. **L'utilité circule dans un sens, et la valeur revient dans l'autre pour tout payer.**

<div class="kbart" role="img" aria-label="Quatre cases en ligne : infrastructure, produit, prestataire de services, utilisateurs. Une flèche au-dessus va de gauche à droite, avec la mention utilité. Une flèche en dessous va de droite à gauche, avec la mention valeur.">
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-weight="700"><text x="320" y="26" font-size="18" fill="#a5adde">Utilité : registres, preuves, service</text><path d="M20 48 H606" stroke="#7885ce" stroke-width="5" fill="none"/><path d="M604 36 L626 48 L604 60 Z" fill="#7885ce"/><g fill="#2a2a2a" stroke="#7885ce" stroke-width="2.5"><rect x="10" y="82" width="146" height="84" rx="12"/><rect x="168" y="82" width="146" height="84" rx="12"/><rect x="326" y="82" width="146" height="84" rx="12"/><rect x="484" y="82" width="146" height="84" rx="12"/></g><g font-size="19" fill="#f2f2ee"><text x="83" y="131">Infrastructure</text><text x="241" y="131">Produit</text><text x="399" y="120">Prestataire</text><text x="399" y="143">de services</text><text x="557" y="131">Utilisateurs</text></g><path d="M34 200 H620" stroke="#aaddaa" stroke-width="5" fill="none"/><path d="M36 188 L14 200 L36 212 Z" fill="#aaddaa"/><text x="320" y="238" font-size="18" fill="#aaddaa">Valeur : paiements, financement</text></g></svg>
</div>

Ce schéma vient de nos ateliers Web3. Lucas l'a construit en direct lors d'[une session d'atelier Web3](https://learn.45b.io/calls/ch4en-sess3-2026-09-16?t=5295&d=4) (le lien ouvre l'enregistrement à ce moment-là) : « Il nous faut un produit au-dessus de l'infrastructure, et il nous faut des entreprises qui utilisent les produits pour fournir des services à leurs clients. »

L'exemple était bien réel :

| Maillon de la chaîne | Exemple | Ce qu'il ajoute |
|---|---|---|
| Infrastructure | Cardano | Un registre que chacun peut vérifier et que personne ne peut modifier en douce |
| Produit | [Reeve](https://cardanofoundation.org/case-studies/reeve), de la Cardano Foundation | Publie des données financières on-chain |
| Prestataire de services | Grant Thornton, un cabinet de comptabilité et d'audit | Atteste les comptes de ses clients |
| Utilisateurs | Ses clients, et ceux qui se fient à ces comptes | La confiance dans les chiffres |

La flèche de retour montre comment une telle chaîne *devrait* fonctionner. Elle ne se dessine pas toute seule : à chaque maillon, quelqu'un doit décider de faire payer, et quelqu'un doit accepter de payer. Deux questions vous aident à situer votre projet :

- **Où sont les utilisateurs ?** La valeur ne circule que si quelqu'un au bout en profite. Les premiers clients les plus faciles sont souvent ceux de quelqu'un qui fournit déjà le service.
- **La base va-t-elle tenir ?** Si la valeur n'atteint jamais l'infrastructure, tout ce qui est au-dessus est menacé. La fermeture de Blockfrost a montré combien d'apps peuvent partager un seul maillon.

### Celui qui utilise et celui qui paie sont souvent deux personnes différentes :id=the-user-and-the-payer-are-often-different-people

| Qui paie | Pour quoi | Exemple |
|---|---|---|
| Les utilisateurs | Quelque chose qu'ils ressentent tout de suite | Un abonnement, un pourboire, des frais sur un échange |
| Les entreprises | Toucher des gens, économiser, réduire un risque | Une campagne, une piste d'audit, un contrat d'assistance |
| Les partenaires | Le droit de vendre votre produit ou de bâtir dessus | Une licence pour un pays |
| La communauté | Préserver ce dont elle dépend | Délégation, dons, temps bénévole |
| Le trésor ou une subvention | Un bien public, ou une première version | Catalyst, un retrait du trésor |

Concevez pour les deux. L'utilisateur doit ressentir le bénéfice, et le payeur doit le voir.

### Sept modèles, et où ils cassent :id=seven-models-and-where-they-break

[Produits vs apps](products-vs-apps.md) explique chacun d'eux. Voici comment choisir :

| Modèle | Qui paie | Convient quand… | Casse quand… |
|---|---|---|---|
| Valeur contre valeur | Les utilisateurs | Un [public restreint et engagé](https://www.descript.com/blog/article/what-is-value-for-value-v4v) adore le travail | Le public est large et occasionnel, ou personne n'est sollicité |
| Streaming de valeur | Les utilisateurs | L'usage est continu : audio, vidéo, jeu | Il faut recharger un portefeuille avant de ressentir la moindre valeur |
| Micropaiements à l'usage | Les utilisateurs, d'autres logiciels | Chaque usage a un prix clair et aucun compte n'est nécessaire | Le coût du paiement approche du prix |
| Délégation | Les soutiens, sans frais pour eux | Vous gérez une pool avec assez de stake pour produire des blocs régulièrement | La pool est petite et peut passer des époques entières sans bloc |
| Tokens comme adhésion | Les membres, des entreprises partenaires | L'avantage vaut la peine en soi | Les gens ne l'achètent que pour le revendre |
| Partage des revenus dans un contrat | Quiconque fait une transaction | Le volume est stable et les contributeurs sont connus | Il y a peu de volume à partager |
| Subventions | Trésor, fondations | Vous construisez la première version | C'est le seul revenu |

Jonathan, opérateur de stake pool, a évoqué la délégation lors du call nº 21 : les pools dépendent du volume de transactions. Sans lui, il ne leur reste rien pour financer des projets.

## 4. Quatre chemins pour y arriver :id=_4-four-ways-to-get-there

### Trouver des revenus avant de construire · Ken-Erik :id=find-revenue-before-you-build-·-ken-erik

**L'idée :** avant tout code, ses équipes ont mis l'idée par écrit, levé de petites sommes auprès de quelques premiers investisseurs et signé des partenaires sous licence dans différents pays. Chaque partenaire a payé une somme d'avance et s'est engagé sur des paiements annuels après le lancement. Il a chiffré le résultat : deux mois de travail pour au moins un an d'autonomie financière.

**Qui paie :** des partenaires qui gagneront eux-mêmes de l'argent avec le produit.

**Convient quand :** vous vendez à des entreprises, et le problème leur coûte de l'argent aujourd'hui.

**Attention à :** promettre un produit que vous ne livrerez peut-être pas. Mettez par écrit ce qui se passe s'il ne sort pas, et prenez un conseil juridique avant d'accepter l'argent d'investisseurs.

**Ce que cela apporte au design :** les partenaires ouvrent leurs portes. Ken-Erik s'est assis avec le personnel d'un assureur et a observé comment il traitait les documents avant de concevoir quoi que ce soit. C'est de la recherche utilisateur, payée par le modèle économique.

### Construire ce qui rapporte le plus tôt · AdaLink :id=build-what-earns-soonest-·-adalink

**L'idée :** AdaLink mène des campagnes marketing pour des projets Cardano. L'équipe a commencé par des campagnes pour des stake pools, mais a fait passer en premier les campagnes de tokens parce qu'elles pouvaient rapporter plus vite. Elle a passé deux ans à présenter son projet avant son premier financement, et maintient depuis des coûts très bas.

**Qui paie :** des entreprises qui veulent toucher des utilisateurs.

**Convient quand :** vous avez plusieurs idées et peu d'autonomie financière.

**Attention à :** laisser le revenu le plus rapide vous éloigner de votre raison de départ. Nat a aussi posé une question difficile : quand les ventes sont lentes, est-ce le produit ou le marché ?

**Le chiffre à copier :** le modèle d'AdaLink est conçu pour qu'un à trois clients payants fassent vivre toute l'activité. Nat a précisé que cela reste sur le papier. Connaissez-vous votre propre chiffre ?

### Partager les frais · GameChanger :id=share-the-fee-·-gamechanger

**L'idée :** quand une app construit une transaction via le portefeuille de GameChanger, de petits frais vont à ceux qui l'ont rendue possible. Ils alternent entre celui qui gère l'infrastructure et celui qui a amené cet utilisateur sur Cardano. Le parrainage n'a pas de date de fin et couvre toutes les apps auxquelles l'utilisateur se connecte.

**Qui paie :** la personne qui fait la transaction, un peu à chaque fois.

**Convient quand :** plusieurs acteurs contribuent à une même transaction, et il y a assez de volume.

**Attention à :** un faible volume, et des frais que les gens ne remarquent que plus tard. Les paiements faits directement dans le portefeuille, sans app, échappent à ces frais.

**L'argument plus large d'Adriano :** sur Cardano, celui qui construit la transaction décide qui y gagne, et il pense que c'est pour cela que les équipes d'infrastructure peinent. Les équipes de la section 1 ont donné d'autres raisons, mais c'est une bonne question à poser à votre propre produit : qui décide où va l'argent ?

### Apprendre ensemble · Gimbalabs :id=learn-it-together-·-gimbalabs

**L'idée :** un produit n'est pas encore une entreprise, et les compétences pour y arriver peuvent s'apprendre en groupe. Gimbalabs a commencé par elle-même : elle a réduit ses coûts, cherché ce qu'elle pouvait facturer et s'est enregistrée comme société d'intérêt public, pour pouvoir signer des contrats et demander des subventions.

**Qui paie :** cela dépend du projet. C'est ce que les participants viennent découvrir.

**Convient quand :** vous avez quelque chose que les gens utilisent et aucune idée de ce qu'il faut faire payer.

**Essayez :** le [Sustainability Hackathon](https://www.gimbalabs.com/sustainabilityhackathon) se déroule de janvier à juin, pour 30 équipes au maximum. Pour prétendre à une récompense, une équipe doit atteindre son propre objectif de pérennité deux mois de suite.

### Ce qu'ils ont en commun :id=what-they-have-in-common

Les quatre décident tôt **qui paie**, et façonnent le produit autour de cette personne. C'est aussi la vision de 45B. Le flux d'argent a sa place dans le parcours utilisateur, à côté de l'accueil et de l'assistance, et non dans une présentation aux investisseurs.

## 5. Suivez des frais :id=_5-follow-one-fee

Quelqu'un utilise une app pour échanger 100 ADA contre un token. Qui gagne ?

<div class="hvideo">
<iframe src="/explainers/follow-one-fee/" title="Suivez des frais : qui gagne lors d'un échange" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters">
<li data-t="8.85"><span class="n">1</span>Le réseau</li>
<li data-t="16.17"><span class="n">2</span>L'app</li>
<li data-t="18.73"><span class="n">3</span>Le portefeuille</li>
<li data-t="22.04"><span class="n">4</span>Le service de données</li>
<li data-t="26.15"><span class="n">5</span>Qui a formé l'utilisateur</li>
<li data-t="30.75"><span class="n">6</span>Qui décide ?</li>
</ol>
</div>

| Qui | Gagne-t-il quelque chose ? |
|---|---|
| **Le réseau** | Oui. Les frais de transaction vont dans un pot commun qui paie les stake pools, ceux qui leur délèguent et le trésor |
| **L'app** | Seulement si elle ajoute ses propres frais |
| **Le portefeuille** | Seulement s'il ajoute ses propres frais, ou si l'app en partage |
| **L'API qui a fourni les données** | Seulement si l'app ou le portefeuille paie un abonnement |
| **Celui qui a appris à l'utilisateur ce qu'est un portefeuille** | Presque jamais |

La première ligne est automatique. **Toutes les autres sont une décision de design**, et quand personne ne la prend, la réponse est zéro.

Avant d'ajouter des frais, sachez trois choses :

- **Les frais peuvent marcher, et ils peuvent disparaître.** Uniswap Labs, qui crée l'app la plus connue pour l'exchange Uniswap, a gagné plus de [50 millions de dollars grâce à des frais sur son site et son portefeuille](https://www.theblock.co/news/ecosystems/2024-08-13-uniswaps-cumulative-front-end-revenue-surpasses-50-million-310869). En décembre 2025, elle [a ramené ces frais à zéro](https://support.uniswap.org/hc/en-us/articles/20131678274957) dans le cadre d'[un nouvel accord avec sa communauté](https://blog.uniswap.org/unification).
- **Les très petits partages sont malaisés sur Cardano aujourd'hui.** Chaque paiement doit porter un minimum d'environ 1 ADA, vous ne pouvez donc pas envoyer un centime à cinq personnes. Rassemblez les parts et versez-les ensemble, une fois par semaine ou par mois.
- **Cela pourrait devenir plus facile.** Les [transactions imbriquées](https://product.cardano.intersectmbo.org/hardfork-planning/dijkstra/), prévues pour la mise à niveau Dijkstra, permettent à plusieurs acteurs d'ajouter chacun leur part à une même transaction. Vérifiez ce qui est actif avant de bâtir votre design dessus.

## 6. Concevez la demande :id=_6-design-the-ask

Demander de l'argent est une interface, et elle mérite autant de soin que l'accueil des utilisateurs. Lors du call nº 21, nous avons parlé de portefeuilles qui proposent une option de don dans leurs réglages. Avoir l'option à cet endroit ne suffit pas : elle doit faire partie du parcours.

**Placez-la là où les gens la voient.** Wikipédia a sorti son lien de don sur ordinateur d'un menu replié pour le mettre en haut de la page. Les gens étaient [13 fois plus susceptibles de cliquer](https://www.mediawiki.org/wiki/Reading/Web/Improving_Donation_Touchpoints).

**Demandez juste après la valeur.** Le meilleur moment est celui où quelque chose vient de marcher : un échange terminé, un fichier livré, un billet scanné. Le pire est avant que la personne ait vu ce que fait le produit.

**Suggérez un montant.** « Payez ce que vous voulez » semble généreux, mais oblige les gens à décider de ce qui est juste. Dans [trois expériences de terrain](https://pmc.ncbi.nlm.nih.gov/articles/PMC3358869), il y a souvent eu moins d'acheteurs quand ils pouvaient fixer le prix que quand celui-ci était fixe et bas. L'explication des auteurs est que les gens préfèrent s'en aller plutôt que de se sentir radins. Proposez deux ou trois montants et laissez le champ libre.

**Dites ce que cela paie.** « Soutenez-nous » est vague. Une phrase comme « 2 ADA font tourner les serveurs pendant une heure » est facile à se représenter (utilisez votre vrai chiffre). Une adresse de trésorerie publique permet à chacun de vérifier.

**Continuez à demander, poliment.** Thunderbird, l'app de messagerie, a attribué à de meilleurs appels et à une relation plus étroite avec les donateurs une [hausse de 21 % des dons en 2021](https://www.ghacks.net/2022/05/15/thunderbirds-donation-drive-revenue-rose-21-in-2021/). Répétez la demande de temps en temps, rendez-la facile à écarter et retenez la réponse.

| Au lieu de… | Essayez… |
|---|---|
| Un lien « Faire un don » en pied de page | Une ligne sur l'écran de réussite : « C'était gratuit. Envie que cela le reste ? » |
| Des frais qui n'apparaissent que dans le portefeuille | Les frais sur l'écran de vérification, avec ce qu'ils paient |
| Une case déjà cochée | Un choix clair, avec « Non merci » tout aussi facile à trouver |
| « Passez à Pro » | « Exportez pour votre comptable : 5 ADA par mois » |

!> C'est par l'argent que le design trompeur s'insinue. Les frais cachés, les cases précochées et la culpabilisation (« Non, je me fiche de l'open source ») peuvent rapporter plus ce mois-ci, et ils coûtent de la confiance. Voir « Éthique et sécurité » dans [Au-delà de l'UCD](beyond-ucd.md).

## 7. Testez avant de construire :id=_7-test-it-before-you-build-it

Un modèle économique est une supposition tant que personne ne paie. Vous pouvez le tester à aussi peu de frais qu'un prototype :

1. **Interrogez le passé.** « Que payez-vous pour cela aujourd'hui ? » vous en dit plus que « paieriez-vous pour cela ? »
2. **Affichez un prix.** Mettez-le sur la page d'accueil ou dans un prototype cliquable, et regardez ce que font les gens en y arrivant.
3. **Ouvrez une fausse porte.** Ajoutez l'option payante et comptez les clics. Dites ensuite honnêtement qu'elle n'est pas prête, et proposez de prévenir les gens.
4. **Vendez-le avant qu'il soit fini.** Un pilote signé ou une précommande est une preuve plus solide que cent inscriptions.
5. **Faites-le à la main.** Envoyez vous-même la facture aux trois premiers clients, avant d'écrire un contrat de paiement.

Gardez ensuite un œil sur quelques chiffres :

- Combien de personnes **reviennent** au bout d'un mois
- Combien **paient**, et combien paient une deuxième fois
- Votre **autonomie réelle** : l'argent restant, divisé par les factures et le temps
- Quelle part de vos revenus vient de votre **plus gros payeur**. Si c'est une subvention, vous savez sur quoi travailler ensuite

## 8. Durer n'est pas qu'une question d'argent :id=_8-lasting-is-not-only-about-money

- **Réduisez d'abord les factures.** Chaque tranche de 50 € économisée est un client que vous n'avez pas à trouver.
- **Ne vous accrochez pas à un seul crochet.** Utilisez des interfaces standard, pour pouvoir changer de fournisseur d'API, d'hébergeur ou de bibliothèque de portefeuille en quelques jours et non en quelques mois.
- **Partagez ce qui coûte cher.** Des projets qui ont besoin du même serveur, du même audit ou du même designer peuvent le payer ensemble.
- **L'open source est une promesse, pas un revenu.** Il permet à d'autres de poursuivre le travail si vous arrêtez. Il ne paie pas le travail à lui seul : l'hébergement, l'assistance et le travail sur mesure le peuvent.
- **Prenez une forme juridique quand il vous en faut une.** Les entreprises ont besoin de quelqu'un avec qui signer. Cela entraîne aussi des impôts et un comptable : mettez-les dans votre test du crayon.
- **Le financement peut aussi être continu.** Certains écosystèmes paient désormais des outils partagés [avec les revenus du protocole ou le rendement du staking](https://gitcoin.co/research/structural-funding-beyond-grants), plutôt qu'une subvention à la fois.
- **Prévoyez une bonne fin.** Si vous devez fermer, les gens ont besoin d'un préavis, d'un moyen d'exporter ce qui leur appartient et d'un endroit où aller. Blockfrost a donné à ses utilisateurs mainnet deux mois de préavis et indiqué des services vers lesquels migrer.

Niels a conclu le call nº 18 par une réflexion plus large. Ceux que nous appelons utilisateurs peuvent aussi être des **acteurs** : ils participent, contribuent et possèdent. Un produit que sa communauté viendrait sauver a quelque chose qu'aucun modèle de revenus n'apporte.

## 9. Votre plan de pérennité en une page :id=_9-your-one-page-sustainability-plan

Copiez ceci, remplissez-le avec votre équipe et prévoyez une heure. Laissez une ligne vide si vous ne savez pas. Les blancs sont vos prochaines étapes.

```text
NOTRE PRODUIT, EN UNE PHRASE :

NOTRE PLACE DANS LA CHAÎNE (infrastructure / produit / service / utilisateur) :

QUI L'UTILISE :
QUI PAIE (peut-être quelqu'un d'autre) :
POUR QUOI ILS PAIENT, AVEC LEURS MOTS :

TEST DU CRAYON, PAR MOIS
  Factures :
  Notre temps (heures x un tarif juste) :
  Revenus aujourd'hui :
  Niveau actuel (loisir / équilibre / pérenne / prospère) :
  Niveau visé dans 12 mois :
  Clients payants nécessaires pour y arriver :
  Autonomie réelle, en mois :

LE MOMENT OÙ NOUS DEMANDONS DE L'ARGENT (quel écran, juste après quoi) :
CE QUE NOUS DISONS QUE CELA PAIE :

LE TEST LE MOINS CHER QUE NOUS POUVONS MENER CE MOIS-CI :
QUEL RÉSULTAT NOUS FERAIT CHANGER D'AVIS :

SI NOUS DEVIONS ARRÊTER, QUE DEVIENNENT NOS UTILISATEURS :
```

## À vous de jouer :id=over-to-you

- **Remplissez le plan** et [dites-nous ce que vous avez trouvé](https://45b.io/#links), surtout si l'un de ces modèles marche pour vous, ou n'a pas marché.
- **Donnez votre avis sur de vrais projets.** Nous travaillons avec des projets Cardano sur leur design, et nous avons besoin de gens pour regarder les résultats et dire ce qu'ils en pensent. Cela prend quelques minutes à chaque fois, sans expérience technique ni de design. [Inscrivez-vous pour donner votre avis](/interventions#testing ':ignore').
- **Regardez la discussion** à l'origine de cet article : [call nº 18](/calls/design-call-18-2026-12-11 ':ignore').

?> Merci à Ken-Erik, Nat, Adriano, Newman, Niels et Jonathan d'avoir partagé ouvertement leur façon d'y réfléchir.
