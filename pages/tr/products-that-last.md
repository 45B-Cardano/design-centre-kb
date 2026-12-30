# Kalıcı ürünler: sürdürülebilirlik için tasarım

[Ürünler ve uygulamalar](products-vs-apps.md), bir Cardano projesini yaşatabilecek iş modellerini sıraladı. Bu makale birini seçmenize, sınamanıza ve ürüne yerleştirmenize yardım ediyor. Baştan sona tek bir soru var: **kim, ne için ödüyor ve bu, sürdürmeye yetiyor mu?**

<div class="hvideo">
<iframe src="/explainers/products-that-last/" title="Kalıcı ürünler: dokuz bölümde hızlı bir tur" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="121.38">
<li data-t="15.79"><span class="n">1</span>İyi ürünler de kapanır</li>
<li data-t="31.43"><span class="n">2</span>Sürdürülebilir ne demek</li>
<li data-t="43.17"><span class="n">3</span>Kim, ne için ödüyor</li>
<li data-t="57.24"><span class="n">4</span>Oraya varmanın dört yolu</li>
<li data-t="69.14"><span class="n">5</span>Bir ücretin izini sürün</li>
<li data-t="79.73"><span class="n">6</span>İsteği tasarlayın</li>
<li data-t="91.13"><span class="n">7</span>Yapmadan önce sınayın</li>
<li data-t="101.62"><span class="n">8</span>Yalnızca para değil</li>
<li data-t="111.40"><span class="n">9</span>Tek sayfalık planınız</li>
</ol>
</div>

## Bu makale nereden geldi :id=where-this-article-comes-from

[18. görüşmede](/calls/design-call-18-2026-12-11 ':ignore') (2026/12/11) birkaç ekibe bir projenin kendini nasıl ayakta tutabileceğini sorduk. Her biri kendi deneyiminden farklı bir yanıt getirdi:

- **Ken-Erik**, birkaç uygulamayı fikirden finansmana taşımış bir CTO: kod yazmadan önce gelir bulun.
- **AdaLink'ten Nat**: önce en erken kazandıracak olanı yapın, bir sonraki adımı o karşılasın.
- **GameChanger'dan Adriano**: küçük bir ücreti, işlemi mümkün kılan herkesle paylaşın.
- **Gimbalabs'ten Newman**: kendi zamanınız dâhil neye mal olduğunu yazın, sonra ürünün etrafında bir iş kurun.
- **Niels**: işlemler yalnızca raylardır. Tren nedir ve insanlara hangi değeri taşır?
- **45B'den Lucas**: paranın ürüne akışını baştan tasarlayın ve insanlara adil bulduklarını ödeyebilecekleri bir alan bırakın.

Sohbet [17. görüşmede](/calls/design-call-17-2026-12-09 ':ignore') başlamış, [20.](/calls/design-call-20-2026-12-16 ':ignore'), [21.](/calls/design-call-21-2026-12-18 ':ignore') ve [23.](/calls/design-call-23-2026-12-23 ':ignore') görüşmelerde sürmüştü. Ardından konuyu daha geniş araştırdık. Kaynaklar, kullandığımız yerde bağlantılı.

## 1. İyi ürünler de kapanır :id=_1-good-products-still-close

2026'da tanınmış Cardano ürünleri aynı duvara çarptı. Kendi açıkladıkları nedenler şunlar:

- Bir analiz platformu olan **TapTools**, yılın beşinci üst düzey ayrılığının ardından faaliyetini sonlandırdığını [Haziran'da duyurdu](https://crypto.news/cardano-analytics-platform-taptools-to-shut-down-after-4-years/). "Altyapı maliyetleri gerçek. Geliştirme maliyetleri gerçek. Destek maliyetleri gerçek."
- Birçok Cardano uygulamasının üzerine kurulduğu bir API olan **Blockfrost**, [ana ağ hizmetini 2027/1/31'de kapatıyor](https://crypto.news/blockfrost-cardano-mainnet-api-shutdown/). Topluluk mülkiyetine geçmek için hazineden yaklaşık 9,8 milyon ADA istemişti; öneri yeterli oy alamadan süresi doldu.
- Bir cüzdan olan **Eternl**, sürdürülebilirlik için planladığı yolun işe yaramadığını [Aralık'ta söyledi](https://x.com/eternlwallet/status/2132380943549661566). Pro özelliklerini herkese açıyor ve bunun yerine işlem başına küçük bir hizmet ücreti planlıyor.

Hiçbiri neden olarak kullanıcı azlığını göstermedi. İnsanlar bir ürüne bağımlı olabilir, ama ürünün içinde bunu gelire çeviren hiçbir şey olmayabilir.

Bu yalnızca Cardano'nun sorunu değil. Tidelift'in 2024 anketinde [açık kaynak sorumlularının %60'ı](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) işleri için ödeme almadıklarını söyledi.

## 2. "Sürdürülebilir" sizin için ne demek? :id=_2-what-does-quotsustainablequot-mean-for-you

Her projenin şirkete dönüşmesi gerekmez. 20. görüşmede Newman, dedesinin kullandığı "kurşun kalem testini" anlattı: önce harcadığınızı, sonra kazandığınızı yazın. Ardından çoğu kişinin atladığı satırı ekledi: **kendi zamanınız**. Böylece bir projenin bulunabileceği dört yer çıkıyor:

| Düzey | Anlamı | Şu durumda yeterli… |
|---|---|---|
| **Hobi** | Faturaları kendiniz ödersiniz | Haftada birkaç saat alır ve keyif alırsınız |
| **Başa baş** | Gelir faturaları karşılar, zamanınızı değil | Başka bir geliriniz var ya da henüz erken |
| **Sürdürülebilir** | Gelir faturaları ve herkesin zamanını karşılar | İnsanlar ürüne güvenerek iş yapıyor |
| **Gelişen** | Biriktirmek, iyileştirmek ve büyümek için para kalır | Büyümek ya da kötü bir yılı atlatmak istiyorsunuz |

<div class="vscroll">
<video controls preload="metadata" playsinline poster="/explainers/pencil-test.jpg" src="/explainers/pencil-test.mp4"></video>
<ol class="vscroll-cards">
<li data-t="0.00"><img src="img/videos/pencil-title.jpg" alt="" loading="lazy"><p><span class="t">0:00</span>Bir kurşun kalem ve dürüst bir saat: ürününüz bir yıl sonra hâlâ burada olacak mı?</p></li>
<li data-t="9.71"><img src="img/videos/pencil-bills.jpg" alt="" loading="lazy"><p><span class="t">0:09</span>Önce faturalar: ayda 300 €.</p></li>
<li data-t="23.52"><img src="img/videos/pencil-time.jpg" alt="" loading="lazy"><p><span class="t">0:23</span>Sonra çoğu kişinin atladığı satır: zamanları. Gerçek maliyet 1.900 €.</p></li>
<li data-t="34.88"><img src="img/videos/pencil-income.jpg" alt="" loading="lazy"><p><span class="t">0:34</span>Tanesi 50 €'dan altı mekân 300 € getirir. İkisi de bedavaya çalışır.</p></li>
<li data-t="43.30"><img src="img/videos/pencil-levels.jpg" alt="" loading="lazy"><p><span class="t">0:43</span>Hobiden gelişmeye dört düzey. Onlar başa baş noktasında.</p></li>
<li data-t="60.09"><img src="img/videos/pencil-target.jpg" alt="" loading="lazy"><p><span class="t">1:00</span>Zamanlarını karşılamak için: 50 €'dan 38 mekân ya da 190 €'dan 10.</p></li>
<li data-t="68.32"><img src="img/videos/pencil-grant.jpg" alt="" loading="lazy"><p><span class="t">1:08</span>11.400 €'luk bir hibe 38 ay yeter; zaman hesaba katılınca altı ay.</p></li>
<li data-t="80.75"><img src="img/videos/pencil-turn.jpg" alt="" loading="lazy"><p><span class="t">1:20</span>Sıra sizde: faturalar, zaman, gelir.</p></li>
</ol>
</div>

### Çözümlü bir örnek :id=a-worked-example

İki kişi, küçük mekânlar için bir biletleme uygulaması yürütüyor. Proje kurgusal, sayılar yuvarlak ve aylık:

| | Maliyet |
|---|---|
| Barındırma ve API'ler | 120 € |
| Araçlar ve abonelikler | 30 € |
| Muhasebeci ve tüzel kişilik | 150 € |
| **Faturalar** | **300 €** |
| İki kişi, her biri 40 saat, saati 20 € | 1.600 € |
| **Faturalar ve zaman** | **1.900 €** |

50 € ödeyen altı mekân 300 € getirir. Proje başa baş gelir ve ikisi de bedavaya çalışır. Bu fiyatla sürdürülebilir olmak için **38 mekâna** ihtiyaçları var. Ayda 190 € ile **10** yeter.

Şimdi 11.400 €'luk bir hibe ekleyin. Yalnızca faturaları sayarsanız 38 ay yeter. İnsanların zamanını sayarsanız **altı** ay. Plan yapılacak sayı ikincisidir.

Test, "finansmana ihtiyacımız var" sözünü bir ekibin üzerinde çalışabileceği sorulara çevirir. 38 mekân bulabilir miyiz? Ürün, on tanesi için 190 € eder mi? Faturaları düşürebilir miyiz?

## 3. Kim, ne için ödüyor? :id=_3-who-pays-and-for-what

Bir ürün nadiren tek başına durur. Bir zincirin içindedir: altyapı ürünü mümkün kılar, biri ürünü kullanarak hizmet verir, hizmet de uçtaki insanlara yarar. **Fayda bir yöne akar, değer de her şeyi karşılamak için ters yöne geri akar.**

<div class="kbart" role="img" aria-label="Yan yana dört kutu: altyapı, ürün, hizmet sağlayıcı, kullanıcılar. Üstlerindeki ok soldan sağa gider ve &quot;fayda&quot; yazar. Altlarındaki ok sağdan sola gider ve &quot;değer&quot; yazar.">
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-weight="700"><text x="320" y="26" font-size="18" fill="#a5adde">Fayda: kayıtlar, kanıt, hizmet</text><path d="M20 48 H606" stroke="#7885ce" stroke-width="5" fill="none"/><path d="M604 36 L626 48 L604 60 Z" fill="#7885ce"/><g fill="#2a2a2a" stroke="#7885ce" stroke-width="2.5"><rect x="10" y="82" width="146" height="84" rx="12"/><rect x="168" y="82" width="146" height="84" rx="12"/><rect x="326" y="82" width="146" height="84" rx="12"/><rect x="484" y="82" width="146" height="84" rx="12"/></g><g font-size="19" fill="#f2f2ee"><text x="83" y="131">Altyapı</text><text x="241" y="131">Ürün</text><text x="399" y="120">Hizmet</text><text x="399" y="143">sağlayıcı</text><text x="557" y="131">Kullanıcılar</text></g><path d="M34 200 H620" stroke="#aaddaa" stroke-width="5" fill="none"/><path d="M36 188 L14 200 L36 212 Z" fill="#aaddaa"/><text x="320" y="238" font-size="18" fill="#aaddaa">Değer: ödemeler, finansman</text></g></svg>
</div>

Bu şema Web3 atölyelerimizden geliyor. Lucas onu [bir Web3 atölyesinde](https://learn.45b.io/calls/ch4en-sess3-2026-09-16?t=5295&d=4) canlı çizdi (bağlantı kaydı o noktada açar): "Altyapının üzerinde bir ürüne ve bu ürünleri kullanarak müşterilerine hizmet veren şirketlere ihtiyacımız var."

Oradaki örnek gerçekti:

| Zincirin halkası | Örnek | Ne katar |
|---|---|---|
| Altyapı | Cardano | Herkesin doğrulayabildiği, kimsenin sessizce değiştiremediği bir kayıt |
| Ürün | Cardano Foundation'dan [Reeve](https://cardanofoundation.org/case-studies/reeve) | Finansal verileri zincirde yayımlar |
| Hizmet sağlayıcı | Muhasebe ve denetim firması Grant Thornton | Müşterilerinin hesaplarını tasdik eder |
| Kullanıcılar | Firmanın müşterileri ve o hesaplara dayanan kişiler | Sayılara güven |

Dönüş oku, böyle bir zincirin nasıl işlemesi *gerektiğidir*. Kendi kendine çizilmez: her halkada birinin ücret almaya karar vermesi, birinin de ödemeyi kabul etmesi gerekir. Kendi projenizi konumlandırmak için iki soru:

- **Kullanıcılar nerede?** Değer ancak uçta biri yarar görürse hareket eder. İlk müşterilerin en kolayı çoğu zaman, hizmeti zaten veren birinin müşterileridir.
- **Temel dayanacak mı?** Değer altyapıya hiç ulaşmazsa üzerindeki her şey risk altındadır. Blockfrost'un kapanması, kaç uygulamanın tek bir halkaya bağlı olabileceğini gösterdi.

### Kullanan ile ödeyen çoğu zaman farklı kişilerdir :id=the-user-and-the-payer-are-often-different-people

| Kim öder | Ne için öder | Örnek |
|---|---|---|
| Kullanıcılar | Hemen hissettikleri bir şey için | Abonelik, bahşiş, takasta ücret |
| İşletmeler | İnsanlara ulaşmak, tasarruf etmek, riski azaltmak için | Kampanya, denetim izi, destek sözleşmesi |
| Ortaklar | Ürününüzü satma ya da üzerine geliştirme hakkı için | Bir ülke için lisans |
| Topluluk | Dayandığı bir şeyi korumak için | Delegasyon, bağış, gönüllü zaman |
| Hazine ya da hibe | Kamu yararı ya da ilk sürüm için | Catalyst, hazineden çekim |

İkisi için de tasarlayın. Kullanıcı yararı hissetmeli, ödeyen de görmelidir.

### Yedi model ve nerede bozuldukları :id=seven-models-and-where-they-break

[Ürünler ve uygulamalar](products-vs-apps.md) her birini açıklıyor. Aralarında seçim yapmanın yolu şu:

| Model | Kim öder | Şu durumda uygun… | Şu durumda bozulur… |
|---|---|---|---|
| Değere karşı değer | Kullanıcılar | [Küçük, bağlı bir kitle](https://www.descript.com/blog/article/what-is-value-for-value-v4v) işi seviyor | Kitle geniş ve ilgisi yüzeysel ya da kimseden istenmiyor |
| Değer akışı | Kullanıcılar | Kullanım sürekli: ses, video, oyun | İnsanlar değeri hissetmeden önce cüzdana para yüklemek zorunda |
| Kullanım başına mikro ödemeler | Kullanıcılar, başka yazılımlar | Her kullanımın net bir fiyatı var ve hesap gerekmiyor | Ödeme maliyeti fiyata yakın |
| Delegasyon | Destekçiler, onlara maliyeti olmadan | Düzenli blok üretecek kadar stake'i olan bir havuz işletiyorsunuz | Havuz küçük ve epoch'lar boyunca blok üretmeyebilir |
| Üyelik olarak token'lar | Üyeler, ortak işletmeler | Ayrıcalık tek başına sahip olmaya değer | İnsanlar yalnızca satmak için alıyor |
| Sözleşmede gelir paylaşımı | İşlemi yapan | Hacim düzenli ve katkıda bulunanlar belli | Paylaşılacak hacim az |
| Hibeler | Hazine, vakıflar | İlk sürümü yapıyorsunuz | Tek gelir bu |

Stake havuzu işletmecisi Jonathan, 21. görüşmede delegasyonla ilgili önemli noktayı belirtti: havuzlar işlem hacmine bağlıdır. Hacim olmadan projeleri finanse edecek bir şeyleri kalmaz.

## 4. Oraya varmanın dört yolu :id=_4-four-ways-to-get-there

### Yapmadan önce gelir bulun · Ken-Erik :id=find-revenue-before-you-build-·-ken-erik

**Fikir:** kod yazmadan önce ekipleri fikri yazıya döktü, birkaç erken yatırımcıdan küçük tutarlar topladı ve farklı ülkelerde lisans ortaklarıyla anlaştı. Her ortak önden bir şey ödedi ve lansmandan sonra yıllık ödeme taahhüt etti. Sonucu, en az bir yıllık ömür için iki aylık çalışma olarak özetledi.

**Kim öder:** üründen kendileri de kazanacak ortaklar.

**Şu durumda uygun:** işletmelere satıyorsunuz ve sorun bugün onlara para kaybettiriyor.

**Dikkat:** teslim edemeyebileceğiniz bir ürünü vaat etmek. Çıkmazsa ne olacağını yazıya dökün ve yatırımcılardan para almadan önce hukuki danışmanlık alın.

**Tasarıma katkısı:** ortaklar kapılarını açar. Ken-Erik, bir şey tasarlamadan önce bir sigorta şirketinin çalışanlarıyla oturup belgeleri nasıl işlediklerini izledi. Bu, iş modelinin karşıladığı kullanıcı araştırmasıdır.

### En erken kazandıranı yapın · AdaLink :id=build-what-earns-soonest-·-adalink

**Fikir:** AdaLink, Cardano projeleri için pazarlama kampanyaları yürütür. Stake havuzu kampanyalarıyla başladı, ama daha hızlı gelir getirebilecekleri için token kampanyalarını öne aldı. Ekip ilk finansmanından önce iki yıl sunum yaptı ve o zamandan beri maliyetleri çok düşük tuttu.

**Kim öder:** kullanıcılara ulaşmak isteyen işletmeler.

**Şu durumda uygun:** birkaç fikriniz ve az zamanınız var.

**Dikkat:** en hızlı gelirin sizi başlama nedeninizden uzaklaştırması. Nat zor bir soruyu da dile getirdi: satışlar yavaşsa sorun üründe mi, pazarda mı?

**Örnek alınacak sayı:** AdaLink'in modeli, bir ila üç ödeyen müşterinin tüm işi ayakta tutacağı şekilde tasarlandı. Nat bunun henüz kâğıt üzerinde olduğunu açıkça söyledi. Siz kendi sayınızı biliyor musunuz?

### Ücreti paylaşın · GameChanger :id=share-the-fee-·-gamechanger

**Fikir:** bir uygulama GameChanger cüzdanı üzerinden işlem oluşturduğunda küçük bir ücret, bunu mümkün kılanlara gider. Altyapıyı işleten ile o kullanıcıyı Cardano'ya getiren arasında dönüşümlü olarak paylaşılır. Yönlendirmenin bitiş tarihi yoktur ve kullanıcının bağlandığı her uygulamayı kapsar.

**Kim öder:** işlemi yapan kişi, her seferinde biraz.

**Şu durumda uygun:** tek bir işleme birçok taraf katkı veriyor ve yeterli hacim var.

**Dikkat:** düşük hacim ve insanların sonradan fark ettiği ücretler. Uygulama olmadan doğrudan cüzdanda yapılan ödemeler bu ücretin dışındadır.

**Adriano'nun daha geniş savı:** Cardano'da işlemi kim oluşturuyorsa ondan kimin kazanacağına o karar verir; ona göre altyapı ekiplerinin zorlanmasının nedeni budur. 1. bölümdeki ekipler başka nedenler gösterdi, ama soru kendi ürününüz için de sorulmaya değer: paranın nereye gideceğine kim karar veriyor?

### Birlikte öğrenin · Gimbalabs :id=learn-it-together-·-gimbalabs

**Fikir:** ürün henüz bir iş değildir ve oraya varmak için gereken beceriler grupça öğrenilebilir. Gimbalabs kendisiyle başladı: maliyetleri kıstı, ne için ücret alabileceğine baktı ve sözleşme imzalayıp hibelere başvurabilmek için kamu yararına şirket olarak kaydoldu.

**Kim öder:** projeye göre değişir. Katılımcılar tam da bunu bulmaya gelir.

**Şu durumda uygun:** insanların kullandığı bir şeyiniz var, ama ne için ücret alacağınızı bilmiyorsunuz.

**Deneyin:** [Sustainability Hackathon](https://www.gimbalabs.com/sustainabilityhackathon), Ocak'tan Haziran'a kadar en fazla 30 ekiple sürüyor. Ödüle hak kazanmak için bir ekip kendi sürdürülebilirlik hedefine iki ay üst üste ulaşmalıdır.

### Ortak yanları :id=what-they-have-in-common

Dördü de **kimin ödediğine** erken karar verir ve ürünü o kişinin etrafında biçimlendirir. 45B'nin görüşü de budur. Para akışının yeri yatırımcı sunumu değil, ilk kullanım ve desteğin yanında, kullanıcı yolculuğudur.

## 5. Bir ücretin izini sürün :id=_5-follow-one-fee

Biri bir uygulamada 100 ADA'yı bir token'la takas ediyor. Kim kazanıyor?

<div class="hvideo">
<iframe src="/explainers/follow-one-fee/" title="Bir ücretin izini sürün: takastan kim kazanıyor" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters">
<li data-t="8.85"><span class="n">1</span>Ağ</li>
<li data-t="16.17"><span class="n">2</span>Uygulama</li>
<li data-t="18.73"><span class="n">3</span>Cüzdan</li>
<li data-t="22.04"><span class="n">4</span>Veri hizmeti</li>
<li data-t="26.15"><span class="n">5</span>Kullanıcıya öğreten</li>
<li data-t="30.75"><span class="n">6</span>Kim karar veriyor?</li>
</ol>
</div>

| Kim | Kazanıyor mu? |
|---|---|
| **Ağ** | Evet. İşlem ücreti; stake havuzlarına, onlara delege edenlere ve hazineye ödeme yapan ortak bir havuza gider |
| **Uygulama** | Yalnızca kendi ücretini eklerse |
| **Cüzdan** | Yalnızca kendi ücretini eklerse ya da uygulama paylaşırsa |
| **Veriyi sağlayan API** | Yalnızca uygulama ya da cüzdan bir plan için ödüyorsa |
| **Kullanıcıya cüzdanın ne olduğunu öğreten** | Neredeyse hiç |

İlk satır otomatiktir. **Diğer her satır bir tasarım kararıdır** ve kimse vermediğinde yanıt sıfırdır.

Ücret eklemeden önce üç şeyi bilin:

- **Ücretler işe yarayabilir ve ellerinden alınabilir.** Uniswap borsasının en bilinen uygulamasını yapan Uniswap Labs, [sitesindeki ve cüzdanındaki ücretten 50 milyon dolardan fazla](https://www.theblock.co/news/ecosystems/2024-08-13-uniswaps-cumulative-front-end-revenue-surpasses-50-million-310869) kazandı. Aralık 2025'te, [topluluğuyla yeni bir anlaşmanın](https://blog.uniswap.org/unification) parçası olarak [bu ücreti sıfırladı](https://support.uniswap.org/hc/en-us/articles/20131678274957).
- **Çok küçük paylar bugün Cardano'da zahmetli.** Her ödeme en az yaklaşık 1 ADA taşımalıdır, yani beş kişiye birer sent gönderemezsiniz. Payları biriktirip haftada ya da ayda bir birlikte ödeyin.
- **Bu kolaylaşabilir.** Dijkstra yükseltmesi için planlanan [iç içe işlemler](https://product.cardano.intersectmbo.org/hardfork-planning/dijkstra/), birkaç tarafın tek bir işleme kendi bölümünü eklemesini sağlar. Tasarımınızı buna dayandırmadan önce neyin yayında olduğunu kontrol edin.

## 6. İsteği tasarlayın :id=_6-design-the-ask

Para istemek bir arayüzdür ve ilk kullanımla aynı özeni hak eder. 21. görüşmede ayarlarında bağış seçeneği sunan cüzdanlardan söz ettik. Seçeneğin orada olması yetmez: yolculuğun parçası olmalıdır.

**İnsanların görebileceği yere koyun.** Wikipedia, masaüstündeki bağış bağlantısını kapalı bir menüden sayfanın üstüne taşıdı. İnsanların tıklama olasılığı [13 kat arttı](https://www.mediawiki.org/wiki/Reading/Web/Improving_Donation_Touchpoints).

**Değerin hemen ardından isteyin.** En iyi an, bir şeyin az önce işe yaradığı andır: tamamlanan takas, teslim edilen dosya, okutulan bilet. En kötüsü, kişi ürünün ne yaptığını görmeden öncesidir.

**Bir tutar önerin.** "İstediğiniz kadar ödeyin" cömert görünür, ama neyin adil olduğuna karar vermeyi insanlara bırakır. [Üç saha deneyinde](https://pmc.ncbi.nlm.nih.gov/articles/PMC3358869), fiyatı kendileri belirleyebildiğinde, sabit ve düşük fiyata göre çoğu zaman daha az kişi satın aldı. Yazarların açıklaması, insanların cimri hissetmektense vazgeçmeyi yeğlediği. İki üç tutar önerin ve alanı açık bırakın.

**Neyi karşıladığını söyleyin.** "Bize destek olun" belirsizdir. "2 ADA sunucuları bir saat çalıştırır" gibi bir şey kolayca canlanır (kendi gerçek sayınızı kullanın). Herkese açık bir hazine adresi, isteyenin kontrol etmesini sağlar.

**İstemeyi nazikçe sürdürün.** E-posta uygulaması Thunderbird, [2021'de bağışlardaki %21'lik artışı](https://www.ghacks.net/2022/05/15/thunderbirds-donation-drive-revenue-rose-21-in-2021/) daha iyi çağrılara ve bağışçı ilişkilerine bağladı. İsteği ara ara yineleyin, kapatmayı kolaylaştırın ve yanıtı hatırlayın.

| Bunun yerine… | Şunu deneyin… |
|---|---|
| Alt bilgide "Bağış yap" bağlantısı | Başarı ekranında bir satır: "Bu ücretsizdi. Böyle kalmasını ister misiniz?" |
| Yalnızca cüzdanda görünen ücret | Gözden geçirme ekranında, neyi karşıladığıyla birlikte ücret |
| Önceden işaretlenmiş kutu | "Hayır, teşekkürler"in aynı kolaylıkla bulunduğu net bir seçim |
| "Pro'ya yükselt" | "Muhasebeciniz için dışa aktarın: ayda 5 ADA" |

!> Aldatıcı tasarımın sızdığı yer paradır. Gizli ücretler, önceden işaretli kutular ve suçluluk duygusu ("Hayır, açık kaynak umurumda değil") bu ay daha çok kazandırabilir, ama güvene mal olur. [UCD'nin ötesi](beyond-ucd.md) makalesindeki "Etik ve güvenlik" bölümüne bakın.

## 7. Yapmadan önce sınayın :id=_7-test-it-before-you-build-it

Biri ödeyene kadar iş modeli bir tahmindir. Onu bir prototip kadar ucuza sınayabilirsiniz:

1. **Geçmişi sorun.** "Bugün bunun için ne ödüyorsunuz?" sorusu, "bunun için öder miydiniz?" sorusundan daha çok şey söyler.
2. **Bir fiyat gösterin.** Fiyatı açılış sayfasına ya da tıklanabilir bir prototipe koyun ve insanların oraya gelince ne yaptığını izleyin.
3. **Sahte bir kapı açın.** Ücretli seçeneği ekleyin ve tıklamaları sayın. Sonra hazır olmadığını dürüstçe söyleyin ve hazır olunca haber vermeyi önerin.
4. **Bitmeden satın.** İmzalanmış bir pilot ya da ön sipariş, yüz kayıttan daha güçlü bir kanıttır.
5. **Elle yürütün.** Bir ödeme sözleşmesi yazmadan önce ilk üç müşteriye faturayı kendiniz gönderin.

Sonra birkaç sayıyı izleyin:

- Bir ay sonra kaç kişi **geri geliyor**
- Kaç kişi **ödüyor** ve kaçı ikinci kez ödüyor
- **Gerçek ömrünüz**: kalan para bölü faturalar ve zaman
- Gelirinizin ne kadarı **en büyük ödeyenden** geliyor. Bu bir hibeyse sırada neyin üzerinde çalışacağınız belli

## 8. Kalıcılık yalnızca para değil :id=_8-lasting-is-not-only-about-money

- **Önce faturaları düşürün.** Tasarruf edilen her 50 €, bulmanız gerekmeyen bir müşteridir.
- **Tek kancaya asılı kalmayın.** Standart arayüzler kullanın; böylece API sağlayıcınızı, barındırmanızı ya da cüzdan kitaplığınızı aylar değil günler içinde değiştirebilirsiniz.
- **Pahalı olanı paylaşın.** Aynı sunucuya, denetime ya da tasarımcıya ihtiyaç duyan projeler bunu birlikte karşılayabilir.
- **Açık kaynak bir sözdür, gelir değil.** Siz durursanız başkalarının işi sürdürmesini sağlar. İşi tek başına karşılamaz: barındırma, destek ve özel işler karşılayabilir.
- **Gerektiğinde yasal bir yapı kurun.** İşletmelerin sözleşme imzalayacağı birine ihtiyacı vardır. Bu, vergi ve muhasebeci de getirir; onları da kurşun kalem testinize ekleyin.
- **Finansman da sürekli olabilir.** Bazı ekosistemler artık ortak araçları tek tek hibelerle değil, [protokol gelirinden ya da stake getirisinden](https://gitcoin.co/research/structural-funding-beyond-grants) karşılıyor.
- **İyi bir son planlayın.** Kapanmanız gerekirse insanların önceden haberi olmalı, kendilerine ait olanı dışa aktarabilmeli ve gidecek bir yerleri olmalı. Blockfrost ana ağ kullanıcılarına iki ay önceden haber verdi ve geçebilecekleri hizmetleri belirtti.

Niels 18. görüşmeyi daha geniş bir düşünceyle kapattı. Kullanıcı dediğimiz insanlar **aktör** de olabilir: katılır, katkı verir ve sahip olurlar. Topluluğu onu kurtarmak için devreye girecek bir üründe, hiçbir gelir modelinin sağlayamadığı bir şey vardır.

## 9. Tek sayfalık sürdürülebilirlik planınız :id=_9-your-one-page-sustainability-plan

Bunu kopyalayın, ekibinizle doldurun ve bir saat ayırın. Bilmiyorsanız satırı boş bırakın. Boşluklar sonraki adımlarınızdır.

```text
TEK CÜMLEDE ÜRÜNÜMÜZ:

ZİNCİRDEKİ YERİMİZ (altyapı / ürün / hizmet / kullanıcı):

KİM KULLANIYOR:
KİM ÖDÜYOR (başka biri olabilir):
KENDİ SÖZLERİYLE, NE İÇİN ÖDÜYORLAR:

KURŞUN KALEM TESTİ, AYLIK
  Faturalar:
  Zamanımız (saat x adil bir ücret):
  Bugünkü gelir:
  Şu anki düzey (hobi / başa baş / sürdürülebilir / gelişen):
  12 ay içinde istediğimiz düzey:
  Oraya varmak için gereken ödeyen müşteri sayısı:
  Gerçek ömür, ay olarak:

PARA İSTEDİĞİMİZ AN (hangi ekran, neyin hemen ardından):
NEYİ KARŞILADIĞINI SÖYLÜYORUZ:

BU AY YAPABİLECEĞİMİZ EN UCUZ SINAMA:
HANGİ SONUÇ FİKRİMİZİ DEĞİŞTİRİR:

DURMAK ZORUNDA KALSAK KULLANICILARIMIZA NE OLUR:
```

## Söz sizde :id=over-to-you

- **Planı doldurun** ve [ne bulduğunuzu bize anlatın](https://45b.io/#links); özellikle bu modellerden biri sizde işliyorsa ya da işlemediyse.
- **Gerçek projelere geri bildirim verin.** Cardano projeleriyle tasarımları üzerinde çalışıyoruz ve sonuçlara bakıp ne düşündüğünü söyleyecek insanlara ihtiyacımız var. Her seferinde birkaç dakika sürer; tasarım ya da teknik deneyim gerekmez. [Geri bildirim vermek için kaydolun](/interventions#testing ':ignore').
- Bunu başlatan **tartışmayı izleyin**: [18. görüşme](/calls/design-call-18-2026-12-11 ':ignore').

?> Bu konuda nasıl düşündüklerini açıkça paylaştıkları için Ken-Erik, Nat, Adriano, Newman, Niels ve Jonathan'a teşekkür ederiz.
