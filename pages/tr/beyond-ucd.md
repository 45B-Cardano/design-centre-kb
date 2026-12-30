# UCD'nin ötesi: Web3 için tasarım çerçeveleri ve yaklaşımları

[Mevcut duruma genel bakış](lay-of-the-land.md) temelleri ele aldı: kullanıcı odaklı tasarım (UCD), Nielsen'in kullanılabilirlik ilkeleri, ethereum.org'un Web3 ilkeleri, Bitcoin Design Guide'ın kendi saklama kalıpları ve uygulamalarla cüzdanların bağlanmasının pek çok yolu. Bu makale bir adım öteye gidiyor. UCD, bir ekranın kullanılabilir olup olmadığını sorar. Aşağıdaki çerçeveler ise doğru ürünü yapıp yapmadığımızı, ürünün cüzdanlar, zincirler, insanlar ve yıllar boyunca bütün kalıp kalmadığını ve biri kullanıcıyı kandırmaya çalıştığında güvenli kalıp kalmadığını sorar.

Bunu [20. görüşmede](/calls ':ignore') (2026/12/16), başlangıç noktası olarak bir yapay zekâ asistanıyla canlı araştırdık; sonra sonuçları kontrol edip yeniden yazdık. Her maddede kısa bir tanım, Web3'te neden önemli olduğu, bulabildiğimiz yerde Cardano'dan bir örnek ve nereden okunacağı var. Her biri ayrıca etiketli:

- **Yerleşik**: arkasında geniş bir birikim olan, iyi bilinen uygulama.
- **Gelişmekte**: yaygınlaşıyor, ama kalıpları ve araçları hâlâ oturuyor.
- **Abartı riski**: izlemeye değer, ama vaatler ortaya konanın önünde gidiyor.

?> Bu bir ders programı değil, bir harita. Önünüzdeki soruna uyan maddeyi seçin ve neyin eksik olduğunu söylemek için bir [görüşmeye](join-calls.md) gelin.

<div class="hvideo">
<iframe src="/explainers/beyond-ucd/" title="UCD'nin ötesi: dokuz bölümde hızlı bir tur" allow="fullscreen" allowfullscreen loading="lazy"></iframe>
<ol class="hvideo-chapters" data-end="154.39">
<li data-t="21.33"><span class="n">1</span>Süreç ve strateji</li>
<li data-t="38.04"><span class="n">2</span>Davranış ve biliş</li>
<li data-t="52.57"><span class="n">3</span>Erişilebilirlik ve kapsayıcılık</li>
<li data-t="70.10"><span class="n">4</span>İçerik tasarımı ve UX yazarlığı</li>
<li data-t="86.22"><span class="n">5</span>Etik ve güvenlik</li>
<li data-t="99.24"><span class="n">6</span>Tasarım sistemleri ve operasyonları</li>
<li data-t="111.48"><span class="n">7</span>Topluluklarda araştırma</li>
<li data-t="127.60"><span class="n">8</span>Web3'e özgü değişimler</li>
<li data-t="138.56"><span class="n">9</span>Yapay zekâ çağında tasarım</li>
</ol>
</div>

## 1. Süreç ve strateji: ekrandan önce :id=_1-process-and-strategy-before-the-screen

UCD, ne yapacağınızı zaten bildiğinizi varsayar. Bu çerçeveler daha öncesinde çalışır: neyin yapılmaya değer olduğuna karar verir ve onu çevresindeki her şeye bağlar.

### Double Diamond (Çift Elmas) · Yerleşik :id=double-diamond-·-established

**Nedir:** iki tur açılma ve daralma. Önce sorunu geniş biçimde keşfedin ve doğru soruna karar verin. Sonra çözümleri geniş biçimde keşfedin ve neyi sunacağınıza karar verin.

**Web3'ün buna neden ihtiyacı var:** Web3 ekipleri çoğu zaman ilk elması atlar. Teknik bir yapı taşından ("bir Hydra head", "bir akıllı sözleşme") başlar ve hangi insan sorununu çözdüğünü sormadan üzerine bir arayüz oturturlar.

**Örnek:** Hydra üzerinde çevrim içi bir kart oyunu tasarlamadan önce, oyuncuların çevrim içi platformlara neden güvenmediğini sorun: hileli karıştırma, danışıklı oyun, dondurulan para çekimleri. Yanıtın doğrulanabilir dağıtım ve hızlı zincir dışı oyun olduğuna ancak ondan sonra karar verin.

**Okuma:** Design Council, *Framework for Innovation* (Double Diamond); Dan Nessler, *How to apply a design thinking, HCD, UX or any creative process from scratch* ("yenilenmiş" Double Diamond).

### Jobs-to-be-Done ve Outcome-Driven Innovation · Yerleşik :id=jobs-to-be-done-and-outcome-driven-innovation-·-established

**Nedir:** insanlar özellik ya da token satın almaz. Belirli bir durumda ilerlemek için bir ürünü "işe alırlar" ve ürünün bunu ne kadar iyi yaptığını, istedikleri sonuçlara göre ölçebilirsiniz.

**Web3'ün buna neden ihtiyacı var:** kripto dünyasının ön yargısını aşar. Kimse "merkeziyetsiz miras" istemez. İnsanlar, ailelerinin uzun bir hukuki süreç olmadan konut kredisini ödeyebilmesini ister.

**Örnek:** bir cüzdana bir özellik daha eklemeden önce, yakın zamanda cüzdan değiştiren kişilerle görüşün; eskisini neden bıraktıklarını ve yenisini hangi iş için "işe aldıklarını" sorun.

**Okuma:** Clayton Christensen, *Competing Against Luck*; Anthony Ulwick, *Jobs to be Done: Theory to Practice*.

### Lean UX ve sürekli keşif (Continuous Discovery) · Yerleşik :id=lean-ux-and-continuous-discovery-·-established

**Nedir:** baştan ayrıntılı şartnameler yazmak yerine, kullanıcılarla düzenli temas ve riskli varsayımların açık bir listesiyle kısa hipotez, deney ve öğrenme döngüleri yürütmek.

**Web3'ün buna neden ihtiyacı var:** akıllı sözleşmelerin denetimi pahalıdır ve yayına alındıktan sonra değiştirmek zordur. Aiken ya da Plutus doğrulayıcılarını yazmadan önce bir fikri tıklanabilir bir prototiple sınamak aylar kazandırabilir.

**Örnek:** bir müzik uygulaması için telif paylaşım sözleşmesi geliştirmeden önce, bir "sahte kapıyla" ("yakında" sayfasına götüren bir düğme) dinleyicilerin sanatçılara zincir üstünde ödeme yapıldığını fark edip etmediğini ya da önemseyip önemsemediğini sınayın.

**Okuma:** Jeff Gothelf and Josh Seiden, *Lean UX*; Teresa Torres, *Continuous Discovery Habits*.

### Hizmet tasarımı ve hizmet planları · Yerleşik :id=service-design-and-blueprinting-·-established

**Nedir:** kullanıcının zaman içindeki tüm yolculuğunu, perde arkasında olan her şeyle birlikte haritalamak: başka insanlar, akıllı sözleşmeler, indeksleyiciler, zincir dışı hizmetler ve gerçek dünya olayları.

**Web3'ün buna neden ihtiyacı var:** Web3 ürünleri uygulama, cüzdan, ikinci katman, itibari para girişi ve hukuki ya da fiziksel dünya arasındaki dikişlerde bozulur. Tek bir ekran bu dikişleri göstermez.

**Örnek:** yolculuğu yıllara ya da birkaç kişiye yayılan her ürün. Bir miras ya da uzun vadeli tasarruf ürünü, kurulumdan yıllarca süren hareketsizliğe, oradan ölüm belgesine, mirasçıların taleplerine ve cüzdan kurtarmaya uzanır. Hydra tabanlı bir oyun zincir üstü katılımdan zincir dışı oyuna, oradan mutabakata gider ve biri yarı yolda koptuğunda yeniden çalışabilmelidir.

**Okuma:** Andy Polaine, Lavrans Løvlie and Ben Reason, *Service Design: From Insight to Implementation*.

### Hangisine başvurmalı :id=which-one-to-reach-for

| Çerçeve | Şu durumda ötekilerden iyidir… |
|---|---|
| Double Diamond | Ekip teknik bir özelliğe takılıp kalmış ve kullanıcının sorununu yeniden tanımlaması gerekiyor |
| JTBD / ODI | Geleneksel bir pazara (müzik, tasarruf, miras planlama) giriyor ve Web2 ya da çevrim dışı alışkanlıklarla yarışıyorsunuz |
| Lean UX | Mühendislik zamanı kıt ve riskli varsayımların sözleşmeler yazılmadan sınanması gerekiyor |
| Hizmet tasarımı | Deneyim birkaç kanala, kişiye, uzun zaman dilimlerine ya da gerçek dünyadaki el değiştirmelere yayılıyor |

## 2. Davranış ve biliş: insanlar gerçekte nasıl karar verir :id=_2-behavior-and-cognition-how-people-actually-decide

### Zihinsel modeller · Yerleşik :id=mental-models-·-established

**Nedir:** insanlar bir sistemin nasıl çalıştığını, verisinin gerçek yapısından değil, zaten bildikleri benzetmelerden (banka hesabı, cüzdandaki nakit, bir yığın fiş) tahmin eder.

**Web3'ün buna neden ihtiyacı var:** Cardano'nun eUTxO modelinde token'larla birlikte kilitlenen asgari bir ADA tutarı, teminat ve yalnızca bir kez harcanabilen UTxO'lar vardır. Bu, insanların bankacılıktan ve hesap tabanlı zincirlerden getirdiği "hesap bakiyesi" modeliyle çatışır. Arayüz bu tesisatı sızdırdığında kullanıcılar gördüklerine güvenmeyi bırakır.

**Örnek:** 100 ADA'sı ve birkaç token'ı olan bir kullanıcı 100 ADA'nın tamamını gönderemez, çünkü bir kısmı token'larla kalmalıdır. Arayüz bunu asgari UTxO değeri hatası olarak değil, "token'larınızla birlikte tutulan ADA" olarak açıklamalıdır.

**Okuma:** Don Norman, *The Design of Everyday Things* (1. ve 2. bölümler); Nielsen Norman Group, [*Mental Models*](https://www.nngroup.com/articles/mental-models/); Mai et al., *User Mental Models of Cryptocurrency Systems* (SOUPS 2020).

### Bilişsel yük · Yerleşik :id=cognitive-load-·-established

**Nedir:** çalışma belleği küçüktür. İyi tasarım, arayüzün kendisinden gelen çabayı ortadan kaldırır; böylece insanlar dikkatlerini gerçekten önemli olan karara harcayabilir.

**Web3'ün buna neden ihtiyacı var:** tüm dikkatini hash'leri, lovelace tutarlarını ve betik adreslerini çözmeye harcayan birinin, işlemin istemediği bir şey yaptığını fark edecek dikkati kalmaz.

**Örnek:** karmaşık bir sözleşmenin kurulumunu, epoch'lar, betik adresleri ve datum alanlarıyla dolu tek bir ekran yerine, her birinde tek karar olan adımlara bölmek.

**Okuma:** John Sweller'ın bilişsel yük kuramı üzerine çalışmaları; Jon Yablonski, [*Laws of UX*](https://lawsofux.com/) (Miller yasası, Hick yasası ve diğerleri).

### Davranışsal tasarım ve sürtünme · Yerleşik :id=behavioral-design-and-friction-·-established

**Nedir:** sürtünmeyi bilinçli olarak ayarlamak. Onu güvenli, alışılmış eylemlerden çıkarın; geri alınamaz, yüksek riskli eylemlerden önce bilinçli "hız kesiciler" ekleyin.

**Web3'ün buna neden ihtiyacı var:** Web2 her şeyi tek tıka indirger. Kendi saklamanızda ise zahmetsiz imza bir risktir. Doğru yerdeki sürtünme felaketleri önler.

**Örnek:** bir Hydra head içinde oynanan oyundaki hamleler anlık olabilir ve cüzdan penceresi gerektirmeyebilir. Bir cüzdanı kimin devralacağını değiştirmek ya da yeni bir adrese yüksek tutar göndermek ise bir gözden geçirme ekranını, bir duraklamayı ya da bir bekleme süresini hak eder.

**Okuma:** Daniel Kahneman, *Thinking, Fast and Slow* (hızlı ve yavaş düşünme); BJ Fogg, *Tiny Habits* (Fogg Davranış Modeli).

### Güven ayarı · Web3'te gelişmekte :id=trust-calibration-·-emerging-in-web3

**Nedir:** insanların ne kötü niyetli bir uygulamaya körü körüne güveneceği ne de meşru birini korkudan terk edeceği sinyaller tasarlamak.

**Web3'ün buna neden ihtiyacı var:** "güven gerektirmeyen" protokoller yine de insanlardan bir ön yüze, bir denetime ve bir kurtarma yoluna güvenmelerini ister. Fazla güven de az güven de başarısızlıktır.

**Örnek:** doğrulanabilir rastgelelik kullanan bir oyun, oyunculardan adilliğe inanmalarını ya da bir kriptografi makalesi okumalarını istemek yerine, herkesin kontrol edebileceği basit bir "bu dağıtımı doğrula" makbuzu gösterebilir.

**Okuma:** Rachel Botsman, *Who Can You Trust?*; insanların kripto parayı nasıl anladığına dair kullanılabilir güvenlik araştırmaları (SOUPS ve CHI makaleleri).

## 3. Erişilebilirlik ve kapsayıcılık :id=_3-accessibility-and-inclusion

### WCAG 2.2 ve bilişsel erişilebilirlik · Yerleşik :id=wcag-22-and-cognitive-accessibility-·-established

**Nedir:** arayüzleri görme, hareket, işitme ya da bilişsel engeli olan kişiler için algılanabilir, kullanılabilir, anlaşılır ve sağlam kılmak.

**Web3'ün buna neden ihtiyacı var:** kurtarma ifadesini kopyalamak, adresler arasındaki minik farkları karşılaştırmak, zaman aşımına uğrayan cüzdan pencereleri ve yalnızca renkle gösterilen durumlar temel erişilebilirlikte sınıfta kalır. Bunlar, çoğu zaman tam da korunacak birikimi olan yaşlıları dışarıda bırakır.

**Örnek:** yüksek karşıtlıklı yazı, cüzdan bağlantılarında cömert süreler, ekran okuyucunun okuyabileceği işlem özetleri ve yazdırılabilen kurtarma kitleri.

**Okuma:** W3C, [*Web Content Accessibility Guidelines 2.2*](https://www.w3.org/TR/WCAG22/); W3C, [*Making Content Usable for People with Cognitive and Learning Disabilities*](https://www.w3.org/TR/coga-usable/).

### Düşük bant genişliği, önce çevrim dışı ve basit cihazlar · Yerleşik :id=low-bandwidth-offline-first-and-low-end-devices-·-established

**Nedir:** kesintili bağlantılar, pahalı mobil veri ve giriş seviyesi Android telefonlar için tasarlamak.

**Web3'ün buna neden ihtiyacı var:** Cardano'nun Afrika, Latin Amerika ve Güneydoğu Asya'da güçlü taban toplulukları var; buralarda ağır JavaScript paketleri, sürekli sorgulama ve yüksek çözünürlüklü medya çöker.

**Örnek:** ses kalitesini bağlantıya göre ayarlayan, üst veriyi önbelleğe alan ve cüzdan adımlarını hafif tutan bir medya uygulaması; böylece yavaş 3G bağlantısındaki dinleyiciler kopmaz.

**Okuma:** web.dev, [*The Offline Cookbook*](https://web.dev/articles/offline-cookbook) ve Core Web Vitals rehberleri; Inclusive Design Research Centre.

### Yalın dil, yerelleştirme ve kültürel uyum · Yerleşik :id=plain-language-localization-and-cultural-fit-·-established

**Nedir:** İngilizce kripto jargonunu makineyle çevirmek yerine arayüzleri başka dillere, yazılara, sağdan sola düzenlere ve yerel para alışkanlıklarına uyarlamak.

**Web3'ün buna neden ihtiyacı var:** "stake", "burn", "epoch" ya da "gas" gibi sözcükler ya çevrilemez ya da başka dillerde ürkütücü sözcük anlamları kazanır.

**Örnek:** bahşiş, hamilik ve satın alma farklı kültürlerde farklı toplumsal eylemlerdir. Üretici destekleme özelliği, her pazarda doğal gelen hangisiyse onu kullanmalıdır.

**Okuma:** W3C, *Internationalization* için en iyi uygulamalar; Sasha Costanza-Chock, *Design Justice* ve [Design Justice Network ilkeleri](https://designjustice.org/read-the-principles).

## 4. İçerik tasarımı ve UX yazarlığı :id=_4-content-design-and-ux-writing

### Güvenlik katmanı olarak içerik tasarımı · Yerleşik :id=content-design-as-a-safety-layer-·-established

**Nedir:** bilgiyi yapılandırmak ve arayüz metinlerini, insanlar harekete geçmeden önce ne olacağını anlayacak biçimde yazmak.

**Web3'ün buna neden ihtiyacı var:** Web3 UX'inde ters giden şeylerin çoğu bir dil sorunudur. Arayüzler, kullanıcının ne yapmaya çalıştığını ve ne olacağını göstermek yerine defterin iç işleyişini (datum, redeemer, CBOR, lovelace) gösterir.

**Örnek:** "Inline datum'u güncellemek için işlemi imzalayın" yerine "Alice'i lehtarınız olarak onaylayın: 12 ay hareketsizlikten sonra %50 alır".

**Okuma:** Sarah Winters, *Content Design*; Torrey Podmajersky, *Strategic Writing for UX*.

### Her yerde tek söz dağarcığı · Yerleşik :id=one-vocabulary-everywhere-·-established

**Nedir:** uygulama, cüzdan istemleri, belgeler ve hata mesajları için ortak bir sözlük tutmak; böylece aynı şeyin asla üç adı olmaz.

**Web3'ün buna neden ihtiyacı var:** uygulama "Yatır", cüzdan "Betiğe kilitle", gezgin "Sözleşme çağrısı" dediğinde insanlar paniğe kapılır ve vazgeçer.

**Örnek:** Hydra tabanlı bir uygulama "Katıl", "Bu masadaki bakiyeniz" ve "Nakde çevir" ifadelerini seçer; bunları uygulamada, belgelerde ve paylaşımlarında kullanır, asla "Commit UTxO" ya da "Fanout" demez.

**Okuma:** Carrie Hane ve Mike Atherton, *Designing Connected Content*; [GOV.UK](https://www.gov.uk/guidance/style-guide) ve Shopify Polaris gibi herkese açık stil rehberleri.

## 5. Etik ve güvenlik :id=_5-ethics-and-safety

### Aldatıcı tasarım denetimleri · Yerleşik :id=deceptive-design-audits-·-established

**Nedir:** insanları niyet etmedikleri mali taahhütlere, bağımlılığa ya da gizlilik kaybına iten arayüz oyunlarını bulup kaldırmak.

**Web3'ün buna neden ihtiyacı var:** token teşvikleri ekipleri geri sayım sayaçlarına, gizli ücretlere ve kaymaya, önceden işaretlenmiş kilitlere ve fırsatı kaçırma korkusu mekaniklerine özendirir. Avrupa'da Dijital Hizmetler Yasası da çevrim içi platformlarda aldatıcı arayüzleri kısıtlar (25. madde).

**Örnek:** bir oyunun ya da alım satım uygulamasının ücretleri baştan açıkladığını, olasılıkların net olduğunu ve hiçbir şeyin kayıptan hemen sonra "yeniden satın almaya" itmediğini kontrol eden bir denetim.

**Okuma:** Harry Brignull, [*Deceptive Patterns*](https://www.deceptive.design/).

### İşlem önizlemeleri ve okunabilir imza · Gelişmekte, standartlaşıyor :id=transaction-previews-and-readable-signing-·-emerging-becoming-standard

**Nedir:** herhangi bir şey imzalanmadan önce bakiyelerdeki ve izinlerdeki değişikliği tam olarak göstermek.

**Web3'ün buna neden ihtiyacı var:** insanlardan okuyamadıkları ham işlem verisini imzalamaları istenir ve "kör imza", cüzdan boşaltıcıların başlıca yollarından biridir. Birçok EVM cüzdanı artık imzadan önce işlemi simüle ediyor. Cardano'da cüzdanlar girdileri ve çıktıları gösterir, ama bunun ne kadar okunabilir olduğu çok değişir.

**Örnek:** "50 ADA gönderiyorsunuz · 50 masa fişi alıyorsunuz · Cüzdanınızdan başka hiçbir şey çıkmıyor" yazan bir önizleme. Kısa, okunabilir bir mesaj da [CIP-20](https://cips.cardano.org/cip/CIP-0020)'ye (üst veri etiketi 674) göre üst veri olarak işlemle birlikte gidebilir; birçok cüzdan ve gezgin bunu gösterir.

**Okuma:** Rabby gibi cüzdanların işlem simülasyonu özellikleri; CIP-20 belirtimi.

### Saldırganlara karşı tasarım · Gelişmekte :id=designing-against-attackers-·-emerging

**Nedir:** saldırganların ön yüzünüzü klonlayacağını, alan adınızı taklit edeceğini ya da panodaki kopyalanmış adresi değiştireceğini varsayarak tasarlamak.

**Web3'ün buna neden ihtiyacı var:** ele geçirilmiş bir ön yüz, akıllı sözleşmede hiç hata olmasa bile cüzdanları boşaltabilir.

**Örnek:** hayranların asla benzer görünen bir hesaba bahşiş göndermemesi için üreticilere doğrulanmış adlar ve adres defterleri; her adresin ilk ve son karakterlerini göstermek ve adres kullanıcı için yeniyse açık bir uyarı vermek.

**Okuma:** NIST, *Digital Identity Guidelines* (SP 800-63); OWASP, [*Smart Contract Top 10*](https://owasp.org/www-project-smart-contract-top-10/).

## 6. Küçük ekipler için tasarım sistemleri ve tasarım operasyonları :id=_6-design-systems-and-design-ops-for-small-teams

### Tasarım token'ları · Yerleşik :id=design-tokens-·-established

**Nedir:** renkleri, boşlukları, yazı biçimini ve köşe yarıçaplarını bir kez yazılan ve CSS'te, mobil uygulamalarda ve tasarım araçlarında aynı şekilde kullanılan değişkenler olarak saklamak.

**Web3'ün buna neden ihtiyacı var:** küçük ekipler aynı anda bir web uygulaması, bir mobil eşlikçi ve gömülebilir bileşenler sunar; stilleri elle eşitlemeye ayıracak saatleri yoktur.

**Örnek:** her projenin kendi markasına göre biçimlendirdiği, Cardano'ya özgü ortak bir bileşen seti (bağlan düğmesi, adres etiketi, ADA ve token tutarı biçimlendirici, işlem durumu bildirimi).

**Okuma:** W3C Design Tokens Community Group, [*Design Tokens Format Module*](https://www.designtokens.org/); Nathan Curtis'in tasarım sistemleri üzerine yazıları (EightShapes).

### Açık kaynak ekipleri için yalın tasarım operasyonları · Yerleşik :id=lean-design-ops-for-open-source-teams-·-established

**Nedir:** bir iki tasarımcının, çoğunlukla mühendislerden oluşan birkaç ekibi desteklemesini sağlayan hafif alışkanlıklar: ortak issue şablonları, kaydedilmiş eşzamansız eleştiriler, yaşayan bir bileşen kitaplığı.

**Web3'ün buna neden ihtiyacı var:** erken dönem Cardano ekipleri çoğunlukla Discord ve GitHub'da eşzamansız çalışan geliştiricilerdir. Kimsenin bakmadığı tasarım dosyaları hızla eskir.

**Örnek:** GitHub'da bir "tasarım incelemesi" issue şablonu, toplantı yerine kısa kayıtlı anlatımlar ve kodun yanında Storybook gibi bir araçta belgelenmiş bileşenler.

**Okuma:** Nielsen Norman Group, *DesignOps 101*; Brad Frost, [*Atomic Design*](https://atomicdesign.bradfrost.com/).

?> [Penpot](https://penpot.app/) gibi ücretsiz ve açık kaynaklı araçlar tasarım token'larını ve bileşenleri destekler, kendi sunucunuzda da barındırılabilir ([Mevcut duruma genel bakış](lay-of-the-land.md) makalesine bakın).

## 7. Takma adlı ve merkeziyetsiz topluluklarda araştırma :id=_7-research-in-pseudonymous-and-decentralized-communities

### Moderatörsüz uzaktan test · Yerleşik :id=unmoderated-remote-testing-·-established

**Nedir:** insanlar bir prototip ya da test ağı sürümü üzerindeki görevleri kendi zamanlarında, ekran ve ses kaydederek ve kim olduklarını açıklamak zorunda kalmadan tamamlar.

**Web3'ün buna neden ihtiyacı var:** birçok kripto kullanıcısı takma adlı kalmaya değer verir ve farklı saat dilimlerinde yaşar. Kamera açık, randevulu görüntülü görüşmede ısrar etmek kimin katılacağını çarpıtır.

**Örnek:** Cardano'nun preprod test ağında, her birine önceden bakiye yüklenmiş bir test cüzdanı verilen takma adlı topluluk üyeleriyle ilk kullanımı test etmek.

**Okuma:** Erika Hall, *Just Enough Research*; Nielsen Norman Group'un uzaktan kullanılabilirlik testi rehberleri.

### Davranış araştırması olarak zincir üstü veri · UX'te gelişmekte :id=on-chain-data-as-behavioral-research-·-emerging-in-ux

**Nedir:** insanların yaptıklarıyla söylediklerini karşılaştırmak için, herkese açık defterin gösterdiklerini (nerede vazgeçildiği, başarısız işlemler, tekrar kullanım) görüşmelerle birleştirmek.

**Web3'ün buna neden ihtiyacı var:** Web2 analitiği cüzdan sınırında durur ve çoğu zaman gizlilik araçlarınca engellenir. Defter ise gerçek davranışı herkese açık biçimde kaydeder.

**Örnek:** Koios gibi bir indeksleyiciyle bir sözleşme kurulumunun 1. adımını tamamlayıp 2. adımı hiç tamamlamayan kaç kişi olduğunu görmek, sonra nedenini öğrenmek için birkaçıyla görüşmek.

**Okuma:** Sam Ladner, *Mixed Methods*.

!> Zincir üstü veri herkese açıktır ama yine de kişiseldir. Toplulaştırın, tek tek kişileri öne çıkarmayın ve kullandığınızda bunu söyleyin.

### Topluluk öncülüğünde, yönetişime duyarlı ortak tasarım · Gelişmekte :id=community-led-and-governance-aware-co-design-·-emerging

**Nedir:** tasarım geri bildirimini ve önceliklerini tek bir ürün yöneticisine bırakmak yerine açık topluluk görüşmelerine ve zincir üstü yönetişime yerleştirmek.

**Web3'ün buna neden ihtiyacı var:** Plomin hard fork'u (Ocak 2025) CIP-1694 yönetişimini tamamladığından beri, Cardano araçlarının çoğu tek bir şirkete değil DRep'lere, hazineye ve topluluğuna hesap verir.

**Örnek:** yayındaki Cardano uygulamalarını ortak bir ilke puan kartıyla değerlendiren ve sonuçları yayımlayan açık görüşmeler; böylece ekipler bunlara Catalyst ya da hazine önerilerinde atıf yapabilir.

**Okuma:** Elinor Ostrom, *Governing the Commons*; [CIP-1694](https://cips.cardano.org/cip/CIP-1694).

## 8. Son yıllarda Web3'e özgü değişimler ve Cardano'nun durumu :id=_8-web3-native-shifts-of-the-last-few-years-and-where-cardano-stands

### Passkey'ler ve kurtarma ifadesiz başlangıç · Gelişmekte, hızla benimseniyor :id=passkeys-and-seedless-onboarding-·-emerging-adopting-fast

**Nedir:** ilk gün 24 sözcük yazmak yerine, kilidi açmak ya da imzalamak için WebAuthn standardı üzerinden cihazın kendi biyometrisini ya da PIN'ini (Face ID, parmak izi, Windows Hello) kullanmak.

**Web3'ün buna neden ihtiyacı var:** başlangıçtaki en büyük uçurumu, kurtarma ifadesi kaygısını kaldırır; passkey'ler sitenin alan adına bağlı oldukları için oltalamaya da direnir.

**Cardano'da:** bugün passkey'ler çoğunlukla cihazda tutulan bir anahtarı korur ya da gömülü bir cüzdanı açar. Bir passkey imzasını doğrudan akıllı sözleşmede doğrulamak, ilgili eğrinin (P-256) zincirde bulunmasını gerektirir; bu yüzden tasarımı buna dayandırmadan önce Plutus yerleşiklerinin güncel durumunu kontrol edin.

**Okuma:** W3C, [*Web Authentication Level 3*](https://www.w3.org/TR/webauthn-3/); FIDO Alliance'ın passkey rehberi.

### Hesap soyutlama ve programlanabilir cüzdanlar · EVM zincirlerinde yerleşik, Cardano'da farklı :id=account-abstraction-and-programmable-wallets-·-established-on-evm-chains-different-on-cardano

**Nedir:** tek bir anahtarın yerine kuralları programlanabilen bir cüzdan koymak: oturum anahtarları, harcama sınırları, sosyal kurtarma, toplu eylemler.

**Web3'ün buna neden ihtiyacı var:** insanlar her hamleyi imzalamadan oyun oynayabilir ya da tek bir arıza noktası olmadan hesabını kurtarabilir.

**Cardano'da:** soyutlanacak bir hesap modeli yoktur, bu yüzden aynı fikirler farklı kurulur. Yerel betikler çoklu imza ve zaman kilidi sağlar, Plutus ve Aiken doğrulayıcıları harcama kurallarını uygulayabilir, [CIP-103](https://cips.cardano.org/cip/CIP-0103) (toplu imza) ve [CIP-106](https://cips.cardano.org/cip/CIP-0106) (çoklu imza) gibi cüzdan köprüsü CIP'leri de uygulamaların bir cüzdandan isteyebileceklerini genişletir. Ücretlerin ADA dışındaki token'larla ödenmesini sağlayacak "Babel fees" önerildi, ama yayında değil.

**Okuma:** EVM tarafı için Ethereum'un ERC-4337 belirtimi; yukarıdaki Cardano CIP'leri.

### Niyetler (intents) ve zincir soyutlama · Gelişmekte, abartı riski :id=intents-and-chain-abstraction-·-emerging-hype-risk

**Nedir:** kullanıcı istediği sonucu söyler ("100 token'ı ADA ile takas et", "bu masaya katıl"); yönlendirmeyi, köprülemeyi ve hangi UTxO'ların kullanılacağını başka yazılımlar halleder.

**Web3'ün buna neden ihtiyacı var:** çok adımlı tesisatı, katmanlar arası geçişleri ve birçok kişi aynı UTxO'yu harcamaya çalıştığında oluşan çekişmeyi gizler.

**Cardano'da:** eUTxO modeli işlemleri zaten çıktılarıyla tanımlar ve birçok Cardano DEX'i uzun süredir emir "toplayıcıları" (batcher) kullanır: kullanıcı emir verir, toplayıcı yerine getirir. Hydra da aynı anlayışla hızlı etkileşimleri ana zincirin dışına taşır.

!> "Zincir soyutlama" merkezî çözücüleri, emanet ya da köprü risklerini gizleyebilir. Adımları soyutlamak sorun değil. Fonları kimin tuttuğunu gizlemek ise kabul edilemez; arayüz bunu yine de açıklamalıdır.

**Okuma:** Paradigm, [*Intent-Based Architectures and Their Risks*](https://www.paradigm.xyz/2023/06/intents).

## 9. Yapay zekâ çağında tasarım :id=_9-design-in-the-ai-era

### Yapay zekâ destekli araştırma ve prototipleme · Yerleşik uygulama :id=ai-assisted-research-and-prototyping-·-established-practice

**Nedir:** görüşmeleri özetlemek, ilkelere dayalı bir incelemenin bulgularını gruplamak, arayüz metinlerini zorlu biçimde sınamak ve saatler içinde çalışan prototipler yapmak için dil modellerini kullanmak.

**Web3'ün buna neden ihtiyacı var:** küçük bir ekip, başarısız işlem ekranının ya da cüzdan eşleştirme akışının üç sürümünü tek bir öğleden sonrada karşılaştırabilir.

**Örnek:** canlı bir görüşmede yapay zekâ destekli bir aramayla başlayan, sonra insanlarca kontrol edilip düzeltilen ve yeniden yazılan bu makale.

**Okuma:** Nielsen Norman Group'un UX çalışmasında yapay zekâ üzerine makaleleri.

### Üretken arayüz · Gelişmekte, abartı riski :id=generative-ui-·-emerging-hype-risk

**Nedir:** sabit ekranlar yerine, yapay zekânın kullanıcının hedefi için anında kurduğu arayüzler.

**Web3'ün buna neden ihtiyacı var:** bir kullanıcı "birikimimi 2030'dan itibaren çocuklarım arasında 60/40 böl" yazıp ona özel bir onay kartı alabilir. Bu yalnızca katı kurallar yapay zekânın bir adres ya da sayı uydurmasını engellerse işler.

**Örnek:** asistan kuralı yalın dille taslak hâline getirir. Tam olarak neyin imzalanacağını ise yapay zekâ değil, sabit ve test edilmiş bir ekran gösterir.

**Okuma:** Jakob Nielsen, [*AI: First New UI Paradigm in 60 Years*](https://www.nngroup.com/articles/ai-paradigm/); Amelia Wattenberger, *Why Chatbots Are Not the Future*.

### Hâlâ insan gerektirenler · Yerleşik :id=what-still-needs-a-human-·-established

Güveni ayarlamak, etik sınırlar koymak, geri alınamaz kayıpların sorumluluğunu üstlenmek ve savunmasız kullanıcılarla empati kurmak. Yapay zekâ ikna edici bir imza ekranı üretebilir, ama biri birikimini kaybettiğinde hesap veremez; saldırganlar da aynı araçlarla ikna edici oltalama sayfaları yapar. Değer taşıyan ya da saklamayı değiştiren hiçbir şey yalnızca üretilmiş arayüze dayanmamalıdır: belirlenimci kontroller, bilinçli sürtünme ve gerçek insanlarla test gerekir.

## Bundan sonra nereye :id=where-we-go-next

Yukarıdakilerin tümü içinde, şu an Cardano'da geliştirenlere en çok karşılığı veren üç yön:

1. **eUTxO ve Hydra için içerik tasarımı ve zihinsel modeller** (2. ve 4. bölümler). Cardano uygulamalarının çoğu aynı şeyde tökezler: defter gerçekliğini (UTxO'lar, asgari ADA, teminat, bir Hydra head'in yaşam döngüsü) insanların zaten anladığı bir dile çevirmek. Sözleşme değişikliği gerektirmez ve her ekranı iyileştirir.
2. **Birkaç kişili ya da uzun süreli akışlar için hizmet planları** (1. bölüm). En zor sorunların çoğu ekranların arasında olur: günler ya da yıllar boyunca, cüzdanla uygulama arasında, zincirle gerçek dünya arasında. Hizmet planı bu arıza noktalarını ürüne yerleşmeden önce gösterir.
3. **Güvenlik UX'i ve kurtarma ifadesiz başlangıç** (5. ve 8. bölümler). Okunabilir işlem önizlemeleri ve passkey tabanlı başlangıç, kendi saklamanın asla 24 sözcük yazmayacak insanlara ulaşma yoludur.

Bunlar, gelecek [görüşmelerimizin](join-calls.md) ve makalelerimizin adayları. Cardano üzerinde geliştiriyorsanız ve bugün bunlardan biri sizin sorununuzsa [gelip bize anlatın](https://45b.io/#links).

?> **Sırada:** [Ürünler ve uygulamalar](products-vs-apps.md), ilk hibe harcandıktan sonra bir ürünü ayakta tutan şey.
