# Products that last: designing for sustainability

[Products vs Apps](products-vs-apps.md) listed the business models that can keep a Cardano project alive. This article helps you choose one, test it, and design it into the product. One question runs through it: **who pays, for what, and is it enough to keep going?**

<div class="hvideo">
<iframe src="/explainers/products-that-last/" title="Products that last: a quick tour of the nine sections" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="121.38">
<li data-t="15.79"><span class="n">1</span>Good products still close</li>
<li data-t="31.43"><span class="n">2</span>What sustainable means</li>
<li data-t="43.17"><span class="n">3</span>Who pays, and for what</li>
<li data-t="57.24"><span class="n">4</span>Four ways to get there</li>
<li data-t="69.14"><span class="n">5</span>Follow one fee</li>
<li data-t="79.73"><span class="n">6</span>Design the ask</li>
<li data-t="91.13"><span class="n">7</span>Test before you build</li>
<li data-t="101.62"><span class="n">8</span>Not only about money</li>
<li data-t="111.40"><span class="n">9</span>Your one-page plan</li>
</ol>
</div>

## Where this article comes from

On [call #18](/calls/design-call-18-2026-12-11 ':ignore') (2026/12/11) we asked several teams how a project can sustain itself. Each brought a different answer from their own experience:

- **Ken-Erik**, a CTO who has taken several apps from idea to funding: find revenue before you write code.
- **Nat, from AdaLink**: build first whatever can earn soonest, and let it pay for the next step.
- **Adriano, from GameChanger**: share a small fee with everyone who makes the transaction possible.
- **Newman, from Gimbalabs**: write down what it costs, your own time included, then build a business around the product.
- **Niels**: transactions are only the rails. What is the train, and what value does it deliver to people?
- **Lucas, from 45B**: design the flow of money into the product from the start, and leave room for people to pay what they think is fair.

The conversation had started on [call #17](/calls/design-call-17-2026-12-09 ':ignore') and carried on in [#20](/calls/design-call-20-2026-12-16 ':ignore'), [#21](/calls/design-call-21-2026-12-18 ':ignore') and [#23](/calls/design-call-23-2026-12-23 ':ignore'). We then researched the topic more widely. The sources are linked where we use them.

## 1. Good products still close

In 2026, well-known Cardano products ran into the same wall. These are their own stated reasons:

- **TapTools**, an analytics platform, [announced in June](https://crypto.news/cardano-analytics-platform-taptools-to-shut-down-after-4-years/) that it was winding down after its fifth senior departure of the year. "Infrastructure costs are real. Development costs are real. Support costs are real."
- **Blockfrost**, an API many Cardano apps are built on, [is closing its mainnet service on 2027/1/31](https://crypto.news/blockfrost-cardano-mainnet-api-shutdown/). It had asked the treasury for about 9.8 million ADA to move to community ownership, and the proposal expired without enough votes.
- **Eternl**, a wallet, [said in December](https://x.com/eternlwallet/status/2132380943549661566) that its planned path to sustainability had not worked. It is opening its Pro features to everyone, and plans a small service fee per transaction instead.

None of them gave a lack of users as the reason. People can depend on a product without anything in it turning that into income.

This isn't only a Cardano problem. In Tidelift's 2024 survey, [60% of open source maintainers](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) said they are not paid for their work.

## 2. What does "sustainable" mean for you?

Not every project has to become a company. On call #20, Newman described the "pencil test" his grandfather used: write down what you spend, then what you earn. Then he added the line most people leave out: **your own time**. That gives four places a project can be:

| Level | What it means | Good enough when… |
|---|---|---|
| **Hobby** | You pay the bills yourself | It takes a few hours a week and you enjoy it |
| **Break-even** | Income covers the bills, not your time | You have another income, or it's early days |
| **Sustainable** | Income covers the bills and everyone's time | People depend on the product |
| **Thriving** | There is money left to save, improve and grow | You want to scale, or survive a bad year |

<div class="vscroll">
<video controls preload="metadata" playsinline poster="/explainers/pencil-test.jpg" src="/explainers/pencil-test.mp4"></video>
<ol class="vscroll-cards">
<li data-t="0.00"><img src="img/videos/pencil-title.jpg" alt="" loading="lazy"><p><span class="t">0:00</span>A pencil and an honest hour: will your product still be here in a year?</p></li>
<li data-t="9.71"><img src="img/videos/pencil-bills.jpg" alt="" loading="lazy"><p><span class="t">0:09</span>First, the bills: €300 a month.</p></li>
<li data-t="23.52"><img src="img/videos/pencil-time.jpg" alt="" loading="lazy"><p><span class="t">0:23</span>Then the line most people leave out: their time. The real cost is €1,900.</p></li>
<li data-t="34.88"><img src="img/videos/pencil-income.jpg" alt="" loading="lazy"><p><span class="t">0:34</span>Six venues at €50 bring in €300. Both people work for free.</p></li>
<li data-t="43.30"><img src="img/videos/pencil-levels.jpg" alt="" loading="lazy"><p><span class="t">0:43</span>Four levels, from hobby to thriving. They are at break-even.</p></li>
<li data-t="60.09"><img src="img/videos/pencil-target.jpg" alt="" loading="lazy"><p><span class="t">1:00</span>To cover their time: 38 venues at €50, or 10 at €190.</p></li>
<li data-t="68.32"><img src="img/videos/pencil-grant.jpg" alt="" loading="lazy"><p><span class="t">1:08</span>An €11,400 grant lasts 38 months, or six once time counts.</p></li>
<li data-t="80.75"><img src="img/videos/pencil-turn.jpg" alt="" loading="lazy"><p><span class="t">1:20</span>Your turn: bills, time, income.</p></li>
</ol>
</div>

### A worked example

Two people run a ticketing app for small venues. The project is fictional and the numbers are round, per month:

| | Cost |
|---|---|
| Hosting and APIs | €120 |
| Tools and subscriptions | €30 |
| Accountant and legal entity | €150 |
| **Bills** | **€300** |
| Two people, 40 hours each, at €20 an hour | €1,600 |
| **Bills and time** | **€1,900** |

Six venues paying €50 bring in €300. The project breaks even, and both people work for free. To be sustainable at that price they need **38 venues**. At €190 a month they need **10**.

Now add a grant of €11,400. Counting only the bills, it lasts 38 months. Counting people's time, it lasts **six**. The second number is the one to plan with.

The test turns "we need funding" into questions a team can work on. Can we find 38 venues? Is the product worth €190 to ten of them? Can we lower the bills?

## 3. Who pays, and for what?

A product rarely stands alone. It sits in a chain: infrastructure makes the product possible, someone uses the product to provide a service, and the service helps the people at the end. **Utility flows one way, and value flows back the other way to pay for it all.**

<div class="kbart" role="img" aria-label="Four boxes in a row: infrastructure, product, service provider, users. An arrow above them runs left to right, labeled utility. An arrow below runs right to left, labeled value.">
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-weight="700"><text x="320" y="26" font-size="18" fill="#a5adde">Utility: records, proof, service</text><path d="M20 48 H606" stroke="#7885ce" stroke-width="5" fill="none"/><path d="M604 36 L626 48 L604 60 Z" fill="#7885ce"/><g fill="#2a2a2a" stroke="#7885ce" stroke-width="2.5"><rect x="10" y="82" width="146" height="84" rx="12"/><rect x="168" y="82" width="146" height="84" rx="12"/><rect x="326" y="82" width="146" height="84" rx="12"/><rect x="484" y="82" width="146" height="84" rx="12"/></g><g font-size="19" fill="#f2f2ee"><text x="83" y="131">Infrastructure</text><text x="241" y="131">Product</text><text x="399" y="120">Service</text><text x="399" y="143">provider</text><text x="557" y="131">Users</text></g><path d="M34 200 H620" stroke="#aaddaa" stroke-width="5" fill="none"/><path d="M36 188 L14 200 L36 212 Z" fill="#aaddaa"/><text x="320" y="238" font-size="18" fill="#aaddaa">Value: payments, funding</text></g></svg>
</div>

This picture comes from our Web3 workshops. Lucas built it live in [a Web3 workshop session](https://learn.45b.io/calls/ch4en-sess3-2026-09-16?t=5295&d=4) (the link opens the recording at that point): "We need a product on top of the infrastructure and we need companies using the products to provide services to their customers."

The example there was a real one:

| Link in the chain | Example | What it adds |
|---|---|---|
| Infrastructure | Cardano | A record anyone can verify and nobody can quietly change |
| Product | [Reeve](https://cardanofoundation.org/case-studies/reeve), by the Cardano Foundation | Publishes financial data on-chain |
| Service provider | Grant Thornton, an accounting and audit firm | Attests to its clients' accounts |
| Users | Its clients, and the people who rely on those accounts | Trust in the numbers |

The return arrow is how a chain like this *should* work. It doesn't draw itself: at every link, somebody has to decide to charge, and somebody has to agree to pay. Two questions help you place your own project:

- **Where are the users?** Value only moves if someone at the end benefits. The easiest first customers are often the clients of someone who already provides the service.
- **Will the base last?** If value never reaches the infrastructure, everything above it is at risk. Blockfrost's closure showed how many apps can share one link.

### The user and the payer are often different people

| Who pays | What they pay for | Example |
|---|---|---|
| Users | Something they feel right away | A subscription, a tip, a fee on a swap |
| Businesses | Reaching people, saving money, lowering risk | A campaign, an audit trail, a support contract |
| Partners | The right to sell or build on your product | A license for one country |
| The community | Keeping something it relies on | Delegation, donations, volunteer time |
| The treasury or a grant | A public good, or a first version | Catalyst, a treasury withdrawal |

Design for both. The user has to feel the benefit, and the payer has to see it.

### Seven models, and where they break

[Products vs Apps](products-vs-apps.md) explains each of these. Here is how to choose between them:

| Model | Who pays | Fits when… | Breaks when… |
|---|---|---|---|
| Value for value | Users | A [small, committed audience](https://www.descript.com/blog/article/what-is-value-for-value-v4v) loves the work | The audience is broad and casual, or nobody is asked |
| Value streaming | Users | Use is continuous: audio, video, play | People have to top up a wallet before they feel any value |
| Micropayments per use | Users, other software | Each use has a clear price and no account is needed | The cost of paying is close to the price |
| Delegation | Supporters, at no cost to them | You run a pool with enough stake to make blocks regularly | The pool is small and can go whole epochs without a block |
| Tokens as membership | Members, partner businesses | The perk is worth having by itself | People buy it only to sell it |
| Revenue split in a contract | Whoever transacts | Volume is steady and contributors are known | There is little volume to split |
| Grants | Treasury, foundations | You are building the first version | It is the only income |

Jonathan, a stake pool operator, made the point about delegation on call #21: pools depend on transaction volume. Without it, they have nothing left over to fund projects with.

## 4. Four ways to get there

### Find revenue before you build · Ken-Erik

**The idea:** before any code, his teams wrote the idea down, raised small amounts from a few early investors, and signed license partners in different countries. Each partner paid something up front and committed to yearly payments after launch. He put the result at two months of work for at least a year of runway.

**Who pays:** partners who will earn from the product themselves.

**Fits when:** you sell to businesses, and the problem costs them money today.

**Watch out for:** promising a product you may not deliver. Put in writing what happens if it doesn't ship, and get legal advice before you take money from investors.

**What it does for design:** partners open their doors. Ken-Erik sat with an insurer's staff and watched how they handled documents before designing anything. That is user research, paid for by the business model.

### Build what earns soonest · AdaLink

**The idea:** AdaLink runs marketing campaigns for Cardano projects. It began with campaigns for stake pools, but put token campaigns first because they could bring in revenue faster. The team spent two years pitching before its first funding, and has kept costs very low since.

**Who pays:** businesses that want to reach users.

**Fits when:** you have several ideas and little runway.

**Watch out for:** letting the quickest income pull you away from the reason you started. Nat also named a hard question: when sales are slow, is it the product or the market?

**The number to copy:** AdaLink's model is designed so that one to three paying customers sustain the whole business. Nat was clear that this is still on paper. Do you know your own number?

### Share the fee · GameChanger

**The idea:** when an app builds a transaction through GameChanger's wallet, a small fee goes to those who made it possible. It alternates between whoever runs the infrastructure and whoever brought that user to Cardano. The referral has no end date and covers every app the user connects to.

**Who pays:** the person making the transaction, a little each time.

**Fits when:** many parties add to one transaction, and there is enough volume.

**Watch out for:** low volume, and fees people don't notice until later. Payments made directly in the wallet, without an app, are left out of this fee.

**Adriano's wider argument:** on Cardano, whoever builds the transaction decides who earns from it, and he believes this is why infrastructure teams struggle. The teams in section 1 gave other reasons, but the question is a good one to ask of your own product: who decides where the money goes?

### Learn it together · Gimbalabs

**The idea:** a product is not yet a business, and the skills to get there can be learned in a group. Gimbalabs started with itself: it cut costs, looked at what it could charge for, and registered as a public benefit company so it can sign contracts and apply for grants.

**Who pays:** it depends on the project. That is what participants come to find out.

**Fits when:** you have something people use and no idea what to charge for.

**Try it:** the [Sustainability Hackathon](https://www.gimbalabs.com/sustainabilityhackathon) runs from January to June for up to 30 teams. To qualify for a reward, a team has to meet its own sustainability target two months in a row.

### What they have in common

All four decide early **who pays**, and shape the product around that person. That is 45B's view too. The money flow belongs in the user journey, next to onboarding and support, and not in a pitch deck.

## 5. Follow one fee

Someone uses an app to swap 100 ADA for a token. Who earns?

<div class="hvideo">
<iframe src="/explainers/follow-one-fee/" title="Follow one fee: who earns from a swap" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters">
<li data-t="8.85"><span class="n">1</span>The network</li>
<li data-t="16.17"><span class="n">2</span>The app</li>
<li data-t="18.73"><span class="n">3</span>The wallet</li>
<li data-t="22.04"><span class="n">4</span>The data service</li>
<li data-t="26.15"><span class="n">5</span>Who taught the user</li>
<li data-t="30.75"><span class="n">6</span>Who decides?</li>
</ol>
</div>

| Who | Do they earn? |
|---|---|
| **The network** | Yes. The transaction fee goes into a shared pot that pays stake pools, the people who delegate to them, and the treasury |
| **The app** | Only if it adds its own fee |
| **The wallet** | Only if it adds its own fee, or the app shares one |
| **The API that supplied the data** | Only if the app or the wallet pays for a plan |
| **Whoever taught the user what a wallet is** | Almost never |

The first line is automatic. **Every other line is a design decision**, and when nobody makes it, the answer is zero.

Before you add a fee, know three things:

- **Fees can work, and they can be taken away.** Uniswap Labs, which builds the best-known app for the Uniswap exchange, earned over [$50 million from a fee on its website and wallet](https://www.theblock.co/news/ecosystems/2024-08-13-uniswaps-cumulative-front-end-revenue-surpasses-50-million-310869). In December 2025 it [set that fee to zero](https://support.uniswap.org/hc/en-us/articles/20131678274957) as part of [a new agreement with its community](https://blog.uniswap.org/unification).
- **Very small splits are awkward on Cardano today.** Every payment has to carry a minimum of around 1 ADA, so you can't send five people a cent each. Collect the shares and pay them out together, once a week or once a month.
- **This may get easier.** [Nested transactions](https://product.cardano.intersectmbo.org/hardfork-planning/dijkstra/), planned for the Dijkstra upgrade, let several parties each add their own part to one transaction. Check what is live before you design around it.

## 6. Design the ask

Asking for money is an interface, and it deserves the same care as onboarding. On call #21 we talked about wallets that offer a donation option in their settings. Having the option there is not enough: it has to be part of the journey.

**Put it where people can see it.** Wikipedia moved its desktop donation link out of a collapsed menu to the top of the page. People were [13 times more likely to click it](https://www.mediawiki.org/wiki/Reading/Web/Improving_Donation_Touchpoints).

**Ask right after the value.** The best moment is when something has just worked: a swap completed, a file delivered, a ticket scanned. The worst is before the person has seen what the product does.

**Suggest an amount.** "Pay what you want" sounds generous, but it makes people decide what is fair. In [three field experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3358869), fewer people often bought when they could name the price than when the price was fixed and low. The authors' explanation is that people would rather walk away than feel cheap. Offer two or three amounts and leave the field open.

**Say what it pays for.** "Support us" is vague. Something like "2 ADA keeps the servers running for an hour" is easy to picture (use your real number). A public treasury address lets anyone check.

**Keep asking, politely.** Thunderbird, the email app, credited better appeals and donor engagement for a [21% rise in donations in 2021](https://www.ghacks.net/2022/05/15/thunderbirds-donation-drive-revenue-rose-21-in-2021/). Repeat the ask from time to time, make it easy to dismiss, and remember the answer.

| Instead of… | Try… |
|---|---|
| A "Donate" link in the footer | A line on the success screen: "This was free. Want to keep it that way?" |
| A fee that shows up only in the wallet | The fee on the review screen, with what it pays for |
| A box already ticked | A clear choice, with "No thanks" just as easy to find |
| "Upgrade to Pro" | "Export for your accountant: 5 ADA a month" |

!> Money is where deceptive design creeps in. Hidden fees, pre-ticked boxes and guilt ("No, I don't care about open source") may earn more this month, and they cost trust. See "Ethics and safety" in [Beyond UCD](beyond-ucd.md).

## 7. Test it before you build it

A business model is a guess until someone pays. You can test it as cheaply as a prototype:

1. **Ask about the past.** "What do you pay for this today?" tells you more than "would you pay for this?"
2. **Show a price.** Put it on the landing page or in a clickable prototype, and watch what people do when they reach it.
3. **Open a fake door.** Add the paid option and count the clicks. Then say honestly that it isn't ready, and offer to let people know.
4. **Sell it before it's finished.** One signed pilot or pre-order is stronger proof than a hundred sign-ups.
5. **Run it by hand.** Send the invoice yourself for the first three customers, before you write a payment contract.

Then keep an eye on a few numbers:

- How many people **come back** after a month
- How many **pay**, and how many pay a second time
- Your **real runway**: money left, divided by bills and time
- How much of your income comes from your **largest payer**. If that's a grant, you know what to work on next

## 8. Lasting is not only about money

- **Lower the bills first.** Every €50 saved is a customer you don't need to find.
- **Don't hang from one hook.** Use standard interfaces, so that you can change your API provider, host or wallet library in days and not months.
- **Share what is costly.** Projects that need the same server, audit or designer can pay for it together.
- **Open source is a promise, not an income.** It lets others carry the work on if you stop. It doesn't pay for the work by itself: hosting, support and custom work can.
- **Get a legal form when you need one.** Businesses need someone to sign with. It also brings taxes and an accountant, so put those in your pencil test.
- **Funding can be ongoing too.** Some ecosystems now pay for shared tools [from protocol income or staking yield](https://gitcoin.co/research/structural-funding-beyond-grants), rather than one grant at a time.
- **Plan a good ending.** If you have to close, people need notice, a way to export what is theirs, and somewhere to go. Blockfrost gave its mainnet users two months' notice and named services to move to.

Niels closed call #18 with a wider thought. The people we call users can also be **actors**: they take part, contribute and own. A product whose community would step in to save it has something no revenue model provides.

## 9. Your one-page sustainability plan

Copy this, fill it in with your team, and allow an hour. Leave a line blank if you don't know. The blanks are your next steps.

```text
OUR PRODUCT, IN ONE SENTENCE:

WHERE WE SIT IN THE CHAIN (infrastructure / product / service / user):

WHO USES IT:
WHO PAYS (may be someone else):
WHAT THEY PAY FOR, IN THEIR WORDS:

PENCIL TEST, PER MONTH
  Bills:
  Our time (hours x a fair rate):
  Income today:
  Level now (hobby / break-even / sustainable / thriving):
  Level we want in 12 months:
  Paying customers needed to get there:
  Real runway, in months:

THE MOMENT WE ASK FOR MONEY (which screen, right after what):
WHAT WE SAY IT PAYS FOR:

THE CHEAPEST TEST WE CAN RUN THIS MONTH:
WHAT RESULT WOULD CHANGE OUR MIND:

IF WE HAD TO STOP, WHAT HAPPENS TO OUR USERS:
```

## Over to you

- **Fill in the plan** and [tell us what you found](https://45b.io/#links), above all if one of these models works for you, or didn't.
- **Give feedback on real projects.** We are working with Cardano projects on their design, and we need people to look at the results and say what they think. It takes a few minutes each time, and no design or technical experience is needed. [Sign up to give feedback](/interventions#testing ':ignore').
- **Watch the discussion** that started this: [call #18](/calls/design-call-18-2026-12-11 ':ignore').

?> Thank you to Ken-Erik, Nat, Adriano, Newman, Niels and Jonathan for sharing how they think about this in the open.
