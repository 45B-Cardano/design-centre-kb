# Beyond UCD: design frameworks and approaches for Web3

[Lay of the land](lay-of-the-land.md) covered the basics: user-centric design (UCD), Nielsen's usability heuristics, ethereum.org's heuristics for Web3, the Bitcoin Design Guide's self-custody patterns, and the many ways apps and wallets connect. This article goes one step further. UCD asks whether one screen is usable. The frameworks below ask whether we are building the right product, whether it holds together across wallets, chains, people and years, and whether it stays safe when someone tries to trick the user.

We researched this live on [call #20](/calls ':ignore') (2026/12/16), with an AI assistant as a starting point, and then checked and rewrote the results. Each entry has a short definition, why it matters in Web3, an example from Cardano where we could find one, and where to read more. Each one is also labeled:

- **Established**: well-known practice with a large body of work behind it.
- **Emerging**: gaining ground, but patterns and tools are still settling.
- **Hype risk**: worth watching, but promises run ahead of what has been delivered.

?> This is a map, not a syllabus. Pick the entry that matches the problem in front of you, and come to a [call](join-calls.md) to tell us what is missing.

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="Beyond UCD: a quick tour of the nine sections" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>Process and strategy</li>
<li data-t="38.04"><span class="n">2</span>Behavior and cognition</li>
<li data-t="52.57"><span class="n">3</span>Accessibility and inclusion</li>
<li data-t="70.10"><span class="n">4</span>Content design and UX writing</li>
<li data-t="86.22"><span class="n">5</span>Ethics and safety</li>
<li data-t="99.24"><span class="n">6</span>Design systems and ops</li>
<li data-t="111.48"><span class="n">7</span>Research in communities</li>
<li data-t="127.60"><span class="n">8</span>Web3-native shifts</li>
<li data-t="138.56"><span class="n">9</span>Design in the AI era</li>
</ol>
</div>

## 1. Process and strategy: before the screen

UCD assumes you already know what to build. These frameworks work upstream: they decide what is worth building, and they connect it to everything around it.

### Double Diamond · Established

**What it is:** two rounds of opening up and narrowing down. First explore the problem broadly and settle on the right one. Then explore solutions broadly and settle on what to deliver.

**Why Web3 needs it:** Web3 teams often skip the first diamond. They start from a technical primitive ("a Hydra head", "a smart contract") and fit an interface onto it, without first asking which human problem it solves.

**Example:** before designing an online card game on Hydra, ask why players distrust online platforms in the first place: rigged shuffles, collusion, frozen withdrawals. Only then decide that verifiable deals and fast off-chain play are the answer.

**Read:** Design Council, *Framework for Innovation* (the Double Diamond); Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch* (the "revamped" Double Diamond).

### Jobs-to-be-Done and Outcome-Driven Innovation · Established

**What it is:** people don't buy features or tokens. They "hire" a product to make progress in a particular situation, and you can measure how well it does that against the outcomes they want.

**Why Web3 needs it:** it cuts through crypto-native bias. Nobody wants "decentralized inheritance". They want their family to be able to pay the mortgage without a long legal process.

**Example:** before a wallet adds yet another feature, interview people who recently switched wallets, and ask what made them leave the old one and what they "hired" the new one to do.

**Read:** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX and Continuous Discovery · Established

**What it is:** instead of writing detailed specifications up front, run short loops of hypothesis, experiment and learning, with regular contact with users and an explicit list of risky assumptions.

**Why Web3 needs it:** smart contracts are expensive to audit and hard to change once deployed. Testing an idea with a clickable prototype before writing Aiken or Plutus validators can save months.

**Example:** before building a royalty-split contract for a music app, test with a "fake door" (a button that leads to a "coming soon" page) whether listeners even notice or care that artists are paid on-chain.

**Read:** Jeff Gothelf and Josh Seiden, *Lean UX*; Teresa Torres, *Continuous Discovery Habits*.

### Service design and blueprinting · Established

**What it is:** mapping the user's whole journey over time, together with everything that happens behind the scenes: other people, smart contracts, indexers, off-chain services and real-world events.

**Why Web3 needs it:** Web3 products fail in the seams between app, wallet, layer 2, fiat on-ramp, and the legal or physical world. No single screen shows those seams.

**Example:** any product whose journey spans years or several people. An inheritance or long-term savings product runs from setup through years of inactivity to a death certificate, the heirs' claims and a wallet recovery. A Hydra-based game goes from an on-chain buy-in through off-chain play to settlement, and has to work again when someone disconnects halfway.

**Read:** Andy Polaine, Lavrans Løvlie and Ben Reason, *Service Design: From Insight to Implementation*.

### Which one to reach for

| Framework | It beats the others when… |
|---|---|
| Double Diamond | The team is anchored on a technical feature and needs to re-frame the user's problem |
| JTBD / ODI | You are entering a traditional market (music, savings, estate planning) and competing with Web2 or offline habits |
| Lean UX | Engineering time is scarce and risky assumptions need testing before contracts are written |
| Service design | The experience spans several channels, people, long timeframes or real-world handoffs |

## 2. Behavior and cognition: how people actually decide

### Mental models · Established

**What it is:** people predict how a system works from metaphors they already know (a bank account, cash in a wallet, a stack of chips), not from how its data is really structured.

**Why Web3 needs it:** Cardano's eUTxO model has a minimum ADA amount locked alongside tokens, collateral, and UTxOs that can only be spent once. It clashes with the "account balance" model people bring from banking and from account-based chains. When the interface leaks that plumbing, users stop trusting what they see.

**Example:** a user holding 100 ADA and some tokens can't send all 100 ADA, because part of it must stay with the tokens. The interface should explain this as "ADA kept with your tokens", not show an error about minimum UTxO values.

**Read:** Don Norman, *The Design of Everyday Things* (chapters 1 and 2); Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/); Mai et al., *User Mental Models of Cryptocurrency Systems* (SOUPS 2020).

### Cognitive load · Established

**What it is:** working memory is small. Good design removes the effort that comes from the interface itself, so people can spend their attention on the decision that actually matters.

**Why Web3 needs it:** someone who spends all their attention decoding hashes, lovelace amounts and script addresses has none left to notice that the transaction is doing something they didn't intend.

**Example:** splitting the setup of a complex contract into single-decision steps, instead of one screen with epochs, script addresses and datum fields.

**Read:** John Sweller's work on cognitive load theory; Jon Yablonski, [*Laws of UX*](https://lawsofux.com/) (Miller's law, Hick's law, and others).

### Behavioral design and friction · Established

**What it is:** tuning friction on purpose. Take it out of safe, routine actions, and add deliberate "speed bumps" before irreversible, high-risk ones.

**Why Web3 needs it:** Web2 optimizes for one-click everything. With self-custody, effortless signing is a liability. Friction in the right place prevents disasters.

**Example:** moves in a game played inside a Hydra head can be instant and need no wallet pop-up. Changing who inherits a wallet, or sending a large amount to a new address, deserves a review screen, a pause, or a cooling-off period.

**Read:** Daniel Kahneman, *Thinking, Fast and Slow* (fast and slow thinking); BJ Fogg, *Tiny Habits* (the Fogg Behavior Model).

### Trust calibration · Emerging in Web3

**What it is:** designing signals so that people neither trust a malicious app blindly nor abandon a legitimate one out of fear.

**Why Web3 needs it:** "trustless" protocols still ask people to trust a frontend, an audit and a recovery path. Trust that is too high or too low are both failures.

**Example:** a game that uses verifiable randomness can show a simple "verify this deal" receipt that anyone can check, instead of asking players to take fairness on faith or read a cryptography paper.

**Read:** Rachel Botsman, *Who Can You Trust?*; usable-security research on how people understand cryptocurrency (SOUPS and CHI papers).

## 3. Accessibility and inclusion

### WCAG 2.2 and cognitive accessibility · Established

**What it is:** making interfaces perceivable, operable, understandable and robust for people with visual, motor, hearing or cognitive disabilities.

**Why Web3 needs it:** copying a seed phrase, comparing tiny differences between addresses, wallet pop-ups that time out, and status shown only by color all fail basic accessibility. They shut out older people, who are often exactly the ones holding savings to protect.

**Example:** high-contrast type, generous timeouts on wallet connections, transaction summaries a screen reader can read, and recovery kits that can be printed.

**Read:** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### Low bandwidth, offline-first and low-end devices · Established

**What it is:** designing for patchy connections, expensive mobile data and entry-level Android phones.

**Why Web3 needs it:** Cardano has strong grassroots communities in Africa, Latin America and Southeast Asia, where heavy JavaScript bundles, constant polling and high-resolution media break down.

**Example:** a media app that adapts its audio quality to the connection, caches metadata, and keeps wallet steps light, so listeners on a slow 3G connection aren't dropped.

**Read:** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) and the Core Web Vitals guides; the Inclusive Design Research Centre.

### Plain language, localization and cultural fit · Established

**What it is:** adapting interfaces to other languages, scripts, right-to-left layouts and local money habits, instead of machine-translating English crypto slang.

**Why Web3 needs it:** words like "stake", "burn", "epoch" or "gas" either don't translate or take on alarming literal meanings in other languages.

**Example:** tipping, patronage and buying are different social acts in different cultures. A creator-support feature should use the one that reads naturally in each market.

**Read:** W3C, *Internationalization* best practices; Sasha Costanza-Chock, *Design Justice*, and the [Design Justice Network principles](https://designjustice.org/read-the-principles).

## 4. Content design and UX writing

### Content design as a safety layer · Established

**What it is:** structuring information and writing interface text so that people understand what will happen before they act.

**Why Web3 needs it:** much of what goes wrong in Web3 UX is a language problem. Interfaces show ledger internals (datum, redeemer, CBOR, lovelace) instead of what the user is trying to do and what will happen.

**Example:** "Sign transaction to update inline datum" becomes "Confirm Alice as your beneficiary: she receives 50% after 12 months of inactivity".

**Read:** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### One vocabulary, everywhere · Established

**What it is:** keeping one shared glossary across the app, wallet prompts, documentation and error messages, so the same thing never has three names.

**Why Web3 needs it:** when the app says "Deposit", the wallet says "Lock in script" and the explorer says "Contract call", people panic and give up.

**Example:** a Hydra-based app picks "Join", "Your balance on this table" and "Cash out", and uses them in the app, in the docs and in its posts, never "Commit UTxO" or "Fanout".

**Read:** Carrie Hane and Mike Atherton, *Designing Connected Content*; public style guides such as [GOV.UK's](https://www.gov.uk/guidance/style-guide) and Shopify Polaris.

## 5. Ethics and safety

### Deceptive design audits · Established

**What it is:** finding and removing interface tricks that push people into financial commitments, lock-in or privacy loss they did not intend.

**Why Web3 needs it:** token incentives tempt teams into countdown timers, hidden fees and slippage, pre-ticked locks and FOMO mechanics. In Europe, the Digital Services Act also restricts deceptive interfaces on online platforms (Article 25).

**Example:** an audit of a game or trading app that checks fees are disclosed up front, odds are clear, and nothing nudges a "rebuy" right after a loss.

**Read:** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### Transaction previews and readable signing · Emerging, becoming standard

**What it is:** showing the exact change in balances and permissions before anything is signed.

**Why Web3 needs it:** people are asked to sign raw transaction data they cannot read, and "blind signing" is a main route for wallet drainers. Several EVM wallets now simulate a transaction before signing. On Cardano, wallets show inputs and outputs, but how readable that is varies a lot.

**Example:** a preview that reads "You send 50 ADA · You receive 50 table chips · Nothing else leaves your wallet". A short human-readable message can also travel with the transaction as metadata, following [CIP-20](https://cips.cardano.org/cip/CIP-0020) (metadata label 674), which many wallets and explorers display.

**Read:** the transaction-simulation features of wallets such as Rabby; the CIP-20 specification.

### Designing against attackers · Emerging

**What it is:** designing on the assumption that attackers will clone your frontend, imitate your domain, or replace a copied address in the clipboard.

**Why Web3 needs it:** a compromised frontend can empty wallets even when the smart contract has no bugs.

**Example:** verified handles and address books for creators, so fans never tip a lookalike account; showing the first and last characters of every address, with a clear warning when an address is new to the user.

**Read:** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. Design systems and design ops for small teams

### Design tokens · Established

**What it is:** storing colors, spacing, type and corner radii as variables, written once and used in CSS, mobile apps and design tools alike.

**Why Web3 needs it:** small teams ship a web app, a mobile companion and embeddable widgets at the same time, and have no spare hours to keep styles in sync by hand.

**Example:** a shared kit of Cardano-specific components (a connect button, an address pill, an ADA and token amount formatter, a transaction status toast) that each project themes to its own brand.

**Read:** the W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/); Nathan Curtis's writing on design systems (EightShapes).

### Lean design ops for open-source teams · Established

**What it is:** lightweight habits that let one or two designers support several mostly-engineering teams: shared issue templates, recorded async critiques, a living component library.

**Why Web3 needs it:** early Cardano teams are mostly developers working asynchronously on Discord and GitHub. Design files that nobody maintains go stale quickly.

**Example:** a "design review" issue template on GitHub, short recorded walkthroughs instead of meetings, and components documented in a tool like Storybook next to the code.

**Read:** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> Free and open-source tools such as [Penpot](https://penpot.app/) support design tokens and components and can be self-hosted (see [Lay of the land](lay-of-the-land.md)).

## 7. Research in pseudonymous and decentralized communities

### Unmoderated remote testing · Established

**What it is:** people complete tasks on a prototype or a testnet build in their own time, recording screen and voice, without having to reveal who they are.

**Why Web3 needs it:** many crypto users value their pseudonymity and live in different time zones. Insisting on scheduled video calls with the camera on biases who takes part.

**Example:** testing onboarding on Cardano's preprod testnet with a group of pseudonymous community members, each given a pre-funded test wallet.

**Read:** Erika Hall, *Just Enough Research*; Nielsen Norman Group's guides to remote usability testing.

### On-chain data as behavioral research · Emerging in UX

**What it is:** combining what the public ledger shows (where people drop out, failed transactions, repeat use) with interviews, to compare what people do with what they say.

**Why Web3 needs it:** Web2 analytics stop at the wallet boundary and are often blocked by privacy tools. The ledger, meanwhile, records real behavior in public.

**Example:** using indexers such as Blockfrost or Koios to see how many people complete step 1 of a contract setup but never step 2, then interviewing a few of them to learn why.

**Read:** Sam Ladner, *Mixed Methods*.

!> On-chain data is public, but it is still personal. Aggregate it, don't single people out, and say so when you use it.

### Community-led and governance-aware co-design · Emerging

**What it is:** building design feedback and priorities into open community calls and on-chain governance, instead of leaving them to one product manager.

**Why Web3 needs it:** since the Plomin hard fork (January 2025) completed CIP-1694 governance, much Cardano tooling answers to DReps, the treasury and its community, not to a single company.

**Example:** open calls that run a shared heuristic scorecard on live Cardano apps and publish the results, so teams can cite them in Catalyst or treasury proposals.

**Read:** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. Web3-native shifts of the last few years, and where Cardano stands

### Passkeys and seedless onboarding · Emerging, adopting fast

**What it is:** using the device's own biometrics or PIN (Face ID, fingerprint, Windows Hello) through the WebAuthn standard to unlock or sign, instead of writing down 24 words on day one.

**Why Web3 needs it:** it removes the biggest onboarding cliff, seed-phrase anxiety, and passkeys resist phishing because they are bound to the site's domain.

**On Cardano:** today, passkeys mostly protect a key kept on the device, or unlock an embedded wallet. Verifying a passkey signature directly in a smart contract would need the matching curve (P-256) to be available on chain, so check the current state of Plutus built-ins before designing around it.

**Read:** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/); the FIDO Alliance's passkey guidance.

### Account abstraction and programmable wallets · Established on EVM chains, different on Cardano

**What it is:** replacing a single key with a wallet whose rules are programmable: session keys, spending limits, social recovery, batched actions.

**Why Web3 needs it:** people can play a game without signing every move, or recover an account without one point of failure.

**On Cardano:** there is no account model to abstract, so the same ideas are built differently. Native scripts give multisig and time-locks, Plutus and Aiken validators can enforce spending rules, and wallet-bridge CIPs such as [CIP-103](https://cips.cardano.org/cip/CIP-0103) (bulk signing) and [CIP-106](https://cips.cardano.org/cip/CIP-0106) (multisig) extend what apps can ask a wallet to do. "Babel fees", which would let people pay fees in tokens other than ADA, have been proposed but are not live.

**Read:** Ethereum's ERC-4337 specification, for the EVM side; the Cardano CIPs above.

### Intents and chain abstraction · Emerging, hype risk

**What it is:** the user states the outcome they want ("swap 100 tokens for ADA", "join this table"), and other software works out routing, bridging and which UTxOs to use.

**Why Web3 needs it:** it hides multi-step plumbing, moves between layers, and the contention that happens when many people try to spend the same UTxO.

**On Cardano:** the eUTxO model already describes transactions by their outputs, and several Cardano DEXs have long used order "batchers": the user places an order, and a batcher fills it. Hydra moves fast interactions off the main chain in the same spirit.

!> "Chain abstraction" can hide centralized solvers, custody or bridging risk. Abstracting the steps is fine. Hiding who holds the funds is not, and the interface still has to disclose it.

**Read:** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. Design in the AI era

### AI-assisted research and prototyping · Established practice

**What it is:** using language models to summarize interviews, group the findings of a heuristic review, stress-test interface text, and build working prototypes in hours.

**Why Web3 needs it:** a small team can compare three versions of a failed-transaction screen, or of a wallet pairing flow, in a single afternoon.

**Example:** this article, which began as an AI-assisted search on a live call and was then checked, corrected and rewritten by people.

**Read:** Nielsen Norman Group's articles on AI in UX work.

### Generative UI · Emerging, hype risk

**What it is:** interfaces that an AI assembles on the fly for the user's goal, instead of fixed screens.

**Why Web3 needs it:** a user could type "split my savings 60/40 between my children from 2030" and get a tailored confirmation card. That only works if hard rules stop the AI from inventing an address or a number.

**Example:** an assistant drafts the plain-language rule. A fixed, tested screen, not the AI, shows exactly what will be signed.

**Read:** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### What still needs a human · Established

Calibrating trust, setting ethical limits, taking responsibility for irreversible losses, and empathy with vulnerable users. An AI can produce a convincing signing screen, but it can't be held accountable when someone loses their savings, and attackers use the same tools to make convincing phishing pages. Nothing that moves value or changes custody should rest on generated interface alone: it needs deterministic checks, deliberate friction, and testing with real people.

## Where we go next

Across all of the above, three directions give the most return to Cardano builders right now:

1. **Content design and mental models for eUTxO and Hydra** (sections 2 and 4). Most Cardano apps stumble on the same thing: turning ledger reality (UTxOs, minimum ADA, collateral, the lifecycle of a Hydra head) into language people already understand. It needs no contract changes and improves every screen.
2. **Service blueprints for flows with several people or long timeframes** (section 1). Many of the hardest problems happen between screens: across days or years, between wallet and app, between the chain and the real world. A blueprint shows those failure points before they are built in.
3. **Safety UX and seedless onboarding** (sections 5 and 8). Readable transaction previews and passkey-based onboarding are how self-custody reaches people who will never write down 24 words.

These are the candidates for our upcoming [calls](join-calls.md) and articles. If you build on Cardano and one of them is your problem today, [come and tell us](https://45b.io/#links).

?> **Next:** [Products vs Apps](products-vs-apps.md), what keeps a product running once the first grant is spent.
