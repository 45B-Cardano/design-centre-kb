# UCD の先へ：Web3 のためのデザインの枠組みと手法

[現状の見取り図](lay-of-the-land.md)では基礎を扱いました。ユーザー中心デザイン（UCD）、ニールセンのユーザビリティヒューリスティック、ethereum.org の Web3 向けヒューリスティック、Bitcoin Design Guide の自己管理のパターン、そしてアプリとウォレットをつなぐさまざまな方法です。この記事はその一歩先へ進みます。UCD は、一つの画面が使いやすいかを問います。以下の枠組みは、正しいプロダクトを作っているか、ウォレット、チェーン、人、年月をまたいでまとまりを保てるか、誰かが利用者をだまそうとしても安全でいられるかを問います。

私たちは [20 回目のコール](/calls ':ignore')（2026/12/16）で、AI アシスタントを出発点にこのテーマをその場で調べ、その後、結果を確かめて書き直しました。各項目には、短い定義、Web3 で大切な理由、見つけられた場合は Cardano の例、参考資料があります。それぞれに次のラベルも付けています。

- **確立**：豊富な蓄積に支えられた、よく知られた実践。
- **発展途上**：広がりつつあるが、パターンと道具はまだ固まっていない。
- **過熱の恐れ**：注目に値するが、約束が実績より先を行っている。

?> これは地図であって、履修課程ではありません。目の前の問題に合う項目を選び、足りないものがあれば[コール](join-calls.md)に来て教えてください。

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="UCD の先へ：九つのセクションを駆け足で" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>プロセスと戦略</li>
<li data-t="38.04"><span class="n">2</span>行動と認知</li>
<li data-t="52.57"><span class="n">3</span>アクセシビリティと包摂</li>
<li data-t="70.10"><span class="n">4</span>コンテンツデザインと UX ライティング</li>
<li data-t="86.22"><span class="n">5</span>倫理と安全</li>
<li data-t="99.24"><span class="n">6</span>デザインシステムと運用</li>
<li data-t="111.48"><span class="n">7</span>コミュニティでの調査</li>
<li data-t="127.60"><span class="n">8</span>Web3 ならではの変化</li>
<li data-t="138.56"><span class="n">9</span>AI 時代のデザイン</li>
</ol>
</div>

## 1. プロセスと戦略：画面の前に :id=_1-process-and-strategy-before-the-screen

UCD は、何を作るかがすでに決まっていることを前提にしています。これらの枠組みはその上流で働き、何が作るに値するかを決め、それを周囲のすべてにつなげます。

### ダブルダイヤモンド（Double Diamond） · 確立 :id=double-diamond-·-established

**内容：** 広げて絞ることを二度行います。まず問題を広く探り、正しい問題を定めます。次に解決策を広く探り、何を届けるかを定めます。

**Web3 に必要な理由：** Web3 のチームは一つ目のダイヤモンドを飛ばしがちです。技術的な部品（「Hydra head」「スマートコントラクト」）から始め、それが人のどんな問題を解決するのかを問わないまま、インターフェースをかぶせてしまいます。

**例：** Hydra 上のオンラインカードゲームをデザインする前に、そもそもなぜプレイヤーがオンラインの場を信用しないのかを問います。不正なシャッフル、共謀、出金の凍結などです。検証できる配札と高速なオフチェーンのプレイが答えだと決めるのは、その後です。

**読む：** Design Council, *Framework for Innovation*（ダブルダイヤモンド）；Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch*（「改良版」ダブルダイヤモンド）。

### Jobs-to-be-Done と Outcome-Driven Innovation · 確立 :id=jobs-to-be-done-and-outcome-driven-innovation-·-established

**内容：** 人は機能やトークンを買うのではありません。ある状況で前に進むためにプロダクトを「雇う」のです。それがどれだけうまくいくかは、その人が望む成果に照らして測れます。

**Web3 に必要な理由：** 暗号資産の世界の思い込みを取り払います。「分散型の相続」がほしい人はいません。長い法的手続きなしに、家族が住宅ローンを払えるようにしたいのです。

**例：** ウォレットにまた一つ機能を足す前に、最近ウォレットを乗り換えた人に話を聞き、なぜ前のものをやめ、新しいものを何のために「雇った」のかを尋ねます。

**読む：** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX と継続的な発見（Continuous Discovery） · 確立 :id=lean-ux-and-continuous-discovery-·-established

**内容：** 最初に詳しい仕様を書く代わりに、利用者と定期的に接し、危うい前提を明示した一覧を持ちながら、仮説、実験、学びの短い循環を回します。

**Web3 に必要な理由：** スマートコントラクトは監査に費用がかかり、デプロイ後の変更は困難です。Aiken や Plutus のバリデーターを書く前に、クリックできるプロトタイプで案を試せば、何か月も節約できることがあります。

**例：** 音楽アプリの印税分配コントラクトを作る前に、「偽の扉」（「近日公開」のページに進むボタン）を使って、アーティストへの支払いがオンチェーンであることに聴き手がそもそも気づくか、気にするかを試します。

**読む：** Jeff Gothelf and Josh Seiden, *Lean UX*; Teresa Torres, *Continuous Discovery Habits*.

### サービスデザインとブループリント · 確立 :id=service-design-and-blueprinting-·-established

**内容：** 時間に沿った利用者の道のり全体を、舞台裏で起きるすべてとともに描き出します。ほかの人、スマートコントラクト、インデクサー、オフチェーンのサービス、現実の出来事などです。

**Web3 に必要な理由：** Web3 のプロダクトは、アプリ、ウォレット、レイヤー 2、法定通貨の入口、法律や物理の世界の間の継ぎ目で壊れます。一つの画面だけでは、その継ぎ目は見えません。

**例：** 道のりが何年にも、あるいは複数の人にわたるあらゆるプロダクトです。相続や長期貯蓄のプロダクトは、設定から何年もの休眠を経て、死亡証明書、相続人の請求、ウォレットの復旧へと進みます。Hydra を使うゲームは、オンチェーンの参加費からオフチェーンのプレイを経て精算へと進み、誰かが途中で切断しても再開できなければなりません。

**読む：** Andy Polaine, Lavrans Løvlie and Ben Reason, *Service Design: From Insight to Implementation*.

### どれを選ぶか :id=which-one-to-reach-for

| 枠組み | ほかより優れているとき |
|---|---|
| ダブルダイヤモンド | チームが技術的な機能にとらわれ、利用者の問題をとらえ直す必要がある |
| JTBD / ODI | 従来の市場（音楽、貯蓄、相続計画）に入り、Web2 やオフラインの習慣と競う |
| Lean UX | 開発の時間が限られ、コントラクトを書く前に危うい前提を試す必要がある |
| サービスデザイン | 体験が複数の経路、人、長い期間、現実世界での受け渡しにまたがる |

## 2. 行動と認知：人は実際にどう決めるか :id=_2-behavior-and-cognition-how-people-actually-decide

### メンタルモデル · 確立 :id=mental-models-·-established

**内容：** 人は、データの本当の構造からではなく、すでに知っているたとえ（銀行口座、財布の現金、積まれたチップ）から、システムの動きを予想します。

**Web3 に必要な理由：** Cardano の eUTxO モデルには、トークンとともに固定される最小限の ADA、担保、一度しか使えない UTxO があります。これは、人が銀行や口座型のチェーンから持ち込む「口座残高」のモデルとぶつかります。インターフェースからこの配管が見えてしまうと、利用者は目にするものを信用しなくなります。

**例：** 100 ADA といくつかのトークンを持つ人は、100 ADA をすべて送ることはできません。一部がトークンとともに残る必要があるからです。インターフェースは、最小 UTxO 値のエラーを出すのではなく、「トークンと一緒に保管されている ADA」と説明すべきです。

**読む：** Don Norman, *The Design of Everyday Things*（第 1 章と第 2 章）；Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/)；Mai et al., *User Mental Models of Cryptocurrency Systems*（SOUPS 2020）。

### 認知負荷 · 確立 :id=cognitive-load-·-established

**内容：** 作業記憶は小さなものです。良いデザインは、インターフェース自体が求める労力を取り除き、本当に大切な判断に注意を使えるようにします。

**Web3 に必要な理由：** ハッシュ、lovelace の金額、スクリプトアドレスの解読に注意をすべて使ってしまった人には、トランザクションが意図しないことをしていると気づく余力が残りません。

**例：** エポック、スクリプトアドレス、datum の項目が並ぶ一つの画面ではなく、複雑なコントラクトの設定を、判断が一つだけの手順に分けます。

**読む：** John Sweller の認知負荷理論の研究；Jon Yablonski, [*Laws of UX*](https://lawsofux.com/)（ミラーの法則、ヒックの法則など）。

### 行動デザインと摩擦 · 確立 :id=behavioral-design-and-friction-·-established

**内容：** 摩擦を意図して調整します。安全で日常的な操作からは取り除き、取り消せない高リスクな操作の前には、あえて「減速帯」を設けます。

**Web3 に必要な理由：** Web2 は何でもワンクリックになるよう最適化します。自己管理では、手間のない署名は弱点です。適切な場所の摩擦が、大きな事故を防ぎます。

**例：** Hydra head の中で遊ぶゲームの一手は、ウォレットの表示なしで瞬時に行えます。ウォレットの相続人を変えることや、新しいアドレスに高額を送ることには、確認画面、間、または冷却期間が必要です。

**読む：** Daniel Kahneman, *Thinking, Fast and Slow*（速い思考と遅い思考）；BJ Fogg, *Tiny Habits*（フォッグ行動モデル）。

### 信頼の調整 · Web3 では発展途上 :id=trust-calibration-·-emerging-in-web3

**内容：** 悪意あるアプリをむやみに信用することも、まっとうなアプリを恐れてやめてしまうこともないよう、手がかりをデザインします。

**Web3 に必要な理由：** 「トラストレス」なプロトコルも、フロントエンド、監査、復旧の手段を信頼するよう人に求めます。信頼が高すぎるのも低すぎるのも、どちらも失敗です。

**例：** 検証可能な乱数を使うゲームなら、公平さを信じてもらったり暗号学の論文を読んでもらったりする代わりに、誰でも確かめられる簡単な「この配札を検証」の証明書を見せられます。

**読む：** Rachel Botsman, *Who Can You Trust?*；人が暗号資産をどう理解しているかについての、使いやすいセキュリティの研究（SOUPS と CHI の論文）。

## 3. アクセシビリティと包摂 :id=_3-accessibility-and-inclusion

### WCAG 2.2 と認知面のアクセシビリティ · 確立 :id=wcag-22-and-cognitive-accessibility-·-established

**内容：** 視覚、運動、聴覚、認知に障害のある人にとって、知覚でき、操作でき、理解でき、堅牢なインターフェースを作ります。

**Web3 に必要な理由：** シードフレーズの書き写し、アドレスのわずかな違いの見比べ、時間切れになるウォレットの表示、色だけで示される状態は、どれも基本的なアクセシビリティを満たしません。守るべき蓄えを持つことの多い高齢者こそ、締め出されてしまいます。

**例：** コントラストの高い文字、ウォレット接続の余裕ある制限時間、画面読み上げソフトが読めるトランザクションの要約、印刷できる復旧キット。

**読む：** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### 低速回線、オフライン優先、低価格端末 · 確立 :id=low-bandwidth-offline-first-and-low-end-devices-·-established

**内容：** 途切れがちな接続、高価なモバイル通信、入門機の Android スマートフォンに向けてデザインします。

**Web3 に必要な理由：** Cardano には、アフリカ、中南米、東南アジアに力強い草の根のコミュニティがあります。そうした地域では、重い JavaScript、絶え間ない通信、高解像度の画像や動画が機能しません。

**例：** 接続に合わせて音質を調整し、メタデータを保存し、ウォレットの手順を軽く保つメディアアプリ。遅い 3G 回線の聴き手も途切れません。

**読む：** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) と Core Web Vitals のガイド；Inclusive Design Research Centre。

### 平易な言葉、ローカライズ、文化への適合 · 確立 :id=plain-language-localization-and-cultural-fit-·-established

**内容：** 英語の暗号資産の俗語を機械翻訳するのではなく、ほかの言語、文字、右から左への配置、各地のお金の習慣にインターフェースを合わせます。

**Web3 に必要な理由：** 「stake」「burn」「epoch」「gas」といった言葉は、翻訳できないか、ほかの言語では不安をあおる文字どおりの意味になります。

**例：** チップ、後援、購入は、文化によって異なる社会的な行為です。クリエイターを支援する機能は、それぞれの市場で自然に受け取られるものを使うべきです。

**読む：** W3C, *Internationalization* のベストプラクティス；Sasha Costanza-Chock, *Design Justice* と [Design Justice Network の原則](https://designjustice.org/read-the-principles)。

## 4. コンテンツデザインと UX ライティング :id=_4-content-design-and-ux-writing

### 安全の層としてのコンテンツデザイン · 確立 :id=content-design-as-a-safety-layer-·-established

**内容：** 操作する前に何が起こるかを人が理解できるように、情報を組み立て、画面の文章を書きます。

**Web3 に必要な理由：** Web3 の UX でうまくいかないことの多くは、言葉の問題です。インターフェースは、利用者が何をしようとしていて何が起こるかではなく、台帳の内部（datum、redeemer、CBOR、lovelace）を見せてしまいます。

**例：** 「inline datum を更新するトランザクションに署名」は、「Alice を受取人として確定：12 か月間操作がなければ 50% を受け取ります」になります。

**読む：** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### どこでも同じ言葉を · 確立 :id=one-vocabulary-everywhere-·-established

**内容：** アプリ、ウォレットの確認画面、文書、エラーメッセージで一つの用語集を共有し、同じものに三つの名前が付かないようにします。

**Web3 に必要な理由：** アプリは「入金」、ウォレットは「スクリプトにロック」、エクスプローラーは「コントラクト呼び出し」と言えば、人は慌ててあきらめてしまいます。

**例：** Hydra を使うアプリが「参加する」「このテーブルの残高」「換金する」と決め、アプリでも文書でも投稿でもそれを使います。「Commit UTxO」や「Fanout」とは決して言いません。

**読む：** Carrie Hane と Mike Atherton, *Designing Connected Content*；[GOV.UK](https://www.gov.uk/guidance/style-guide) や Shopify Polaris などの公開スタイルガイド。

## 5. 倫理と安全 :id=_5-ethics-and-safety

### 欺くデザインの監査 · 確立 :id=deceptive-design-audits-·-established

**内容：** 意図しない金銭的な約束、囲い込み、プライバシーの喪失へ人を追い込む、インターフェースの仕掛けを見つけて取り除きます。

**Web3 に必要な理由：** トークンの報酬は、カウントダウン、隠れた手数料やスリッページ、最初からチェックの入ったロック、取り残される不安をあおる仕組みへとチームを誘います。欧州では、デジタルサービス法もオンラインプラットフォームの欺くインターフェースを制限しています（第 25 条）。

**例：** 手数料が事前に示されているか、確率が明確か、負けた直後の「買い直し」を促すものがないかを確かめる、ゲームや取引アプリの監査。

**読む：** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### トランザクションのプレビューと読める署名 · 発展途上、標準になりつつある :id=transaction-previews-and-readable-signing-·-emerging-becoming-standard

**内容：** 何かに署名する前に、残高と権限がどう変わるかを正確に見せます。

**Web3 に必要な理由：** 人は、読めない生のトランザクションデータへの署名を求められます。この「ブラインド署名」は、ウォレットから資産を抜き取る手口の主な経路です。いくつもの EVM ウォレットが、署名前にトランザクションをシミュレーションするようになりました。Cardano のウォレットは入力と出力を表示しますが、読みやすさには大きな差があります。

**例：** 「50 ADA を送ります · テーブル用チップ 50 枚を受け取ります · ほかには何もウォレットから出ません」と示すプレビュー。人が読める短いメッセージも、[CIP-20](https://cips.cardano.org/cip/CIP-0020)（メタデータラベル 674）に従ってメタデータとしてトランザクションに添えられ、多くのウォレットとエクスプローラーが表示します。

**読む：** Rabby などのウォレットのトランザクションシミュレーション機能；CIP-20 の仕様。

### 攻撃者を想定したデザイン · 発展途上 :id=designing-against-attackers-·-emerging

**内容：** 攻撃者がフロントエンドを複製し、ドメインをまね、クリップボードにコピーしたアドレスをすり替えると想定してデザインします。

**Web3 に必要な理由：** スマートコントラクトに不具合がなくても、乗っ取られたフロントエンドはウォレットを空にできます。

**例：** ファンがそっくりな偽アカウントにチップを送らないための、クリエイターの確認済みの名前とアドレス帳。すべてのアドレスの最初と最後の文字を表示し、利用者にとって初めてのアドレスならはっきり警告します。

**読む：** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. 小さなチームのためのデザインシステムとデザイン運用 :id=_6-design-systems-and-design-ops-for-small-teams

### デザイントークン · 確立 :id=design-tokens-·-established

**内容：** 色、余白、文字、角の丸みを変数として保存し、一度書けば CSS、モバイルアプリ、デザインツールで同じように使えるようにします。

**Web3 に必要な理由：** 小さなチームは、ウェブアプリ、モバイルの補助アプリ、埋め込みウィジェットを同時に出し、スタイルを手作業でそろえる時間の余裕がありません。

**例：** Cardano 向けの共通部品（接続ボタン、アドレス表示、ADA とトークンの金額の整形、トランザクション状況の通知）のセットを、各プロジェクトが自分のブランドに合わせます。

**読む：** W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/)；Nathan Curtis のデザインシステムに関する文章（EightShapes）。

### オープンソースチームのための軽いデザイン運用 · 確立 :id=lean-design-ops-for-open-source-teams-·-established

**内容：** 一人か二人のデザイナーが、エンジニア中心の複数のチームを支えられるようにする軽い習慣です。共有の issue テンプレート、録画による非同期のレビュー、生きたコンポーネント集などです。

**Web3 に必要な理由：** 初期の Cardano チームの多くは、Discord と GitHub で非同期に働く開発者です。誰も手入れしないデザインファイルは、すぐに古くなります。

**例：** GitHub の「デザインレビュー」issue テンプレート、会議の代わりの短い録画の説明、Storybook のようなツールでコードの隣に文書化したコンポーネント。

**読む：** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> [Penpot](https://penpot.app/) のような無料のオープンソースツールは、デザイントークンとコンポーネントに対応し、自分のサーバーで運用できます（[現状の見取り図](lay-of-the-land.md)を参照）。

## 7. 仮名の分散型コミュニティでの調査 :id=_7-research-in-pseudonymous-and-decentralized-communities

### 進行役のいないリモートテスト · 確立 :id=unmoderated-remote-testing-·-established

**内容：** 参加者が自分の都合のよい時間に、画面と声を録りながら、プロトタイプやテストネット版で課題を行います。自分が誰かを明かす必要はありません。

**Web3 に必要な理由：** 暗号資産の利用者の多くは仮名でいることを大切にし、異なる時間帯に暮らしています。カメラを付けた予約制のビデオ通話にこだわると、参加者が偏ります。

**例：** あらかじめ入金したテスト用ウォレットを一人ずつに渡し、仮名のコミュニティメンバーと Cardano の preprod テストネットで使い始めの流れを試します。

**読む：** Erika Hall, *Just Enough Research*；Nielsen Norman Group のリモートユーザビリティテストのガイド。

### 行動調査としてのオンチェーンデータ · UX では発展途上 :id=on-chain-data-as-behavioral-research-·-emerging-in-ux

**内容：** 公開台帳が示すもの（離脱する場所、失敗したトランザクション、繰り返しの利用）とインタビューを組み合わせ、人がすることと言うことを比べます。

**Web3 に必要な理由：** Web2 の分析はウォレットの境目で止まり、プライバシー保護ツールに遮られることもよくあります。一方、台帳は実際の行動を公開の場に記録します。

**例：** Koios のようなインデクサーで、コントラクト設定の手順 1 を終えたのに手順 2 に進まなかった人数を調べ、何人かに話を聞いて理由を知ります。

**読む：** Sam Ladner, *Mixed Methods*.

!> オンチェーンのデータは公開されていますが、それでも個人のものです。集計して使い、個人を名指しせず、使うときはそう伝えてください。

### コミュニティ主導でガバナンスを意識した共同デザイン · 発展途上 :id=community-led-and-governance-aware-co-design-·-emerging

**内容：** デザインへの意見や優先順位を一人のプロダクトマネージャーに任せず、公開のコミュニティコールとオンチェーンのガバナンスに組み込みます。

**Web3 に必要な理由：** Plomin ハードフォーク（2025 年 1 月）で CIP-1694 のガバナンスが完成して以来、Cardano のツールの多くは一つの会社ではなく、DRep、トレジャリー、そのコミュニティに責任を負っています。

**例：** 稼働中の Cardano アプリを共通のヒューリスティック採点表で評価し、結果を公開するオープンなコール。チームは Catalyst やトレジャリーの提案で引用できます。

**読む：** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. ここ数年の Web3 ならではの変化と、Cardano の現在地 :id=_8-web3-native-shifts-of-the-last-few-years-and-where-cardano-stands

### パスキーとシードフレーズなしの導入 · 発展途上、急速に普及 :id=passkeys-and-seedless-onboarding-·-emerging-adopting-fast

**内容：** 初日に 24 の単語を書き留める代わりに、WebAuthn 標準を通じて端末自体の生体認証や PIN（Face ID、指紋、Windows Hello）で解錠や署名を行います。

**Web3 に必要な理由：** 導入時の最大の崖であるシードフレーズへの不安をなくします。パスキーはサイトのドメインに結び付くため、フィッシングにも強くなります。

**Cardano では：** 現在、パスキーは主に端末に保管した鍵を守るか、埋め込み型ウォレットを解錠します。パスキーの署名をスマートコントラクトで直接検証するには、対応する曲線（P-256）がオンチェーンで使える必要があります。それを前提にデザインする前に、Plutus の組み込み関数の現状を確認してください。

**読む：** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/)；FIDO Alliance のパスキーの手引き。

### アカウント抽象化とプログラム可能なウォレット · EVM チェーンでは確立、Cardano では別の形 :id=account-abstraction-and-programmable-wallets-·-established-on-evm-chains-different-on-cardano

**内容：** 一つの鍵を、規則をプログラムできるウォレットに置き換えます。セッションキー、支出の上限、ソーシャルリカバリー、まとめて行う操作などです。

**Web3 に必要な理由：** 一手ごとに署名せずにゲームを楽しんだり、単一の弱点なしにアカウントを復旧したりできます。

**Cardano では：** 抽象化すべきアカウントモデルがないため、同じ考えを別の方法で実現します。ネイティブスクリプトはマルチシグと時間ロックを、Plutus と Aiken のバリデーターは支出の規則を実現でき、[CIP-103](https://cips.cardano.org/cip/CIP-0103)（一括署名）や [CIP-106](https://cips.cardano.org/cip/CIP-0106)（マルチシグ）といったウォレット連携の CIP は、アプリがウォレットに求められることを広げます。ADA 以外のトークンで手数料を払えるようにする「Babel fees」は、提案されていますが、まだ稼働していません。

**読む：** EVM 側は Ethereum の ERC-4337 仕様；上記の Cardano の CIP。

### インテントとチェーン抽象化 · 発展途上、過熱の恐れ :id=intents-and-chain-abstraction-·-emerging-hype-risk

**内容：** 利用者は望む結果（「100 トークンを ADA に交換」「このテーブルに参加」）を伝え、経路、ブリッジ、どの UTxO を使うかはほかのソフトウェアが解決します。

**Web3 に必要な理由：** 多段階の配管、レイヤー間の移動、大勢が同じ UTxO を使おうとしたときの競合を隠します。

**Cardano では：** eUTxO モデルはもともとトランザクションを出力で記述し、いくつかの Cardano の DEX は以前から注文の「バッチャー」を使っています。利用者が注文を出し、バッチャーが約定させます。Hydra も同じ発想で、速いやり取りをメインチェーンの外に移します。

!> 「チェーン抽象化」は、中央集権的なソルバー、資産の預託、ブリッジのリスクを隠すことがあります。手順を抽象化するのはかまいません。誰が資金を持っているかを隠すのは許されず、インターフェースはそれを開示しなければなりません。

**読む：** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. AI 時代のデザイン :id=_9-design-in-the-ai-era

### AI を使った調査とプロトタイピング · 確立した実践 :id=ai-assisted-research-and-prototyping-·-established-practice

**内容：** 言語モデルを使い、インタビューを要約し、ヒューリスティック評価の結果を分類し、画面の文章を厳しく試し、動くプロトタイプを数時間で作ります。

**Web3 に必要な理由：** 小さなチームでも、失敗したトランザクションの画面やウォレット接続の流れの三つの案を、半日で比べられます。

**例：** この記事自体がそうです。ライブのコールで AI を使った検索から始まり、その後、人が確かめ、直し、書き直しました。

**読む：** UX の仕事における AI についての Nielsen Norman Group の記事。

### 生成 UI · 発展途上、過熱の恐れ :id=generative-ui-·-emerging-hype-risk

**内容：** 固定の画面ではなく、利用者の目的に合わせて AI がその場で組み立てるインターフェースです。

**Web3 に必要な理由：** 「2030 年から、貯蓄を子どもたちに 60/40 で分けて」と入力すると、それに合った確認カードが出てくるかもしれません。ただし、AI がアドレスや数字をでっち上げないよう厳格な規則で防げる場合に限ります。

**例：** アシスタントが規則を平易な言葉で下書きします。何に署名するかを正確に示すのは、AI ではなく、固定されテストされた画面です。

**読む：** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### それでも人が必要なこと · 確立 :id=what-still-needs-a-human-·-established

信頼を調整し、倫理の限度を定め、取り返しのつかない損失に責任を負い、弱い立場の利用者に寄り添うこと。AI は説得力のある署名画面を作れますが、誰かが蓄えを失っても責任を負えません。攻撃者も同じ道具で巧妙なフィッシングページを作ります。価値を動かしたり管理者を変えたりするものを、生成されたインターフェースだけに頼らせてはいけません。決定論的な確認、意図した摩擦、実際の人とのテストが必要です。

## 次に向かう先 :id=where-we-go-next

以上のうち、今 Cardano の作り手に最も見返りが大きいのは次の三つです。

1. **eUTxO と Hydra のためのコンテンツデザインとメンタルモデル**（セクション 2 と 4）。ほとんどの Cardano アプリは同じところでつまずきます。台帳の現実（UTxO、最小 ADA、担保、Hydra head のライフサイクル）を、人がすでに理解している言葉に変えることです。コントラクトの変更は不要で、すべての画面がよくなります。
2. **複数の人や長い期間にわたる流れのためのサービスブループリント**（セクション 1）。最も難しい問題の多くは、画面と画面の間で起こります。数日や数年にわたる間、ウォレットとアプリの間、チェーンと現実世界の間です。ブループリントは、それが組み込まれる前に、壊れやすい箇所を見せてくれます。
3. **安全の UX とシードフレーズなしの導入**（セクション 5 と 8）。読めるトランザクションのプレビューとパスキーによる導入は、24 の単語を決して書き留めない人たちに自己管理を届ける道です。

これらは今後の[コール](join-calls.md)と記事の候補です。Cardano で開発していて、そのどれかが今まさに自分の課題なら、[ぜひ教えてください](https://45b.io/#links)。

?> **次へ：** [プロダクトとアプリの違い](products-vs-apps.md)。最初の助成金を使い切った後、プロダクトを動かし続けるもの。
