# Produtos que duram: desenhar para a sustentabilidade

[Produtos vs. apps](products-vs-apps.md) enumerou os modelos de negócio que podem manter vivo um projeto da Cardano. Este artigo ajuda-te a escolher um, a testá-lo e a integrá-lo no design do produto. Há uma pergunta que o atravessa: **quem paga, pelo quê, e chega para continuar?**

<div class="hvideo">
<iframe src="/explainers/products-that-last/" title="Produtos que duram: uma visita rápida às nove secções" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="121.38">
<li data-t="15.79"><span class="n">1</span>Bons produtos também fecham</li>
<li data-t="31.43"><span class="n">2</span>O que é ser sustentável</li>
<li data-t="43.17"><span class="n">3</span>Quem paga, e pelo quê</li>
<li data-t="57.24"><span class="n">4</span>Quatro caminhos</li>
<li data-t="69.14"><span class="n">5</span>Segue uma taxa</li>
<li data-t="79.73"><span class="n">6</span>Desenha o pedido</li>
<li data-t="91.13"><span class="n">7</span>Testa antes de construir</li>
<li data-t="101.62"><span class="n">8</span>Não é só dinheiro</li>
<li data-t="111.40"><span class="n">9</span>O teu plano de uma página</li>
</ol>
</div>

## De onde vem este artigo :id=where-this-article-comes-from

Na [call n.º 18](/calls/design-call-18-2026-12-11 ':ignore') (2026/12/11) perguntámos a várias equipas como pode um projeto sustentar-se. Cada uma trouxe uma resposta diferente, da sua própria experiência:

- **Ken-Erik**, um CTO que levou várias apps da ideia ao financiamento: encontra receitas antes de escreveres código.
- **Nat, da AdaLink**: constrói primeiro o que puder render mais cedo e deixa que pague o passo seguinte.
- **Adriano, da GameChanger**: partilha uma pequena taxa com todos os que tornam a transação possível.
- **Newman, da Gimbalabs**: escreve quanto custa, incluindo o teu próprio tempo, e depois constrói um negócio à volta do produto.
- **Niels**: as transações são apenas os carris. Qual é o comboio, e que valor leva às pessoas?
- **Lucas, da 45B**: desenha o fluxo de dinheiro no produto desde o início e deixa espaço para que as pessoas paguem o que acham justo.

A conversa tinha começado na [call n.º 17](/calls/design-call-17-2026-12-09 ':ignore') e continuou na [n.º 20](/calls/design-call-20-2026-12-16 ':ignore'), na [n.º 21](/calls/design-call-21-2026-12-18 ':ignore') e na [n.º 23](/calls/design-call-23-2026-12-23 ':ignore'). Depois pesquisámos o tema de forma mais ampla. As fontes têm link onde as usamos.

## 1. Bons produtos também fecham :id=_1-good-products-still-close

Em 2026, produtos conhecidos da Cardano bateram na mesma parede. Estas são as razões que os próprios deram:

- **TapTools**, uma plataforma de análise, [anunciou em Junho](https://crypto.news/cardano-analytics-platform-taptools-to-shut-down-after-4-years/) que ia encerrar gradualmente após a quinta saída de um quadro sénior nesse ano. "Os custos de infraestrutura são reais. Os custos de desenvolvimento são reais. Os custos de suporte são reais."
- **Blockfrost**, uma API sobre a qual muitas apps da Cardano estão construídas, [vai encerrar o serviço na mainnet a 2027/1/31](https://crypto.news/blockfrost-cardano-mainnet-api-shutdown/). Tinha pedido ao tesouro cerca de 9,8 milhões de ADA para passar para a comunidade, e a proposta expirou sem votos suficientes.
- **Eternl**, uma carteira, [disse em Dezembro](https://x.com/eternlwallet/status/2132380943549661566) que o caminho previsto para a sustentabilidade não tinha resultado. Vai abrir as funcionalidades Pro a todos e planeia, em vez disso, uma pequena taxa de serviço por transação.

Nenhum deu como razão a falta de utilizadores. As pessoas podem depender de um produto sem que nada nele transforme isso em receita.

Isto não é só um problema da Cardano. No inquérito de 2024 da Tidelift, [60% dos mantenedores de open source](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) disseram que não são pagos pelo seu trabalho.

## 2. O que significa "sustentável" para ti? :id=_2-what-does-quotsustainablequot-mean-for-you

Nem todos os projetos têm de se tornar uma empresa. Na call n.º 20, Newman descreveu o "teste do lápis" que o avô usava: escreve o que gastas, depois o que ganhas. E acrescentou a linha que a maioria das pessoas deixa de fora: **o teu próprio tempo**. Isso dá quatro sítios onde um projeto pode estar:

| Nível | O que significa | Chega quando… |
|---|---|---|
| **Passatempo** | És tu que pagas as contas | Leva poucas horas por semana e dá-te gosto |
| **Ponto de equilíbrio** | As receitas cobrem as contas, mas não o teu tempo | Tens outro rendimento, ou ainda é cedo |
| **Sustentável** | As receitas cobrem as contas e o tempo de todos | Há pessoas que dependem do produto |
| **Próspero** | Sobra dinheiro para poupar, melhorar e crescer | Queres ganhar escala, ou sobreviver a um mau ano |

<div class="vscroll">
<video controls preload="metadata" playsinline poster="/explainers/pencil-test.jpg" src="/explainers/pencil-test.mp4"></video>
<ol class="vscroll-cards">
<li data-t="0.00"><img src="img/videos/pencil-title.jpg" alt="" loading="lazy"><p><span class="t">0:00</span>Um lápis e uma hora de honestidade: o teu produto ainda cá estará daqui a um ano?</p></li>
<li data-t="9.71"><img src="img/videos/pencil-bills.jpg" alt="" loading="lazy"><p><span class="t">0:09</span>Primeiro, as contas: 300 € por mês.</p></li>
<li data-t="23.52"><img src="img/videos/pencil-time.jpg" alt="" loading="lazy"><p><span class="t">0:23</span>Depois, a linha que a maioria deixa de fora: o tempo deles. O custo real é de 1900 €.</p></li>
<li data-t="34.88"><img src="img/videos/pencil-income.jpg" alt="" loading="lazy"><p><span class="t">0:34</span>Seis salas a 50 € trazem 300 €. As duas pessoas trabalham de graça.</p></li>
<li data-t="43.30"><img src="img/videos/pencil-levels.jpg" alt="" loading="lazy"><p><span class="t">0:43</span>Quatro níveis, do passatempo ao próspero. Eles estão no ponto de equilíbrio.</p></li>
<li data-t="60.09"><img src="img/videos/pencil-target.jpg" alt="" loading="lazy"><p><span class="t">1:00</span>Para cobrir o tempo deles: 38 salas a 50 €, ou 10 a 190 €.</p></li>
<li data-t="68.32"><img src="img/videos/pencil-grant.jpg" alt="" loading="lazy"><p><span class="t">1:08</span>Uma bolsa de 11 400 € dura 38 meses, ou seis quando o tempo conta.</p></li>
<li data-t="80.75"><img src="img/videos/pencil-turn.jpg" alt="" loading="lazy"><p><span class="t">1:20</span>É a tua vez: contas, tempo, receitas.</p></li>
</ol>
</div>

### Um exemplo completo :id=a-worked-example

Duas pessoas gerem uma app de bilhetes para salas pequenas. O projeto é fictício e os números são redondos, por mês:

| | Custo |
|---|---|
| Alojamento e APIs | 120 € |
| Ferramentas e assinaturas | 30 € |
| Contabilista e entidade legal | 150 € |
| **Contas** | **300 €** |
| Duas pessoas, 40 horas cada, a 20 € por hora | 1600 € |
| **Contas e tempo** | **1900 €** |

Seis salas a pagar 50 € trazem 300 €. O projeto fica no ponto de equilíbrio e as duas pessoas trabalham de graça. Para ser sustentável a esse preço, precisam de **38 salas**. A 190 € por mês, precisam de **10**.

Junta agora uma bolsa de 11 400 €. Contando só as contas, dura 38 meses. Contando o tempo das pessoas, dura **seis**. É com o segundo número que deves planear.

O teste transforma "precisamos de financiamento" em perguntas que uma equipa pode trabalhar. Conseguimos encontrar 38 salas? O produto vale 190 € para dez delas? Conseguimos baixar as contas?

## 3. Quem paga, e pelo quê? :id=_3-who-pays-and-for-what

Um produto raramente está sozinho. Faz parte de uma cadeia: a infraestrutura torna o produto possível, alguém usa o produto para prestar um serviço, e o serviço ajuda as pessoas no fim. **A utilidade corre num sentido, e o valor corre de volta no outro para pagar tudo.**

<div class="kbart" role="img" aria-label="Quatro caixas em linha: infraestrutura, produto, prestador de serviços, utilizadores. Uma seta por cima vai da esquerda para a direita, com a legenda utilidade. Uma seta por baixo vai da direita para a esquerda, com a legenda valor.">
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-weight="700"><text x="320" y="26" font-size="18" fill="#a5adde">Utilidade: registos, provas, serviço</text><path d="M20 48 H606" stroke="#7885ce" stroke-width="5" fill="none"/><path d="M604 36 L626 48 L604 60 Z" fill="#7885ce"/><g fill="#2a2a2a" stroke="#7885ce" stroke-width="2.5"><rect x="10" y="82" width="146" height="84" rx="12"/><rect x="168" y="82" width="146" height="84" rx="12"/><rect x="326" y="82" width="146" height="84" rx="12"/><rect x="484" y="82" width="146" height="84" rx="12"/></g><g font-size="19" fill="#f2f2ee"><text x="83" y="131">Infraestrutura</text><text x="241" y="131">Produto</text><text x="399" y="120">Prestador</text><text x="399" y="143">de serviços</text><text x="557" y="131">Utilizadores</text></g><path d="M34 200 H620" stroke="#aaddaa" stroke-width="5" fill="none"/><path d="M36 188 L14 200 L36 212 Z" fill="#aaddaa"/><text x="320" y="238" font-size="18" fill="#aaddaa">Valor: pagamentos, financiamento</text></g></svg>
</div>

Esta imagem vem dos nossos workshops de Web3. O Lucas construiu-a em direto numa [sessão de workshop de Web3](https://learn.45b.io/calls/ch4en-sess3-2026-09-16?t=5295&d=4) (o link abre a gravação nesse ponto): "Precisamos de um produto em cima da infraestrutura e precisamos de empresas que usem os produtos para prestar serviços aos seus clientes."

O exemplo aí era real:

| Elo da cadeia | Exemplo | O que acrescenta |
|---|---|---|
| Infraestrutura | Cardano | Um registo que qualquer pessoa pode verificar e ninguém pode alterar às escondidas |
| Produto | [Reeve](https://cardanofoundation.org/case-studies/reeve), da Cardano Foundation | Publica dados financeiros on-chain |
| Prestador de serviços | Grant Thornton, uma firma de contabilidade e auditoria | Atesta as contas dos seus clientes |
| Utilizadores | Os seus clientes e quem depende dessas contas | Confiança nos números |

A seta de volta é como uma cadeia destas *devia* funcionar. Não se desenha sozinha: em cada elo, alguém tem de decidir cobrar e alguém tem de aceitar pagar. Duas perguntas ajudam-te a situar o teu projeto:

- **Onde estão os utilizadores?** O valor só se move se alguém no fim beneficiar. Os primeiros clientes mais fáceis são muitas vezes os clientes de quem já presta o serviço.
- **A base vai durar?** Se o valor nunca chegar à infraestrutura, tudo o que está em cima fica em risco. O encerramento da Blockfrost mostrou quantas apps podem partilhar um só elo.

### Quem usa e quem paga são muitas vezes pessoas diferentes :id=the-user-and-the-payer-are-often-different-people

| Quem paga | O que paga | Exemplo |
|---|---|---|
| Utilizadores | Algo que sentem de imediato | Uma assinatura, uma gorjeta, uma taxa numa troca |
| Empresas | Chegar a pessoas, poupar dinheiro, reduzir riscos | Uma campanha, um registo de auditoria, um contrato de suporte |
| Parceiros | O direito de vender ou construir sobre o teu produto | Uma licença para um país |
| A comunidade | Manter algo de que depende | Delegação, donativos, tempo de voluntariado |
| O tesouro ou uma bolsa | Um bem público, ou uma primeira versão | Catalyst, um levantamento do tesouro |

Desenha para ambos. Quem usa tem de sentir o benefício, e quem paga tem de o ver.

### Sete modelos, e onde falham :id=seven-models-and-where-they-break

[Produtos vs. apps](products-vs-apps.md) explica cada um deles. Eis como escolher entre eles:

| Modelo | Quem paga | Serve quando… | Falha quando… |
|---|---|---|---|
| Valor por valor | Utilizadores | Um [público pequeno e dedicado](https://www.descript.com/blog/article/what-is-value-for-value-v4v) adora o trabalho | O público é vasto e ocasional, ou ninguém pede |
| Streaming de valor | Utilizadores | O uso é contínuo: áudio, vídeo, jogo | As pessoas têm de carregar uma carteira antes de sentirem qualquer valor |
| Micropagamentos por utilização | Utilizadores, outro software | Cada utilização tem um preço claro e não é precisa conta | O custo de pagar fica perto do preço |
| Delegação | Apoiantes, sem custo para eles | Tens uma pool com stake suficiente para produzir blocos com regularidade | A pool é pequena e pode passar épocas inteiras sem um bloco |
| Tokens como adesão | Membros, empresas parceiras | A regalia vale por si própria | As pessoas só o compram para o vender |
| Divisão de receitas num contrato | Quem faz transações | O volume é estável e os contribuidores são conhecidos | Há pouco volume para dividir |
| Bolsas | Tesouro, fundações | Estás a construir a primeira versão | É a única receita |

Jonathan, operador de uma stake pool, falou da delegação na call n.º 21: as pools dependem do volume de transações. Sem ele, não lhes sobra nada com que financiar projetos.

## 4. Quatro caminhos para lá chegar :id=_4-four-ways-to-get-there

### Encontrar receitas antes de construir · Ken-Erik :id=find-revenue-before-you-build-·-ken-erik

**A ideia:** antes de qualquer código, as equipas dele puseram a ideia por escrito, angariaram pequenos montantes junto de alguns investidores iniciais e assinaram com parceiros de licenciamento em vários países. Cada parceiro pagou algo à cabeça e comprometeu-se com pagamentos anuais após o lançamento. Nas contas dele, foram dois meses de trabalho em troca de pelo menos um ano de fôlego financeiro.

**Quem paga:** parceiros que vão eles próprios ganhar com o produto.

**Serve quando:** vendes a empresas e o problema já lhes custa dinheiro hoje.

**Atenção a:** prometer um produto que talvez não entregues. Põe por escrito o que acontece se não sair e procura aconselhamento jurídico antes de aceitares dinheiro de investidores.

**O que traz ao design:** os parceiros abrem as portas. Ken-Erik sentou-se com a equipa de uma seguradora e viu como tratavam os documentos antes de desenhar fosse o que fosse. Isso é investigação com utilizadores, paga pelo modelo de negócio.

### Construir o que rende mais cedo · AdaLink :id=build-what-earns-soonest-·-adalink

**A ideia:** a AdaLink faz campanhas de marketing para projetos da Cardano. Começou com campanhas para stake pools, mas pôs as campanhas de tokens em primeiro lugar porque podiam trazer receitas mais depressa. A equipa passou dois anos a apresentar o projeto até ao primeiro financiamento e, desde então, tem mantido os custos muito baixos.

**Quem paga:** empresas que querem chegar a utilizadores.

**Serve quando:** tens várias ideias e pouco fôlego financeiro.

**Atenção a:** deixar que a receita mais rápida te afaste da razão por que começaste. A Nat lembrou também uma pergunta difícil: quando as vendas são lentas, é do produto ou do mercado?

**O número a copiar:** o modelo da AdaLink está desenhado para que um a três clientes pagantes sustentem todo o negócio. A Nat deixou claro que isto ainda está no papel. Sabes qual é o teu número?

### Partilhar a taxa · GameChanger :id=share-the-fee-·-gamechanger

**A ideia:** quando uma app constrói uma transação através da carteira da GameChanger, uma pequena taxa vai para quem a tornou possível. Alterna entre quem opera a infraestrutura e quem trouxe esse utilizador para a Cardano. A referência não tem data de fim e cobre todas as apps a que o utilizador se liga.

**Quem paga:** quem faz a transação, um pouco de cada vez.

**Serve quando:** muitas partes contribuem para uma transação e há volume suficiente.

**Atenção a:** pouco volume, e taxas em que as pessoas só reparam mais tarde. Os pagamentos feitos diretamente na carteira, sem uma app, ficam fora desta taxa.

**O argumento mais amplo do Adriano:** na Cardano, quem constrói a transação decide quem ganha com ela, e ele acredita que é por isso que as equipas de infraestrutura têm dificuldades. As equipas da secção 1 deram outras razões, mas é uma boa pergunta para fazer sobre o teu próprio produto: quem decide para onde vai o dinheiro?

### Aprender em conjunto · Gimbalabs :id=learn-it-together-·-gimbalabs

**A ideia:** um produto ainda não é um negócio, e as competências para lá chegar podem aprender-se em grupo. A Gimbalabs começou por si própria: cortou custos, viu pelo que podia cobrar e registou-se como empresa de benefício público, para poder assinar contratos e candidatar-se a bolsas.

**Quem paga:** depende do projeto. É isso que os participantes vêm descobrir.

**Serve quando:** tens algo que as pessoas usam e nenhuma ideia do que cobrar.

**Experimenta:** o [Sustainability Hackathon](https://www.gimbalabs.com/sustainabilityhackathon) decorre de Janeiro a Junho, para até 30 equipas. Para se qualificar para uma recompensa, uma equipa tem de atingir a sua própria meta de sustentabilidade dois meses seguidos.

### O que têm em comum :id=what-they-have-in-common

Os quatro decidem cedo **quem paga** e moldam o produto à volta dessa pessoa. É também a visão da 45B. O fluxo de dinheiro pertence à jornada do utilizador, ao lado da entrada e do apoio, e não a uma apresentação para investidores.

## 5. Segue uma taxa :id=_5-follow-one-fee

Alguém usa uma app para trocar 100 ADA por um token. Quem ganha?

<div class="hvideo">
<iframe src="/explainers/follow-one-fee/" title="Segue uma taxa: quem ganha com uma troca" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters">
<li data-t="8.85"><span class="n">1</span>A rede</li>
<li data-t="16.17"><span class="n">2</span>A app</li>
<li data-t="18.73"><span class="n">3</span>A carteira</li>
<li data-t="22.04"><span class="n">4</span>O serviço de dados</li>
<li data-t="26.15"><span class="n">5</span>Quem ensinou o utilizador</li>
<li data-t="30.75"><span class="n">6</span>Quem decide?</li>
</ol>
</div>

| Quem | Ganha? |
|---|---|
| **A rede** | Sim. A taxa da transação vai para um bolo comum que paga às stake pools, a quem nelas delega e ao tesouro |
| **A app** | Só se acrescentar a sua própria taxa |
| **A carteira** | Só se acrescentar a sua própria taxa, ou se a app partilhar uma |
| **A API que forneceu os dados** | Só se a app ou a carteira pagar um plano |
| **Quem ensinou ao utilizador o que é uma carteira** | Quase nunca |

A primeira linha é automática. **Todas as outras são uma decisão de design**, e quando ninguém a toma, a resposta é zero.

Antes de acrescentares uma taxa, fica a saber três coisas:

- **As taxas podem funcionar, e podem ser retiradas.** A Uniswap Labs, que faz a app mais conhecida da exchange Uniswap, ganhou mais de [50 milhões de dólares com uma taxa no site e na carteira](https://www.theblock.co/news/ecosystems/2024-08-13-uniswaps-cumulative-front-end-revenue-surpasses-50-million-310869). Em Dezembro de 2025, [pôs essa taxa a zero](https://support.uniswap.org/hc/en-us/articles/20131678274957) no âmbito de [um novo acordo com a sua comunidade](https://blog.uniswap.org/unification).
- **Divisões muito pequenas são pouco práticas na Cardano de hoje.** Cada pagamento tem de levar um mínimo de cerca de 1 ADA, por isso não podes enviar um cêntimo a cada uma de cinco pessoas. Junta as partes e paga-as de uma vez, uma vez por semana ou por mês.
- **Isto pode ficar mais fácil.** As [transações aninhadas](https://product.cardano.intersectmbo.org/hardfork-planning/dijkstra/), planeadas para a atualização Dijkstra, permitem que várias partes acrescentem cada uma a sua parte a uma só transação. Confirma o que já está ativo antes de desenhares a contar com isso.

## 6. Desenha o pedido :id=_6-design-the-ask

Pedir dinheiro é uma interface e merece o mesmo cuidado que a entrada de novos utilizadores. Na call n.º 21 falámos de carteiras que têm uma opção de donativo nas definições. Tê-la lá não chega: tem de fazer parte da jornada.

**Põe-no onde as pessoas o vejam.** A Wikipédia passou o link de donativos na versão desktop de um menu recolhido para o topo da página. As pessoas ficaram [13 vezes mais propensas a clicar](https://www.mediawiki.org/wiki/Reading/Web/Improving_Donation_Touchpoints).

**Pede logo a seguir ao valor.** O melhor momento é quando algo acabou de funcionar: uma troca concluída, um ficheiro entregue, um bilhete validado. O pior é antes de a pessoa ter visto o que o produto faz.

**Sugere um valor.** "Paga o que quiseres" soa generoso, mas obriga as pessoas a decidir o que é justo. Em [três experiências de campo](https://pmc.ncbi.nlm.nih.gov/articles/PMC3358869), houve muitas vezes menos gente a comprar quando podia escolher o preço do que quando o preço era fixo e baixo. A explicação dos autores é que as pessoas preferem ir-se embora a sentirem-se forretas. Oferece dois ou três valores e deixa o campo aberto.

**Diz o que paga.** "Apoia-nos" é vago. Algo como "2 ADA mantêm os servidores a funcionar durante uma hora" é fácil de imaginar (usa o teu número real). Um endereço público da tesouraria permite a qualquer pessoa verificar.

**Continua a pedir, com delicadeza.** O Thunderbird, a app de email, atribuiu a melhores apelos e a uma relação mais próxima com os doadores um [aumento de 21% nos donativos em 2021](https://www.ghacks.net/2022/05/15/thunderbirds-donation-drive-revenue-rose-21-in-2021/). Repete o pedido de vez em quando, torna-o fácil de dispensar e lembra-te da resposta.

| Em vez de… | Experimenta… |
|---|---|
| Um link "Doar" no rodapé | Uma linha no ecrã de sucesso: "Isto foi gratuito. Queres que continue assim?" |
| Uma taxa que só aparece na carteira | A taxa no ecrã de revisão, com o que ela paga |
| Uma caixa já assinalada | Uma escolha clara, com "Não, obrigado" igualmente fácil de encontrar |
| "Passa para Pro" | "Exporta para o teu contabilista: 5 ADA por mês" |

!> É no dinheiro que o design enganador se infiltra. Taxas escondidas, caixas pré-assinaladas e culpa ("Não, não quero saber do open source") podem render mais este mês, e custam confiança. Vê "Ética e segurança" em [Para lá do UCD](beyond-ucd.md).

## 7. Testa antes de construir :id=_7-test-it-before-you-build-it

Um modelo de negócio é um palpite até alguém pagar. Podes testá-lo de forma tão barata como um protótipo:

1. **Pergunta pelo passado.** "O que pagas hoje por isto?" diz-te mais do que "pagarias por isto?"
2. **Mostra um preço.** Põe-no na página de entrada ou num protótipo clicável e observa o que as pessoas fazem quando lá chegam.
3. **Abre uma porta falsa.** Acrescenta a opção paga e conta os cliques. Depois diz com honestidade que ainda não está pronta e oferece-te para avisar as pessoas.
4. **Vende antes de estar acabado.** Um piloto assinado ou uma pré-encomenda é prova mais forte do que cem inscrições.
5. **Faz à mão.** Envia tu mesmo a fatura aos três primeiros clientes, antes de escreveres um contrato de pagamento.

Depois, vai acompanhando alguns números:

- Quantas pessoas **voltam** ao fim de um mês
- Quantas **pagam**, e quantas pagam uma segunda vez
- O teu **fôlego real**: o dinheiro que resta, dividido pelas contas e pelo tempo
- Quanto da tua receita vem do **maior pagador**. Se for uma bolsa, já sabes no que trabalhar a seguir

## 8. Durar não é só uma questão de dinheiro :id=_8-lasting-is-not-only-about-money

- **Primeiro, baixa as contas.** Cada 50 € poupados são um cliente que não precisas de encontrar.
- **Não te pendures num só gancho.** Usa interfaces standard, para poderes mudar de fornecedor de API, de alojamento ou de biblioteca de carteiras em dias e não em meses.
- **Partilha o que é caro.** Projetos que precisam do mesmo servidor, auditoria ou designer podem pagá-lo em conjunto.
- **Open source é uma promessa, não uma receita.** Permite que outros continuem o trabalho se parares. Por si só não paga o trabalho: o alojamento, o suporte e o trabalho à medida podem pagar.
- **Arranja uma forma legal quando precisares.** As empresas precisam de alguém com quem assinar. Também traz impostos e um contabilista, por isso inclui-os no teu teste do lápis.
- **O financiamento também pode ser contínuo.** Alguns ecossistemas já pagam ferramentas partilhadas [com receitas do protocolo ou rendimento de staking](https://gitcoin.co/research/structural-funding-beyond-grants), em vez de uma bolsa de cada vez.
- **Planeia um bom fim.** Se tiveres de fechar, as pessoas precisam de aviso, de uma forma de exportar o que é delas e de um sítio para onde ir. A Blockfrost deu aos utilizadores da mainnet dois meses de aviso e indicou serviços para onde mudar.

Niels fechou a call n.º 18 com uma ideia mais ampla. As pessoas a quem chamamos utilizadores também podem ser **atores**: participam, contribuem e são donas. Um produto cuja comunidade avançaria para o salvar tem algo que nenhum modelo de receitas dá.

## 9. O teu plano de sustentabilidade numa página :id=_9-your-one-page-sustainability-plan

Copia isto, preenche-o com a tua equipa e reserva uma hora. Deixa uma linha em branco se não souberes. Os espaços em branco são os teus próximos passos.

```text
O NOSSO PRODUTO, NUMA FRASE:

ONDE ESTAMOS NA CADEIA (infraestrutura / produto / serviço / utilizador):

QUEM O USA:
QUEM PAGA (pode ser outra pessoa):
O QUE PAGAM, NAS PALAVRAS DELES:

TESTE DO LÁPIS, POR MÊS
  Contas:
  O nosso tempo (horas x um valor justo):
  Receitas hoje:
  Nível atual (passatempo / equilíbrio / sustentável / próspero):
  Nível que queremos daqui a 12 meses:
  Clientes pagantes necessários para lá chegar:
  Fôlego real, em meses:

O MOMENTO EM QUE PEDIMOS DINHEIRO (que ecrã, logo a seguir a quê):
O QUE DIZEMOS QUE PAGA:

O TESTE MAIS BARATO QUE PODEMOS FAZER ESTE MÊS:
QUE RESULTADO NOS FARIA MUDAR DE IDEIAS:

SE TIVÉSSEMOS DE PARAR, O QUE ACONTECE AOS NOSSOS UTILIZADORES:
```

## Agora é contigo :id=over-to-you

- **Preenche o plano** e [conta-nos o que descobriste](https://45b.io/#links), sobretudo se um destes modelos funciona contigo, ou não funcionou.
- **Dá feedback sobre projetos reais.** Estamos a trabalhar com projetos da Cardano no seu design e precisamos de pessoas que olhem para os resultados e digam o que acham. Leva poucos minutos de cada vez e não é preciso experiência técnica nem de design. [Inscreve-te para dar feedback](/interventions#testing ':ignore').
- **Vê a discussão** que deu origem a isto: [call n.º 18](/calls/design-call-18-2026-12-11 ':ignore').

?> Obrigado a Ken-Erik, Nat, Adriano, Newman, Niels e Jonathan por partilharem abertamente como pensam sobre isto.
