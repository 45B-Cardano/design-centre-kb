# Para lá do UCD: enquadramentos e abordagens de design para a Web3

[O estado da arte](lay-of-the-land.md) cobriu o básico: o design centrado no utilizador (UCD), as heurísticas de usabilidade de Nielsen, as heurísticas da ethereum.org para a Web3, os padrões de autocustódia do Bitcoin Design Guide e as muitas formas de ligar apps e carteiras. Este artigo dá mais um passo. O UCD pergunta se um ecrã é usável. Os enquadramentos abaixo perguntam se estamos a construir o produto certo, se ele se mantém coerente entre carteiras, cadeias, pessoas e anos, e se continua seguro quando alguém tenta enganar o utilizador.

Pesquisámos isto em direto na [call n.º 20](/calls ':ignore') (2026/12/16), com um assistente de IA como ponto de partida, e depois verificámos e reescrevemos os resultados. Cada entrada tem uma definição curta, porque importa na Web3, um exemplo da Cardano quando encontrámos um, e onde ler mais. Cada uma tem também uma etiqueta:

- **Estabelecido**: prática bem conhecida, com muito trabalho por trás.
- **Emergente**: a ganhar terreno, mas com padrões e ferramentas ainda a assentar.
- **Risco de hype**: vale a pena acompanhar, mas as promessas vão à frente do que já foi entregue.

?> Isto é um mapa, não um programa de curso. Escolhe a entrada que corresponde ao problema que tens à frente e vem a uma [call](join-calls.md) dizer-nos o que falta.

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="Para lá do UCD: uma visita rápida às nove secções" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>Processo e estratégia</li>
<li data-t="38.04"><span class="n">2</span>Comportamento e cognição</li>
<li data-t="52.57"><span class="n">3</span>Acessibilidade e inclusão</li>
<li data-t="70.10"><span class="n">4</span>Design de conteúdo e escrita de UX</li>
<li data-t="86.22"><span class="n">5</span>Ética e segurança</li>
<li data-t="99.24"><span class="n">6</span>Design systems e operações</li>
<li data-t="111.48"><span class="n">7</span>Investigação em comunidades</li>
<li data-t="127.60"><span class="n">8</span>Mudanças nativas da Web3</li>
<li data-t="138.56"><span class="n">9</span>Design na era da IA</li>
</ol>
</div>

## 1. Processo e estratégia: antes do ecrã :id=_1-process-and-strategy-before-the-screen

O UCD parte do princípio de que já sabes o que construir. Estes enquadramentos atuam a montante: decidem o que vale a pena construir e ligam-no a tudo o que está à volta.

### Double Diamond (duplo diamante) · Estabelecido :id=double-diamond-·-established

**O que é:** duas rondas de abrir e afunilar. Primeiro, explorar o problema em toda a sua amplitude e fixar o certo. Depois, explorar soluções em amplitude e fixar o que entregar.

**Porque é que a Web3 precisa disto:** as equipas de Web3 saltam muitas vezes o primeiro diamante. Partem de uma peça técnica ("uma Hydra head", "um smart contract") e encaixam-lhe uma interface, sem perguntar antes que problema humano resolve.

**Exemplo:** antes de desenhar um jogo de cartas online em Hydra, pergunta porque é que os jogadores desconfiam das plataformas online: baralhos viciados, conluio, levantamentos congelados. Só então decide que a resposta são distribuições verificáveis e jogo rápido off-chain.

**Ler:** Design Council, *Framework for Innovation* (o Double Diamond); Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch* (o Double Diamond "renovado").

### Jobs-to-be-Done e Outcome-Driven Innovation · Estabelecido :id=jobs-to-be-done-and-outcome-driven-innovation-·-established

**O que é:** as pessoas não compram funcionalidades nem tokens. "Contratam" um produto para avançar numa situação concreta, e podes medir se ele o faz bem face aos resultados que elas querem.

**Porque é que a Web3 precisa disto:** corta a direito o viés de quem é nativo das cripto. Ninguém quer "herança descentralizada". Querem que a família consiga pagar a casa sem um longo processo legal.

**Exemplo:** antes de uma carteira acrescentar mais uma funcionalidade, entrevista pessoas que mudaram de carteira há pouco tempo e pergunta o que as fez deixar a antiga e para que "contrataram" a nova.

**Ler:** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX e Continuous Discovery · Estabelecido :id=lean-ux-and-continuous-discovery-·-established

**O que é:** em vez de escrever especificações detalhadas à partida, fazer ciclos curtos de hipótese, experiência e aprendizagem, com contacto regular com utilizadores e uma lista explícita de pressupostos arriscados.

**Porque é que a Web3 precisa disto:** os smart contracts são caros de auditar e difíceis de mudar depois de publicados. Testar uma ideia com um protótipo clicável antes de escrever validadores em Aiken ou Plutus pode poupar meses.

**Exemplo:** antes de construir um contrato de divisão de royalties para uma app de música, testa com uma "porta falsa" (um botão que leva a uma página "em breve") se os ouvintes sequer reparam, ou se importam, que os artistas são pagos on-chain.

**Ler:** Jeff Gothelf e Josh Seiden, *Lean UX*; Teresa Torres, *Continuous Discovery Habits*.

### Design de serviços e blueprints · Estabelecido :id=service-design-and-blueprinting-·-established

**O que é:** mapear toda a jornada do utilizador ao longo do tempo, com tudo o que acontece nos bastidores: outras pessoas, smart contracts, indexadores, serviços off-chain e acontecimentos do mundo real.

**Porque é que a Web3 precisa disto:** os produtos Web3 falham nas costuras entre app, carteira, layer 2, entrada a partir de moeda fiduciária e o mundo legal ou físico. Nenhum ecrã sozinho mostra essas costuras.

**Exemplo:** qualquer produto cuja jornada dure anos ou envolva várias pessoas. Um produto de herança ou de poupança a longo prazo vai da configuração, passando por anos de inatividade, até uma certidão de óbito, os pedidos dos herdeiros e a recuperação de uma carteira. Um jogo em Hydra vai de uma entrada on-chain, passando pelo jogo off-chain, até à liquidação, e tem de voltar a funcionar quando alguém se desliga a meio.

**Ler:** Andy Polaine, Lavrans Løvlie e Ben Reason, *Service Design: From Insight to Implementation*.

### Qual escolher :id=which-one-to-reach-for

| Enquadramento | Ganha aos outros quando… |
|---|---|
| Double Diamond | A equipa está presa a uma funcionalidade técnica e precisa de reenquadrar o problema do utilizador |
| JTBD / ODI | Vais entrar num mercado tradicional (música, poupança, planeamento sucessório) e competir com hábitos da Web2 ou offline |
| Lean UX | O tempo de engenharia é escasso e há pressupostos arriscados a testar antes de escrever contratos |
| Design de serviços | A experiência atravessa vários canais, pessoas, prazos longos ou passagens para o mundo real |

## 2. Comportamento e cognição: como as pessoas decidem de facto :id=_2-behavior-and-cognition-how-people-actually-decide

### Modelos mentais · Estabelecido :id=mental-models-·-established

**O que é:** as pessoas preveem como um sistema funciona a partir de metáforas que já conhecem (uma conta bancária, dinheiro na carteira, uma pilha de fichas), não a partir da estrutura real dos dados.

**Porque é que a Web3 precisa disto:** o modelo eUTxO da Cardano tem um valor mínimo de ADA bloqueado junto dos tokens, colateral, e UTxOs que só se podem gastar uma vez. Choca com o modelo de "saldo de conta" que as pessoas trazem do banco e das cadeias baseadas em contas. Quando a interface deixa ver essa canalização, os utilizadores deixam de confiar no que veem.

**Exemplo:** um utilizador com 100 ADA e alguns tokens não consegue enviar os 100 ADA todos, porque uma parte tem de ficar com os tokens. A interface deve explicá-lo como "ADA guardado com os teus tokens", e não mostrar um erro sobre valores mínimos de UTxO.

**Ler:** Don Norman, *The Design of Everyday Things* (capítulos 1 e 2); Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/); Mai et al., *User Mental Models of Cryptocurrency Systems* (SOUPS 2020).

### Carga cognitiva · Estabelecido :id=cognitive-load-·-established

**O que é:** a memória de trabalho é pequena. O bom design retira o esforço que vem da própria interface, para que as pessoas gastem a atenção na decisão que realmente importa.

**Porque é que a Web3 precisa disto:** quem gasta toda a atenção a decifrar hashes, valores em lovelace e endereços de scripts já não tem nenhuma para reparar que a transação faz algo que não pretendia.

**Exemplo:** dividir a configuração de um contrato complexo em passos de uma só decisão, em vez de um ecrã com épocas, endereços de scripts e campos de datum.

**Ler:** o trabalho de John Sweller sobre a teoria da carga cognitiva; Jon Yablonski, [*Laws of UX*](https://lawsofux.com/) (lei de Miller, lei de Hick e outras).

### Design comportamental e atrito · Estabelecido :id=behavioral-design-and-friction-·-established

**O que é:** afinar o atrito de propósito. Retirá-lo das ações seguras e rotineiras, e pôr "lombas" deliberadas antes das irreversíveis e de alto risco.

**Porque é que a Web3 precisa disto:** a Web2 otimiza tudo para um só clique. Com autocustódia, assinar sem esforço é um perigo. O atrito no sítio certo evita desastres.

**Exemplo:** as jogadas dentro de uma Hydra head podem ser instantâneas e dispensar pop-ups da carteira. Mudar quem herda uma carteira, ou enviar um valor alto para um endereço novo, merece um ecrã de revisão, uma pausa ou um período de reflexão.

**Ler:** Daniel Kahneman, *Thinking, Fast and Slow* (pensamento rápido e lento); BJ Fogg, *Tiny Habits* (o Fogg Behavior Model).

### Calibração da confiança · Emergente na Web3 :id=trust-calibration-·-emerging-in-web3

**O que é:** desenhar sinais para que as pessoas não confiem cegamente numa app maliciosa nem abandonem uma legítima por medo.

**Porque é que a Web3 precisa disto:** os protocolos "trustless" continuam a pedir às pessoas que confiem num frontend, numa auditoria e num caminho de recuperação. Confiança a mais e confiança a menos são ambas falhas.

**Exemplo:** um jogo com aleatoriedade verificável pode mostrar um simples recibo "verificar esta mão" que qualquer pessoa pode conferir, em vez de pedir aos jogadores que acreditem na justiça do jogo ou leiam um artigo de criptografia.

**Ler:** Rachel Botsman, *Who Can You Trust?*; investigação em segurança usável sobre como as pessoas entendem as criptomoedas (artigos da SOUPS e da CHI).

## 3. Acessibilidade e inclusão :id=_3-accessibility-and-inclusion

### WCAG 2.2 e acessibilidade cognitiva · Estabelecido :id=wcag-22-and-cognitive-accessibility-·-established

**O que é:** tornar as interfaces percetíveis, operáveis, compreensíveis e robustas para pessoas com deficiências visuais, motoras, auditivas ou cognitivas.

**Porque é que a Web3 precisa disto:** copiar uma seed phrase, comparar diferenças minúsculas entre endereços, pop-ups da carteira que expiram e estados indicados só pela cor falham a acessibilidade básica. Excluem as pessoas mais velhas, que são muitas vezes precisamente quem tem poupanças a proteger.

**Exemplo:** letra com alto contraste, tempos de espera generosos nas ligações à carteira, resumos de transações que um leitor de ecrã consiga ler e kits de recuperação que se possam imprimir.

**Ler:** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### Pouca largura de banda, offline-first e dispositivos modestos · Estabelecido :id=low-bandwidth-offline-first-and-low-end-devices-·-established

**O que é:** desenhar para ligações instáveis, dados móveis caros e telemóveis Android de entrada de gama.

**Porque é que a Web3 precisa disto:** a Cardano tem comunidades de base fortes em África, na América Latina e no Sudeste Asiático, onde pacotes pesados de JavaScript, pedidos constantes ao servidor e multimédia em alta resolução não funcionam.

**Exemplo:** uma app de media que adapta a qualidade do áudio à ligação, guarda metadados em cache e mantém leves os passos da carteira, para que quem ouve numa ligação 3G lenta não fique de fora.

**Ler:** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) e os guias Core Web Vitals; o Inclusive Design Research Centre.

### Linguagem simples, localização e adequação cultural · Estabelecido :id=plain-language-localization-and-cultural-fit-·-established

**O que é:** adaptar as interfaces a outras línguas, escritas, disposições da direita para a esquerda e hábitos locais com o dinheiro, em vez de traduzir à máquina a gíria cripto inglesa.

**Porque é que a Web3 precisa disto:** palavras como "stake", "burn", "epoch" ou "gas" ou não se traduzem ou ganham sentidos literais alarmantes noutras línguas.

**Exemplo:** dar gorjeta, ser mecenas e comprar são atos sociais diferentes em culturas diferentes. Uma funcionalidade de apoio a criadores deve usar o que soa natural em cada mercado.

**Ler:** W3C, boas práticas de *Internationalization*; Sasha Costanza-Chock, *Design Justice*, e os [princípios da Design Justice Network](https://designjustice.org/read-the-principles).

## 4. Design de conteúdo e escrita de UX :id=_4-content-design-and-ux-writing

### O design de conteúdo como camada de segurança · Estabelecido :id=content-design-as-a-safety-layer-·-established

**O que é:** estruturar a informação e escrever o texto da interface para que as pessoas percebam o que vai acontecer antes de agirem.

**Porque é que a Web3 precisa disto:** muito do que corre mal na UX da Web3 é um problema de linguagem. As interfaces mostram o interior do registo (datum, redeemer, CBOR, lovelace) em vez do que o utilizador está a tentar fazer e do que vai acontecer.

**Exemplo:** "Assinar transação para atualizar o inline datum" passa a "Confirma a Alice como tua beneficiária: recebe 50% após 12 meses de inatividade".

**Ler:** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### Um só vocabulário, em todo o lado · Estabelecido :id=one-vocabulary-everywhere-·-established

**O que é:** manter um glossário comum à app, aos pedidos da carteira, à documentação e às mensagens de erro, para que a mesma coisa nunca tenha três nomes.

**Porque é que a Web3 precisa disto:** quando a app diz "Depositar", a carteira diz "Bloquear no script" e o explorador diz "Chamada de contrato", as pessoas entram em pânico e desistem.

**Exemplo:** uma app em Hydra escolhe "Entrar", "O teu saldo nesta mesa" e "Levantar", e usa-os na app, na documentação e nas publicações, nunca "Commit UTxO" ou "Fanout".

**Ler:** Carrie Hane e Mike Atherton, *Designing Connected Content*; guias de estilo públicos como o [do GOV.UK](https://www.gov.uk/guidance/style-guide) e o Shopify Polaris.

## 5. Ética e segurança :id=_5-ethics-and-safety

### Auditorias de design enganador · Estabelecido :id=deceptive-design-audits-·-established

**O que é:** encontrar e eliminar truques de interface que empurram as pessoas para compromissos financeiros, dependência ou perdas de privacidade que não pretendiam.

**Porque é que a Web3 precisa disto:** os incentivos dos tokens tentam as equipas com contagens decrescentes, taxas e slippage escondidos, bloqueios pré-selecionados e mecânicas de FOMO. Na Europa, o Regulamento dos Serviços Digitais também restringe interfaces enganadoras nas plataformas online (artigo 25.º).

**Exemplo:** uma auditoria a um jogo ou app de trading que verifica se as taxas são reveladas à partida, se as probabilidades são claras e se nada incita a uma "recompra" logo após uma perda.

**Ler:** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### Pré-visualização de transações e assinatura legível · Emergente, a tornar-se norma :id=transaction-previews-and-readable-signing-·-emerging-becoming-standard

**O que é:** mostrar a alteração exata nos saldos e nas permissões antes de se assinar seja o que for.

**Porque é que a Web3 precisa disto:** pede-se às pessoas que assinem dados brutos de transações que não conseguem ler, e a "assinatura às cegas" é uma das principais vias dos wallet drainers. Várias carteiras EVM já simulam a transação antes da assinatura. Na Cardano, as carteiras mostram entradas e saídas, mas a legibilidade varia muito.

**Exemplo:** uma pré-visualização que diz "Envias 50 ADA · Recebes 50 fichas da mesa · Nada mais sai da tua carteira". Uma mensagem curta e legível também pode viajar com a transação como metadados, segundo a [CIP-20](https://cips.cardano.org/cip/CIP-0020) (etiqueta de metadados 674), que muitas carteiras e exploradores mostram.

**Ler:** as funcionalidades de simulação de transações de carteiras como a Rabby; a especificação CIP-20.

### Desenhar contra atacantes · Emergente :id=designing-against-attackers-·-emerging

**O que é:** desenhar com o pressuposto de que os atacantes vão clonar o teu frontend, imitar o teu domínio ou substituir um endereço copiado na área de transferência.

**Porque é que a Web3 precisa disto:** um frontend comprometido pode esvaziar carteiras mesmo quando o smart contract não tem falhas.

**Exemplo:** nomes verificados e livros de endereços para criadores, para que os fãs nunca deem gorjeta a uma conta parecida; mostrar os primeiros e os últimos caracteres de cada endereço, com um aviso claro quando o endereço é novo para o utilizador.

**Ler:** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. Design systems e design ops para equipas pequenas :id=_6-design-systems-and-design-ops-for-small-teams

### Design tokens · Estabelecido :id=design-tokens-·-established

**O que é:** guardar cores, espaçamentos, tipografia e raios dos cantos como variáveis, escritas uma vez e usadas em CSS, apps móveis e ferramentas de design.

**Porque é que a Web3 precisa disto:** as equipas pequenas lançam ao mesmo tempo uma app web, uma app móvel de apoio e widgets para incorporar, e não têm horas de sobra para manter os estilos sincronizados à mão.

**Exemplo:** um kit partilhado de componentes próprios da Cardano (um botão de ligação, uma pílula de endereço, um formatador de valores em ADA e tokens, um aviso do estado da transação) a que cada projeto aplica a sua marca.

**Ler:** o W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/); os textos de Nathan Curtis sobre design systems (EightShapes).

### Design ops leve para equipas open source · Estabelecido :id=lean-design-ops-for-open-source-teams-·-established

**O que é:** hábitos leves que permitem a um ou dois designers apoiar várias equipas maioritariamente de engenharia: modelos de issues partilhados, críticas assíncronas gravadas, uma biblioteca de componentes viva.

**Porque é que a Web3 precisa disto:** as equipas da Cardano em fase inicial são sobretudo programadores a trabalhar de forma assíncrona no Discord e no GitHub. Ficheiros de design que ninguém mantém ficam rapidamente desatualizados.

**Exemplo:** um modelo de issue de "revisão de design" no GitHub, demonstrações curtas gravadas em vez de reuniões, e componentes documentados numa ferramenta como o Storybook, ao lado do código.

**Ler:** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> Ferramentas gratuitas e open source como o [Penpot](https://penpot.app/) suportam design tokens e componentes e podem ser alojadas por ti (vê [O estado da arte](lay-of-the-land.md)).

## 7. Investigação em comunidades pseudónimas e descentralizadas :id=_7-research-in-pseudonymous-and-decentralized-communities

### Testes remotos não moderados · Estabelecido :id=unmoderated-remote-testing-·-established

**O que é:** as pessoas completam tarefas num protótipo ou numa versão em testnet, ao seu ritmo, a gravar o ecrã e a voz, sem terem de revelar quem são.

**Porque é que a Web3 precisa disto:** muitos utilizadores de cripto valorizam a sua pseudonimia e vivem em fusos horários diferentes. Insistir em videochamadas marcadas e de câmara ligada enviesa quem participa.

**Exemplo:** testar a entrada de novos utilizadores na testnet preprod da Cardano com um grupo de membros pseudónimos da comunidade, cada um com uma carteira de teste já com fundos.

**Ler:** Erika Hall, *Just Enough Research*; os guias do Nielsen Norman Group sobre testes de usabilidade remotos.

### Dados on-chain como investigação comportamental · Emergente em UX :id=on-chain-data-as-behavioral-research-·-emerging-in-ux

**O que é:** combinar o que o registo público mostra (onde as pessoas desistem, transações falhadas, uso repetido) com entrevistas, para comparar o que as pessoas fazem com o que dizem.

**Porque é que a Web3 precisa disto:** a analítica da Web2 para na fronteira da carteira e é muitas vezes bloqueada por ferramentas de privacidade. O registo, por sua vez, guarda comportamento real em público.

**Exemplo:** usar um indexador como o Koios para ver quantas pessoas completam o passo 1 da configuração de um contrato mas nunca o passo 2, e depois entrevistar algumas para perceber porquê.

**Ler:** Sam Ladner, *Mixed Methods*.

!> Os dados on-chain são públicos, mas não deixam de ser pessoais. Agrega-os, não apontes ninguém em particular e diz quando os usas.

### Co-design liderado pela comunidade e atento à governação · Emergente :id=community-led-and-governance-aware-co-design-·-emerging

**O que é:** integrar o feedback e as prioridades de design em calls abertas da comunidade e na governação on-chain, em vez de os deixar a um único gestor de produto.

**Porque é que a Web3 precisa disto:** desde que o hard fork Plomin (Janeiro de 2025) completou a governação da CIP-1694, muitas ferramentas da Cardano respondem perante os DReps, o tesouro e a sua comunidade, e não perante uma só empresa.

**Exemplo:** calls abertas que aplicam uma grelha heurística comum a apps reais da Cardano e publicam os resultados, para que as equipas os possam citar em propostas à Catalyst ou ao tesouro.

**Ler:** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. Mudanças nativas da Web3 nos últimos anos, e onde está a Cardano :id=_8-web3-native-shifts-of-the-last-few-years-and-where-cardano-stands

### Passkeys e entrada sem seed phrase · Emergente, em adoção rápida :id=passkeys-and-seedless-onboarding-·-emerging-adopting-fast

**O que é:** usar a biometria ou o PIN do próprio dispositivo (Face ID, impressão digital, Windows Hello), através da norma WebAuthn, para desbloquear ou assinar, em vez de anotar 24 palavras no primeiro dia.

**Porque é que a Web3 precisa disto:** elimina o maior precipício da entrada, a ansiedade da seed phrase, e as passkeys resistem ao phishing porque estão ligadas ao domínio do site.

**Na Cardano:** hoje, as passkeys protegem sobretudo uma chave guardada no dispositivo, ou desbloqueiam uma carteira incorporada. Verificar a assinatura de uma passkey diretamente num smart contract exigiria que a curva correspondente (P-256) estivesse disponível on-chain, por isso confirma o estado atual das funções nativas do Plutus antes de desenhares a contar com isso.

**Ler:** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/); as orientações da FIDO Alliance sobre passkeys.

### Abstração de contas e carteiras programáveis · Estabelecido nas cadeias EVM, diferente na Cardano :id=account-abstraction-and-programmable-wallets-·-established-on-evm-chains-different-on-cardano

**O que é:** substituir uma chave única por uma carteira com regras programáveis: chaves de sessão, limites de gastos, recuperação social, ações em lote.

**Porque é que a Web3 precisa disto:** as pessoas podem jogar sem assinar cada jogada, ou recuperar uma conta sem um ponto único de falha.

**Na Cardano:** não há modelo de contas para abstrair, por isso as mesmas ideias constroem-se de outra forma. Os scripts nativos dão multisig e bloqueios temporais, os validadores em Plutus e Aiken podem impor regras de gasto, e as CIPs de ligação a carteiras, como a [CIP-103](https://cips.cardano.org/cip/CIP-0103) (assinatura em lote) e a [CIP-106](https://cips.cardano.org/cip/CIP-0106) (multisig), alargam o que as apps podem pedir a uma carteira. As "Babel fees", que permitiriam pagar taxas noutros tokens que não ADA, foram propostas mas não estão ativas.

**Ler:** a especificação ERC-4337 da Ethereum, para o lado EVM; as CIPs da Cardano acima.

### Intents e abstração de cadeias · Emergente, risco de hype :id=intents-and-chain-abstraction-·-emerging-hype-risk

**O que é:** o utilizador declara o resultado que quer ("trocar 100 tokens por ADA", "entrar nesta mesa"), e outro software trata do percurso, das pontes e de que UTxOs usar.

**Porque é que a Web3 precisa disto:** esconde a canalização de vários passos, as passagens entre camadas e a contenção que surge quando muita gente tenta gastar o mesmo UTxO.

**Na Cardano:** o modelo eUTxO já descreve as transações pelas suas saídas, e várias DEXs da Cardano usam há muito "batchers" de ordens: o utilizador coloca uma ordem e um batcher executa-a. A Hydra leva as interações rápidas para fora da cadeia principal no mesmo espírito.

!> A "abstração de cadeias" pode esconder solvers centralizados, custódia ou risco nas pontes. Abstrair os passos é aceitável. Esconder quem detém os fundos não é, e a interface continua a ter de o revelar.

**Ler:** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. Design na era da IA :id=_9-design-in-the-ai-era

### Investigação e prototipagem com ajuda de IA · Prática estabelecida :id=ai-assisted-research-and-prototyping-·-established-practice

**O que é:** usar modelos de linguagem para resumir entrevistas, agrupar os resultados de uma revisão heurística, pôr à prova textos de interface e construir protótipos funcionais em horas.

**Porque é que a Web3 precisa disto:** uma equipa pequena consegue comparar três versões de um ecrã de transação falhada, ou de um fluxo de emparelhamento com a carteira, numa só tarde.

**Exemplo:** este artigo, que começou como uma pesquisa com ajuda de IA numa call em direto e foi depois verificado, corrigido e reescrito por pessoas.

**Ler:** os artigos do Nielsen Norman Group sobre IA no trabalho de UX.

### UI generativa · Emergente, risco de hype :id=generative-ui-·-emerging-hype-risk

**O que é:** interfaces que uma IA monta no momento para o objetivo do utilizador, em vez de ecrãs fixos.

**Porque é que a Web3 precisa disto:** um utilizador poderia escrever "divide as minhas poupanças 60/40 pelos meus filhos a partir de 2030" e receber um cartão de confirmação à medida. Isso só funciona se regras rígidas impedirem a IA de inventar um endereço ou um número.

**Exemplo:** um assistente redige a regra em linguagem simples. Um ecrã fixo e testado, não a IA, mostra exatamente o que vai ser assinado.

**Ler:** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### O que ainda precisa de um humano · Estabelecido :id=what-still-needs-a-human-·-established

Calibrar a confiança, definir limites éticos, assumir a responsabilidade por perdas irreversíveis e ter empatia com utilizadores vulneráveis. Uma IA pode produzir um ecrã de assinatura convincente, mas não pode ser responsabilizada quando alguém perde as poupanças, e os atacantes usam as mesmas ferramentas para fazer páginas de phishing convincentes. Nada que mova valor ou mude a custódia deve assentar apenas numa interface gerada: precisa de verificações determinísticas, atrito deliberado e testes com pessoas reais.

## Para onde vamos a seguir :id=where-we-go-next

De tudo o que está acima, três direções são as que mais compensam agora a quem constrói na Cardano:

1. **Design de conteúdo e modelos mentais para eUTxO e Hydra** (secções 2 e 4). A maioria das apps da Cardano tropeça na mesma coisa: transformar a realidade do registo (UTxOs, ADA mínimo, colateral, o ciclo de vida de uma Hydra head) em linguagem que as pessoas já percebem. Não exige mudanças nos contratos e melhora todos os ecrãs.
2. **Blueprints de serviço para fluxos com várias pessoas ou prazos longos** (secção 1). Muitos dos problemas mais difíceis acontecem entre ecrãs: ao longo de dias ou anos, entre a carteira e a app, entre a cadeia e o mundo real. Um blueprint mostra esses pontos de falha antes de ficarem construídos.
3. **UX de segurança e entrada sem seed phrase** (secções 5 e 8). Pré-visualizações legíveis de transações e entrada com passkeys são a forma de a autocustódia chegar a pessoas que nunca vão anotar 24 palavras.

São estes os candidatos para as nossas próximas [calls](join-calls.md) e artigos. Se constróis na Cardano e um deles é o teu problema de hoje, [vem dizer-nos](https://45b.io/#links).

?> **A seguir:** [Produtos vs. apps](products-vs-apps.md), o que mantém um produto a funcionar depois de gasta a primeira bolsa.
