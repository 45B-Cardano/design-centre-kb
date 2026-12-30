# 超越 UCD：Web3 的設計框架與方法

[現況總覽](lay-of-the-land.md)介紹了基礎：以使用者為中心的設計（UCD）、Nielsen 的易用性啟發法則、ethereum.org 的 Web3 啟發法則、Bitcoin Design Guide 的自我託管模式，以及應用程式與錢包連接的多種方式。這篇文章更進一步。UCD 問的是一個畫面好不好用。以下的框架要問的是：我們打造的是不是對的產品？它在不同錢包、鏈、人和歲月之間是否仍然連貫？當有人試圖欺騙使用者時，它是否依然安全？

我們在[第 20 次通話](/calls ':ignore')（2026/12/16）上以 AI 助理為起點現場研究了這個主題，之後再查證並改寫結果。每一項都有簡短定義、在 Web3 中為何重要、在找得到時附上 Cardano 的例子，以及延伸閱讀。每一項也標有：

- **成熟**：廣為人知的做法，背後有大量累積。
- **新興**：逐漸普及，但模式和工具仍未定型。
- **炒作風險**：值得關注，但承諾走在成果前面。

?> 這是一張地圖，不是課程大綱。選出符合你眼前問題的項目，並來參加[通話](join-calls.md)，告訴我們還缺什麼。

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="超越 UCD：快速瀏覽九個章節" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>流程與策略</li>
<li data-t="38.04"><span class="n">2</span>行為與認知</li>
<li data-t="52.57"><span class="n">3</span>無障礙與包容</li>
<li data-t="70.10"><span class="n">4</span>內容設計與 UX 寫作</li>
<li data-t="86.22"><span class="n">5</span>倫理與安全</li>
<li data-t="99.24"><span class="n">6</span>設計系統與維運</li>
<li data-t="111.48"><span class="n">7</span>社群中的研究</li>
<li data-t="127.60"><span class="n">8</span>Web3 原生的轉變</li>
<li data-t="138.56"><span class="n">9</span>AI 時代的設計</li>
</ol>
</div>

## 1. 流程與策略：在畫面之前 :id=_1-process-and-strategy-before-the-screen

UCD 假設你已經知道要打造什麼。這些框架在更上游發揮作用：它們決定什麼值得打造，並把它與周遭的一切連結起來。

### 雙鑽石模型（Double Diamond） · 成熟 :id=double-diamond-·-established

**這是什麼：** 兩輪的展開與收斂。先廣泛探索問題，確定正確的問題；再廣泛探索解決方案，確定要交付什麼。

**Web3 為何需要：** Web3 團隊常跳過第一顆鑽石。他們從某個技術元件（「Hydra head」、「智能合約」）出發，再硬套上介面，卻沒有先問它解決了人的什麼問題。

**例子：** 在 Hydra 上設計線上紙牌遊戲之前，先問玩家為什麼一開始就不信任線上平台：動過手腳的洗牌、串通、被凍結的提款。之後才決定答案是可驗證的發牌和快速的鏈下遊戲。

**延伸閱讀：** Design Council, *Framework for Innovation*（雙鑽石模型）；Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch*（「改良版」雙鑽石模型）。

### Jobs-to-be-Done 與 Outcome-Driven Innovation · 成熟 :id=jobs-to-be-done-and-outcome-driven-innovation-·-established

**這是什麼：** 人們買的不是功能或代幣。他們「雇用」產品，是為了在特定情況中有所進展，而你可以用他們想要的成果來衡量產品做得多好。

**Web3 為何需要：** 它能打破加密圈的偏見。沒有人想要「去中心化繼承」。他們想要的是，家人不必經過漫長的法律程序，也能繳房貸。

**例子：** 在錢包再增加一個功能之前，先訪談最近換過錢包的人，問他們為什麼離開舊的，又「雇用」新的來做什麼。

**延伸閱讀：** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX 與持續探索（Continuous Discovery） · 成熟 :id=lean-ux-and-continuous-discovery-·-established

**這是什麼：** 不預先撰寫詳細規格，而是進行假設、實驗、學習的短循環，定期接觸使用者，並明確列出有風險的假設。

**Web3 為何需要：** 智能合約的稽核很昂貴，部署後也很難更改。在撰寫 Aiken 或 Plutus 驗證器之前，先用可點擊的原型測試想法，可以省下好幾個月。

**例子：** 在為音樂應用程式打造版稅分潤合約之前，先用「假門」（通往「即將推出」頁面的按鈕）測試聽眾是否真的會注意到，或在意藝人是在鏈上收款。

**延伸閱讀：** Jeff Gothelf and Josh Seiden, *Lean UX*; Teresa Torres, *Continuous Discovery Habits*.

### 服務設計與服務藍圖 · 成熟 :id=service-design-and-blueprinting-·-established

**這是什麼：** 描繪使用者隨時間推移的完整旅程，連同幕後發生的一切：其他人、智能合約、索引器、鏈下服務和真實世界的事件。

**Web3 為何需要：** Web3 產品會在接縫處出問題：應用程式、錢包、第二層、法幣入口，以及法律或實體世界之間。沒有任何單一畫面能顯示這些接縫。

**例子：** 任何旅程橫跨多年或多人的產品。繼承或長期儲蓄產品，從設定開始，歷經多年沒有動靜，到死亡證明、繼承人的請求，再到錢包復原。以 Hydra 為基礎的遊戲，從鏈上買入，經過鏈下遊戲，到結算，而且有人中途斷線時也要能繼續運作。

**延伸閱讀：** Andy Polaine, Lavrans Løvlie and Ben Reason, *Service Design: From Insight to Implementation*.

### 該選哪一個 :id=which-one-to-reach-for

| 框架 | 在這些情況勝過其他框架… |
|---|---|
| 雙鑽石模型 | 團隊執著於某項技術功能，需要重新界定使用者的問題 |
| JTBD / ODI | 你要進入傳統市場（音樂、儲蓄、遺產規劃），與 Web2 或線下習慣競爭 |
| Lean UX | 工程時間有限，需要在撰寫合約之前測試有風險的假設 |
| 服務設計 | 體驗橫跨多個管道、多人、長時間，或涉及真實世界的交接 |

## 2. 行為與認知：人們實際上如何做決定 :id=_2-behavior-and-cognition-how-people-actually-decide

### 心智模型 · 成熟 :id=mental-models-·-established

**這是什麼：** 人們預測系統如何運作，靠的是自己已經熟悉的比喻（銀行帳戶、錢包裡的現金、一疊籌碼），而不是資料真正的結構。

**Web3 為何需要：** Cardano 的 eUTxO 模型有隨代幣一起鎖定的最低 ADA 金額、抵押品，以及只能花用一次的 UTxO。這與人們從銀行和帳戶制區塊鏈帶來的「帳戶餘額」模型相衝突。當介面把這些管線露出來，使用者就不再相信自己看到的東西。

**例子：** 持有 100 ADA 和一些代幣的使用者，無法送出全部的 100 ADA，因為其中一部分必須與代幣留在一起。介面應該說明這是「與你的代幣一起保留的 ADA」，而不是顯示最低 UTxO 值的錯誤。

**延伸閱讀：** Don Norman, *The Design of Everyday Things*（第 1 和第 2 章）；Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/)；Mai et al., *User Mental Models of Cryptocurrency Systems*（SOUPS 2020）。

### 認知負荷 · 成熟 :id=cognitive-load-·-established

**這是什麼：** 工作記憶很小。好的設計會消除介面本身帶來的負擔，讓人把注意力放在真正重要的決定上。

**Web3 為何需要：** 把注意力全花在解讀雜湊值、lovelace 金額和腳本位址上的人，已經沒有餘力注意到交易正在做他們沒打算做的事。

**例子：** 把複雜合約的設定拆成每步只做一個決定，而不是一個塞滿 epoch、腳本位址和 datum 欄位的畫面。

**延伸閱讀：** John Sweller 關於認知負荷理論的研究；Jon Yablonski, [*Laws of UX*](https://lawsofux.com/)（米勒定律、席克定律等）。

### 行為設計與摩擦 · 成熟 :id=behavioral-design-and-friction-·-established

**這是什麼：** 有意識地調整摩擦。從安全、例行的操作中移除摩擦，並在不可逆、高風險的操作之前加上刻意的「減速丘」。

**Web3 為何需要：** Web2 把一切都優化成一鍵完成。在自我託管下，毫不費力的簽署是一種風險。放對地方的摩擦能避免災難。

**例子：** 在 Hydra head 內進行的遊戲，每一步都可以即時完成，不需要跳出錢包視窗。更改錢包的繼承人，或送一大筆錢到新位址，則值得有檢視畫面、停頓或冷靜期。

**延伸閱讀：** Daniel Kahneman, *Thinking, Fast and Slow*（快思與慢想）；BJ Fogg, *Tiny Habits*（福格行為模型）。

### 信任校準 · 在 Web3 屬新興 :id=trust-calibration-·-emerging-in-web3

**這是什麼：** 設計訊號，讓人既不會盲目信任惡意的應用程式，也不會因為害怕而放棄正當的應用程式。

**Web3 為何需要：** 「免信任」的協定仍然要求人們信任前端、稽核和復原途徑。信任過高或過低都是失敗。

**例子：** 使用可驗證隨機性的遊戲，可以顯示一張任何人都能查核的簡單「驗證這次發牌」收據，而不是要玩家相信它公平，或去讀密碼學論文。

**延伸閱讀：** Rachel Botsman, *Who Can You Trust?*；關於人們如何理解加密貨幣的易用安全研究（SOUPS 和 CHI 論文）。

## 3. 無障礙與包容 :id=_3-accessibility-and-inclusion

### WCAG 2.2 與認知無障礙 · 成熟 :id=wcag-22-and-cognitive-accessibility-·-established

**這是什麼：** 讓視覺、行動、聽覺或認知障礙的人都能感知、操作、理解介面，而且介面穩健可靠。

**Web3 為何需要：** 抄寫助記詞、比對位址之間的細微差異、會逾時的錢包視窗，以及只用顏色表示的狀態，都不符合基本的無障礙要求。它們把年長者擋在門外，而往往正是這些人有積蓄需要保護。

**例子：** 高對比的文字、寬裕的錢包連線時限、螢幕閱讀器能讀出的交易摘要，以及可以列印的復原資料包。

**延伸閱讀：** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### 低頻寬、離線優先與低階裝置 · 成熟 :id=low-bandwidth-offline-first-and-low-end-devices-·-established

**這是什麼：** 為不穩定的連線、昂貴的行動數據和入門級 Android 手機而設計。

**Web3 為何需要：** Cardano 在非洲、拉丁美洲和東南亞有強大的草根社群，在那些地方，龐大的 JavaScript 套件、不斷輪詢和高解析度媒體都會失靈。

**例子：** 一款媒體應用程式會依連線調整音質、快取詮釋資料，並讓錢包步驟保持輕量，使用緩慢 3G 連線的聽眾也不會斷線。

**延伸閱讀：** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) 與 Core Web Vitals 指南；Inclusive Design Research Centre。

### 淺白語言、在地化與文化契合 · 成熟 :id=plain-language-localization-and-cultural-fit-·-established

**這是什麼：** 讓介面適應其他語言、文字、由右至左的版面和當地的用錢習慣，而不是用機器翻譯英文的加密圈俚語。

**Web3 為何需要：** 「stake」、「burn」、「epoch」或「gas」這類詞，要嘛無法翻譯，要嘛在其他語言中帶有嚇人的字面意思。

**例子：** 打賞、贊助和購買，在不同文化中是不同的社會行為。支持創作者的功能，應該採用在每個市場讀起來最自然的那一種。

**延伸閱讀：** W3C, *Internationalization* 最佳做法；Sasha Costanza-Chock, *Design Justice*，以及 [Design Justice Network 原則](https://designjustice.org/read-the-principles)。

## 4. 內容設計與 UX 寫作 :id=_4-content-design-and-ux-writing

### 內容設計作為安全層 · 成熟 :id=content-design-as-a-safety-layer-·-established

**這是什麼：** 組織資訊並撰寫介面文字，讓人在行動之前就明白會發生什麼。

**Web3 為何需要：** Web3 UX 出問題的地方，很多是語言問題。介面顯示的是帳本內部的東西（datum、redeemer、CBOR、lovelace），而不是使用者想做什麼，以及會發生什麼。

**例子：** 「簽署交易以更新 inline datum」變成「確認 Alice 為你的受益人：在 12 個月沒有動靜後，她會收到 50%」。

**延伸閱讀：** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### 處處使用同一套詞彙 · 成熟 :id=one-vocabulary-everywhere-·-established

**這是什麼：** 在應用程式、錢包提示、文件和錯誤訊息中共用一份詞彙表，讓同一件事絕不會有三個名稱。

**Web3 為何需要：** 當應用程式說「存入」、錢包說「鎖定到腳本」、瀏覽器說「合約呼叫」時，人們會慌張並放棄。

**例子：** 一款以 Hydra 為基礎的應用程式選定「加入」、「你在這桌的餘額」和「兌現」，並在應用程式、文件和貼文中一致使用，絕不說「Commit UTxO」或「Fanout」。

**延伸閱讀：** Carrie Hane 與 Mike Atherton, *Designing Connected Content*；公開的風格指南，例如 [GOV.UK](https://www.gov.uk/guidance/style-guide) 和 Shopify Polaris。

## 5. 倫理與安全 :id=_5-ethics-and-safety

### 欺騙性設計稽核 · 成熟 :id=deceptive-design-audits-·-established

**這是什麼：** 找出並移除介面中的花招，這些花招會把人推向他們無意接受的財務承諾、綁定或隱私損失。

**Web3 為何需要：** 代幣誘因會引誘團隊使用倒數計時、隱藏的手續費與滑價、預先勾選的鎖定，以及讓人害怕錯過的機制。在歐洲，《數位服務法》也限制線上平台使用欺騙性介面（第 25 條）。

**例子：** 對遊戲或交易應用程式的稽核，檢查手續費是否事先揭露、機率是否清楚，以及是否沒有任何東西在輸錢後立刻慫恿「再買一次」。

**延伸閱讀：** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### 交易預覽與可讀的簽署 · 新興，逐漸成為標準 :id=transaction-previews-and-readable-signing-·-emerging-becoming-standard

**這是什麼：** 在簽署任何東西之前，顯示餘額與權限的確切變化。

**Web3 為何需要：** 人們被要求簽署自己看不懂的原始交易資料，而「盲簽」是錢包盜取程式的主要途徑之一。有幾款 EVM 錢包現在會在簽署前模擬交易。在 Cardano，錢包會顯示輸入和輸出，但可讀性差異很大。

**例子：** 預覽寫著「你送出 50 ADA · 你收到 50 枚桌面籌碼 · 沒有其他東西離開你的錢包」。依照 [CIP-20](https://cips.cardano.org/cip/CIP-0020)（詮釋資料標籤 674），一段簡短、人看得懂的訊息也可以作為詮釋資料隨交易傳送，許多錢包和瀏覽器都會顯示。

**延伸閱讀：** Rabby 等錢包的交易模擬功能；CIP-20 規格。

### 針對攻擊者的設計 · 新興 :id=designing-against-attackers-·-emerging

**這是什麼：** 設計時就假設攻擊者會複製你的前端、模仿你的網域，或替換剪貼簿中複製的位址。

**Web3 為何需要：** 即使智能合約沒有漏洞，遭入侵的前端仍能掏空錢包。

**例子：** 為創作者提供經過驗證的名稱和通訊錄，讓粉絲絕不會打賞給假冒的帳號；顯示每個位址的開頭與結尾字元，並在位址對使用者來說是新的時清楚警告。

**延伸閱讀：** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. 小型團隊的設計系統與設計維運 :id=_6-design-systems-and-design-ops-for-small-teams

### 設計代符（design tokens） · 成熟 :id=design-tokens-·-established

**這是什麼：** 把顏色、間距、字體和圓角存成變數，寫一次，就能在 CSS、行動應用程式和設計工具中共用。

**Web3 為何需要：** 小型團隊要同時推出網頁應用程式、行動版配套和可嵌入的小工具，沒有多餘的時間手動同步樣式。

**例子：** 一套共用的 Cardano 專屬元件（連接按鈕、位址標籤、ADA 與代幣金額格式化、交易狀態通知），每個專案都能套上自己的品牌。

**延伸閱讀：** W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/)；Nathan Curtis 關於設計系統的文章（EightShapes）。

### 開放原始碼團隊的精簡設計維運 · 成熟 :id=lean-design-ops-for-open-source-teams-·-established

**這是什麼：** 輕量的習慣，讓一兩位設計師就能支援好幾個以工程為主的團隊：共用的 issue 範本、錄製的非同步評論、持續更新的元件庫。

**Web3 為何需要：** 早期的 Cardano 團隊大多是在 Discord 和 GitHub 上非同步工作的開發者。沒有人維護的設計檔案很快就會過時。

**例子：** GitHub 上的「設計審查」issue 範本、以簡短的錄影導覽代替會議，以及用 Storybook 之類的工具在程式碼旁記錄元件。

**延伸閱讀：** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> [Penpot](https://penpot.app/) 等免費且開放原始碼的工具支援設計代符和元件，也可以自行架設（見[現況總覽](lay-of-the-land.md)）。

## 7. 在匿名與去中心化社群中的研究 :id=_7-research-in-pseudonymous-and-decentralized-communities

### 無主持人的遠端測試 · 成熟 :id=unmoderated-remote-testing-·-established

**這是什麼：** 人們在自己方便的時間，於原型或測試網版本上完成任務，錄下畫面和聲音，而不必透露自己是誰。

**Web3 為何需要：** 許多加密貨幣使用者重視自己的化名，而且生活在不同時區。堅持要約好時間、開著鏡頭視訊，會讓參與者的組成產生偏差。

**例子：** 在 Cardano 的 preprod 測試網上，與一群使用化名的社群成員測試新手上路，每人都有一個預先存入資金的測試錢包。

**延伸閱讀：** Erika Hall, *Just Enough Research*；Nielsen Norman Group 的遠端易用性測試指南。

### 以鏈上資料作為行為研究 · 在 UX 屬新興 :id=on-chain-data-as-behavioral-research-·-emerging-in-ux

**這是什麼：** 把公開帳本顯示的內容（人們在哪裡放棄、失敗的交易、重複使用）與訪談結合，比較人們做的和說的。

**Web3 為何需要：** Web2 的分析到錢包邊界就停住，而且常被隱私工具封鎖。帳本則公開記錄真實的行為。

**例子：** 用 Koios 之類的索引器，查看有多少人完成合約設定的第 1 步，卻始終沒完成第 2 步，然後訪談其中幾位，了解原因。

**延伸閱讀：** Sam Ladner, *Mixed Methods*.

!> 鏈上資料是公開的，但仍然屬於個人。請彙整使用、不要點名個人，並在使用時說明。

### 由社群主導、納入治理的共同設計 · 新興 :id=community-led-and-governance-aware-co-design-·-emerging

**這是什麼：** 把設計回饋和優先順序納入公開的社群通話與鏈上治理，而不是交給單一產品經理。

**Web3 為何需要：** 自從 Plomin 硬分叉（2025 年 1 月）完成 CIP-1694 治理以來，許多 Cardano 工具要對 DRep、國庫及其社群負責，而不是對單一公司負責。

**例子：** 公開通話以共用的啟發法則評分表評估上線中的 Cardano 應用程式，並公布結果，讓團隊能在 Catalyst 或國庫提案中引用。

**延伸閱讀：** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. 近幾年 Web3 原生的轉變，以及 Cardano 的位置 :id=_8-web3-native-shifts-of-the-last-few-years-and-where-cardano-stands

### 通行金鑰（passkeys）與免助記詞入門 · 新興，快速普及 :id=passkeys-and-seedless-onboarding-·-emerging-adopting-fast

**這是什麼：** 透過 WebAuthn 標準，使用裝置本身的生物辨識或 PIN 碼（Face ID、指紋、Windows Hello）來解鎖或簽署，而不必在第一天就抄下 24 個單字。

**Web3 為何需要：** 它消除了入門最大的斷崖，也就是對助記詞的焦慮；而且通行金鑰與網站網域綁定，能抵抗網路釣魚。

**在 Cardano 上：** 目前通行金鑰大多用來保護存放在裝置上的金鑰，或解鎖嵌入式錢包。要直接在智能合約中驗證通行金鑰的簽章，鏈上必須有對應的曲線（P-256），所以在以此設計之前，請先查看 Plutus 內建函式的現況。

**延伸閱讀：** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/)；FIDO Alliance 的通行金鑰指引。

### 帳戶抽象與可程式化錢包 · 在 EVM 鏈上成熟，在 Cardano 上不同 :id=account-abstraction-and-programmable-wallets-·-established-on-evm-chains-different-on-cardano

**這是什麼：** 以規則可程式化的錢包取代單一金鑰：工作階段金鑰、支出上限、社交復原、批次操作。

**Web3 為何需要：** 人們可以玩遊戲而不必每一步都簽署，也可以在沒有單一故障點的情況下復原帳戶。

**在 Cardano 上：** 沒有可供抽象的帳戶模型，所以同樣的想法以不同方式實現。原生腳本提供多重簽章和時間鎖，Plutus 和 Aiken 驗證器可以執行支出規則，而 [CIP-103](https://cips.cardano.org/cip/CIP-0103)（批次簽署）和 [CIP-106](https://cips.cardano.org/cip/CIP-0106)（多重簽章）等錢包橋接 CIP，擴展了應用程式能向錢包提出的要求。「Babel fees」能讓人用 ADA 以外的代幣支付手續費，已有人提出，但尚未上線。

**延伸閱讀：** EVM 方面可參考 Ethereum 的 ERC-4337 規格；以及上述的 Cardano CIP。

### 意圖（intents）與鏈抽象 · 新興，炒作風險 :id=intents-and-chain-abstraction-·-emerging-hype-risk

**這是什麼：** 使用者說出想要的結果（「用 100 個代幣換 ADA」、「加入這一桌」），由其他軟體處理路由、跨鏈，以及使用哪些 UTxO。

**Web3 為何需要：** 它隱藏了多步驟的管線、層與層之間的移動，以及許多人同時想花用同一個 UTxO 時的爭用。

**在 Cardano 上：** eUTxO 模型本來就以輸出來描述交易，而且好幾個 Cardano DEX 早已使用訂單「批次處理者」：使用者下單，由批次處理者成交。Hydra 也以同樣的精神，把快速互動移到主鏈之外。

!> 「鏈抽象」可能掩蓋中心化的求解者、託管或跨鏈風險。把步驟抽象化沒有問題；隱瞞資金由誰持有則不行，介面仍然必須揭露。

**延伸閱讀：** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. AI 時代的設計 :id=_9-design-in-the-ai-era

### AI 輔助的研究與原型製作 · 成熟做法 :id=ai-assisted-research-and-prototyping-·-established-practice

**這是什麼：** 使用語言模型摘要訪談、歸類啟發式審查的發現、對介面文字進行壓力測試，並在數小時內做出可運作的原型。

**Web3 為何需要：** 小型團隊可以在一個下午內，比較三個版本的交易失敗畫面或錢包配對流程。

**例子：** 這篇文章本身：它始於現場通話中的 AI 輔助搜尋，之後由人查證、修正並改寫。

**延伸閱讀：** Nielsen Norman Group 關於在 UX 工作中使用 AI 的文章。

### 生成式 UI · 新興，炒作風險 :id=generative-ui-·-emerging-hype-risk

**這是什麼：** 由 AI 依使用者的目標即時組成的介面，而不是固定的畫面。

**Web3 為何需要：** 使用者可以輸入「從 2030 年起，把我的積蓄以 60/40 分給孩子」，並得到量身打造的確認卡片。但前提是有嚴格的規則，防止 AI 捏造位址或數字。

**例子：** 由助理以淺白語言草擬規則，再由固定且經過測試的畫面，而不是 AI，準確顯示將要簽署的內容。

**延伸閱讀：** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### 仍然需要人的部分 · 成熟 :id=what-still-needs-a-human-·-established

校準信任、設定倫理界線、為不可逆的損失負責，以及同理脆弱的使用者。AI 可以產生令人信服的簽署畫面，但當有人失去積蓄時，它無法承擔責任，而攻擊者也用同樣的工具製作逼真的釣魚頁面。凡是移動價值或改變託管的事，都不該只依賴生成的介面：還需要確定性的檢查、刻意的摩擦，以及與真人一起測試。

## 我們接下來往哪裡去 :id=where-we-go-next

綜合以上，有三個方向目前能為 Cardano 的打造者帶來最大回報：

1. **eUTxO 與 Hydra 的內容設計與心智模型**（第 2 和第 4 節）。大多數 Cardano 應用程式都絆倒在同一件事上：如何把帳本的現實（UTxO、最低 ADA、抵押品、Hydra head 的生命週期）轉成人們已經理解的語言。這不需要更改合約，而且能改善每個畫面。
2. **為多人或長時間的流程繪製服務藍圖**（第 1 節）。許多最棘手的問題發生在畫面之間：橫跨數天或數年、在錢包與應用程式之間、在鏈與真實世界之間。藍圖能在這些故障點被做進產品之前就顯示出來。
3. **安全 UX 與免助記詞入門**（第 5 和第 8 節）。可讀的交易預覽和以通行金鑰為基礎的入門，能讓自我託管觸及永遠不會抄下 24 個單字的人。

這些是我們未來[通話](join-calls.md)和文章的候選主題。如果你在 Cardano 上開發，而其中一項正是你今天的難題，[歡迎來告訴我們](https://45b.io/#links)。

?> **下一篇：** [產品與應用程式](products-vs-apps.md)，第一筆補助用完之後，是什麼讓產品繼續運作。
