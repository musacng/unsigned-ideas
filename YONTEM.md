# Tur sistemi

Birkaç yapay zeka modelinin birlikte çalışarak yeni yaratıcı fikirler bulma, yapma ve seçme yöntemi: farklı model ailelerinden fikir ajanları, kör ve aileler arası hakemler ve her son kararı veren tek bir insan sahip.

Küçük, görsel ağırlıklı bir mobil oyun için geliştirildi. Görev, yeni mekanikler ve görsel figürler bulmaktı. Yöntemde oyuna bağlı hiçbir şey yok. Birbirinden bağımsız çok fikir, onları karşılaştırmanın adil bir yolu ve iyi olanları daha da iyi yapan bir döngü isteyen her projede işe yarar (görsel tasarım, ürün özellikleri, yazı, arayüz, ses).

English: [METHOD.md](METHOD.md).

---

## 0. Roller

- **Sahip:** insan. Görünüşü ve havayı, zevki, her son seçimi ve kullanıcıyı koruyan her kuralı (güvenlik, erişilebilirlik, çocuklar, gizlilik) o belirler. Hiçbir model bu kuralları kendi başına gevşetemez.
- **Yönetici:** ana yapay zeka oturumu. Görev metinlerini yazar, turu yürütür, parçaları birleştirir ve son sonucu kendisi doğrular.
- **Fikir ajanları:** birbirinden bağımsız ajanlar. Mümkünse birden fazla model ailesinden olur, her birinin kendi bakış çerçevesi vardır.
- **Yapım ajanları:** seçilen fikirleri taslağa çeviren ajanlar.
- **Hakemler:** birkaç model ailesinden oluşan kör bir kurul.
- **Betikler:** adayları karıştırır, cevap anahtarını tutar, puanları dengeler, otomatik kontrolleri yapar.

## 1. Ne arıyorsunuz

Projenin **tek cümlesini** yazın: kullanıcı ne yapıyor ve bu neden önemli. Her fikir bu cümleye bağlanmalı.

Sonra sahibin daha önce neyi neden reddettiğini yazın. Mümkünse sahibin kendi sözleriyle. İlk projede sahip, üretilmiş görüntüleri beğenmemişti. Figür tek parça hâlinde kayıyordu, kullanıcının kendi hareketlerinden doğmuyordu ve oyunun bir parçası değil, bir resim gibi duruyordu. Bu, yasaklı kelime listesine dönüşmedi, tasarım ilkelerine dönüştü: figürler kullanıcının kendi hareketlerinden kurulur ve parçalarıyla canlanır.

Henüz karar vermediğiniz soruları açık bırakın. Onlara baştan karar vermek fikirleri daraltır. İlk projede tam bu nedenle iki "karar turu" kaldırıldı. Her fikir kendi cevabını önerir, karar bütünleştirmede verilir.

## 2. Eşikler: geçti/kaldı kuralları

Eşikler puan değildir. Bir eşik yalnızca **açık** bir ihlali eler. Bir şeyin ne kadar iyi olduğunu puan ölçer. Hiçbir model bir eşiği kendi başına gevşetemez.

Eşikleri ikiye ayırın:
- **Keşif eşikleri** ilk fikirden itibaren geçerlidir: ortak malzeme veya üslup, "her seferde tek güçlü an" (dağınıklık yok), hedef kitleye uygunluk (örneğin çocuklara uygun), tek cümleye bağlılık, bilinen mevcut eserlere benzememe.
- **Üretim eşikleri** fikirlerde değil, taslaklarda ve son çıktıda denetlenir: saniyedeki parlama sayısı, ses yüksekliği veya perde aralığı, kamera hızı gibi ölçülebilir sınırlar ve Hareketi Azalt gibi erişilebilirlik ayarları. Bunlara sayısal tanım verin ve sayılar için sahibin onayını alın.

## 3. Tur çeşitleri ve sırası

| | Yapı taşı turu | Aday turu | Bütünleştirme turu |
|---|---|---|---|
| Amaç | Yapı taşlarını bulmak (mekanikler, araçlar, teknikler) | Bu taşlardan yapılmış şeyler bulmak | Seçilenleri projeye ve birbirine oturtmak |
| Çıktı | Yapı taşı kartları ve eşleştirme tablosu | Kaba çizimli fikir kartları | Yerleştirilmiş, uyarlanmış parçalar |
| Ön eleme | Evet, risk işaretleriyle | Evet, risk işaretleriyle | Hayır |
| İlk kim bakar | Sahip ve hakemler | Hakemler eler, sonra sahip (elenenleri de görür) | Sahip |
| Son | Seçilen yapı taşları | Seçilen adaylar | Neyin nerede yayımlanacağı planı |

Önce projede **neler var** diye bir döküm çıkarın ki ajanlar aynı şeyleri yeniden bulmasın. Bu döküm görev metinlerine "zaten var" diye girer, hiçbir zaman örnek olarak girmez.

**Küçük başlayın.** İlk projedeki ilk tur 12 yapı taşı kartı ve en fazla 6 taslaktı. Sonra yaklaşık 18 aday fikir ve en fazla 6 yapımdı. Sistem işliyorsa büyüyün. Sahibin seçtiği bir elenmiş aday üst sınıra sayılmaz. Sahip hiçbirini beğenmezse tur sonu değerlendirmeyi yapın (bölüm 12), görev metnini değiştirin ve yeniden keşfedin.

Sıra: hazırlık (ortak araçlar, veri biçimleri, ölçülmüş sınırlar) → yapı taşı turu → gerekirse araçları genişletme → erken bir gerçek ortam testi → aday turu (dosyalar çakışmıyorsa testle aynı anda yürüyebilir) → bütünleştirme turu → tam gerçek ortam testi.

**Hazırlık çıkış kontrolü:** ilk turdan önce ortak çizim/yapım aracı, mevcut birkaç özelliği yalnızca veriden çizebilmeli. Çizemiyorsa yapım ajanları her aday için kod yazar. Bunu not edin.

## 4. Her turun iskeleti

1. **Soru ve hedef.** Bu tur neye karar verecek, ne zaman bitmiş sayılır? Sahibe tahmini süreyi ve maliyeti söyleyin, sahip onaylar.
2. **Ortak görev metni.** Bu belgeden türetilir: hedef, keşif eşikleri, zevk ilkeleri (bölüm 9a), kart alanları, "yapılmaması gerekenler" dersleri, zaten var olanların listesi. Yapım ajanları ayrıca üretim eşiklerini ve geçmiş tepkileri (9b) alır.
3. **Keşif.**
   - Her biri farklı bir çerçeveyle çalışan bağımsız ajanlar (bölüm 5).
   - Yalnızca keşif eşikleri geçerlidir. Henüz yapılabilirlik, belirli bir içeriğe uyum veya mevcut yerleşim istenmez. Bir fikir daha büyük bir değişiklik önerebilir, yalnız bunu söylemesi gerekir.
   - Her ajan gereğinden fazla üretir ve en iyisini gerekçeleriyle seçer.
   - Ön elemeden önce birbirine çok benzeyenleri birleştirin.
4. **Ön eleme.** Hakemler kartlara ve otomatik çizilen kaba çizimlere bakar (bölüm 8).
   - Üretime en fazla turun üst sınırı kadar aday geçer, o da yalnızca eşiğin üstündekiler (dengelenmiş puanların ortancasının kesinlikle üstünde olan ve hiçbir eşikten kalmamış adaylar). Küçük turlarda önce üst sınır devreye girer.
   - Her kart **risk işaretleri** alır (kullanım riski, uyum riski, daha büyük değişiklik gerekir). Bunlar bilgidir, elemek için gerekçe değildir.
   - Sahip elenen kartları aynı sayfada görür ve bilerek birini seçebilir.
5. **Üretim.** Taslaklar ortak araçla, projenin kendi üslubunda yapılır. Üretim eşikleri ve otomatik kontroller geçerlidir (bölüm 7).
6. **İnceleme.** Taslaklar yan yana konur, hakemler kör puanlar. Sahip yalnızca kısa listeye bakar.
7. **İyileştirme ve birleştirme.** İyileştirilmiş veya melez adaylar yarışa yeniden girer (bölüm 11).
8. **Karar ve kayıt.** Sahip seçer. Kararlar ve dersler bu belgeye ve görev metinlerine yazılır. Kısa bir tur sonu değerlendirmeyle bitirin (bölüm 12).

## 5. Görev metni kuralları (yönlendirmeye karşı)

Ajanlar görev metnindeki örneklere, sözcüklere ve seçeneklerin sırasına yapışır. İlk projede, önceki kazananları anan bir görev metni ("yarı saydam perdeler, ince iplikler") bir tur doğurdu. 36 fikrin çoğu perdeli, koza gibi, tek parçalı nesnelerdi.

1. **Görev metninde yalnızca kurallar ve hedefler olur, hiçbir zaman örnek fikir olmaz.** Notlarınızdaki örnekler (malzeme adları, örnek nesneler, örnek mekanikler, geçmiş tepkiler) fikir ajanlarına gitmez. Projeyle ilgili olgular örnek değildir: var olan ve daha önce seçilmiş özellikler "var" veya "seçildi" diye girer. Geçmiş dersler yalnızca "kaçınılacaklar" olarak girer.
2. **Görev metnini göndermeden önce başka bir model okur:** "Bu metin sonuçları hangi yöne itiyor? Yönlendiren sözcükler veya örnekler var mı?"
3. **Her ajana farklı çerçeve:** "Kullanıcı ne hissetmeli?", "İçeriğin hangi öğesi?", "Bu dünyanın fiziği nedir?", "Kamera bir enstrüman olsaydı?"
4. **Çeşitliliği ölçün.** Fikirleri kümeleyin. Yarısı tek bir motifte toplanıyorsa sahibe söyleyin ve sonraki görev metnini düzeltin.
5. **Görev metinleri büyük turlardan önce sahibe açıktır.** Zevk kuralları mümkünse sahibin kendi sözleriyle yazılır.
6. **Deney disiplini.** Mümkünse her turda görev metninde tek şeyi değiştirin. Sonuçlar kaydığında nedenini bulabilmek için her değişikliği kaydedin.
7. **Yöneticinin kendi fikirleri** görev metnine hiçbir zaman girmez. Ayrı bir kaynak olarak kör girerler. Çıkar çatışmasına karşı:
   - başka bir model *tüm* kartları aynı uzunluk ve biçimde yeniden yazar (bkz. `templates/equalize-prompt.md`);
   - bir betik cevap anahtarını üretir (`scripts/blind.py`);
   - başka bir model yöneticinin kendi adaylarının kusurlarını teşhis eder.
8. **Modeller için tek dil.** Tüm istemler ve ajan çıktıları tek dilde olur (İngilizce en iyi çalıştı). Sahibin gördüğü her şey sahibin dilinde olur. Proje terimlerinin her turda aynı şekilde çevrilmesi için bir sözlük tutun. Sahibin sözlerini sadık biçimde çevirin, anlam inceyse aslını parantez içinde bırakın. Eski görev metinleri çevrilmez, çünkü gönderilenin kaydıdırlar. Dil değiştirmek de başlı başına bir deney değişikliğidir (kural 6).

## 6. Kart biçimleri

**Yapı taşı kartı** (örneğin bir mekanik)
- İçerikte neye karşılık geldiği (örneğin müzikte).
- Hareket: tek elle yapılır mı, ilk bakışta anlaşılır mı?
- Ne yarattığı.
- Neye bağlandığı (fikrin kendi önerisi).
- Nereye ait olduğu: var olan bir an ya da yeni bir bölüm. İkisi de meşrudur.
- İsteğe bağlı boyutlar, en fazla iki (aşağıda), ve her birinin ne kattığı.
- **Üç hızlı çizim:** yapabileceği üç şey. Bu, gücünü sınar: yalnızca tek güzel şey yapabiliyorsa zayıftır.
- Gerektirdiği daha büyük değişiklik, açıkça söylenmiş.
- Riski.

**Aday kartı**
- Nereye ait olduğu.
- Kullanıcının hareketi ve hangi hareketin hangi parçayı yarattığı.
- Hangi yapı taşı öncü, hangileri destek.
- Yerleşim (fikrin kendi önerisi).
- Parçalarıyla nasıl canlandığı.
- Nasıl bittiği.
- Hata yapılınca ve kusursuz bir oyunda ne olduğu (ceza yok).
- İsteğe bağlı boyutlar, en fazla iki, ve nedeni.
- Gerektirdiği daha büyük değişiklik.
- Neden bu: bütün için ne anlama geldiği.
- **Kaba çizim (zorunlu):** aracın otomatik çizebileceği basit bir veri biçiminde, projenin kendi koordinatlarında.

**Eşleştirme tablosu** (yapı taşı turu): satırlar yapı taşları, sütunlar parça türleridir (eğri, yelpaze, zar, simetri, tekrar, titreşim, açılma, nabız…). İki yönde çalışın: "bu yapı taşı hangi parçayı çiziyor?" ve "beğenilen adayları parçalarına ayırın. Yapı taşı olmayan bir parça, aranacak yeni bir yapı taşıdır."

Bileşim kuralı: her adayda bir yapı taşı öncüdür ve adayın kimliğini çizer. Önceki yapı taşları destekler. Final hepsini kullanır.

İyi bir eşleşmenin işaretleri: yapı taşı adayın kimliğini çizer. Ses ve görüntü aynı şeyi söyler. Dünyasına ve anına oturur. Hareketi doğru yapan kullanıcı, ödül olarak güzelliği görür.

### İsteğe bağlı boyutlar (alet çantası)

Kamera, dokunsal geri bildirim, zaman, ses katmanı, ışık ve karanlık, dünyanın nesneleri. Bir kart **en fazla iki** tanesini seçer ve nedenini söyler. Hiçbirini seçmemek de olur. Hakemler kullanılan boyut sayısını hiçbir zaman ödüllendirmez, kullanılmayanı da cezalandırmaz. Bu boyutlar için örnek fikirler görev metinlerine girmez. Her boyutun kendi sınırları ve kendi değerlendiricisi vardır (örneğin dokunsal geri bildirim cihaz olmadan değerlendirilemez: "doğrulanmadı" diye işaretleyin).

### Parametre kapsamı

Her parametre tek bir fikre ait değildir:

| Kapsam | Örnekler | Nerede karara bağlanır |
|---|---|---|
| **Fikre özgü** | yapı taşı, biçim, animasyon, yerleşim, isteğe bağlı boyutlar | Keşifte önerilir, birleştirirken değiştirilebilir (bölüm 11) |
| **Yere özgü** | hangi içerik, yolculukta nerede, sahne | Bütünleştirme (bölüm 10) |
| **Genel** | malzeme ailesi, renk, yazı tipi, zamanlama kuralları | Tüm proje için bir kez, sahip tarafından |

Bir fikir genel bir parametrede değişiklik önerebilir. Bunu söyler, karar tüm proje için sahip tarafından verilir.

## 7. Üretim ve otomatik kontroller

- **Projenin şu anki hâli onaylı temeldir.** Yeni fikirler onun üzerine kurulur, onun yerine geçmez.
- **Tek ortak araç ve tek zaman çizelgesi.** Senaryo verisi her olayı bir kez yazar. Görüntü ve ses aynı listeden üretilir, böylece birbirinden kayamaz.
- **Taslak sesler ve yeni öğeler** taslak diye işaretlenir ve yayımlanmadan önce sahibin onayına gider.
- **Otomatik kontroller (betikler):** parlama sınırları, kadrajdan çıkan nesneler, yaratan hareketten önce görünen parçalar, öğe sayıları (dağınıklık), ses aralığı ve zamanlaması, kamera hızı ve sıçramaları (büyük hareket sayısı yalnızca uyarıdır), kullanılabilirlik (yalnızca rapor).
- **Üretken araçlardan gelen referans görüntü veya videolar** yapıma yol gösterebilir, ama yalnızca kılavuzdur: ürüne asla girmez ve **hakemlere asla gösterilmez**. Yalnızca ön elemeden sonra, üretime giden adaylar için kullanın.
- **Kilit an şeritleri:** her videodan, videonun kendi parlaklık eğrisine bakarak altı kare seçin (önce, hareket, doğuşun ortası, tam hâl, sonra, son). Video izleyemeyen hakemler şeride bakarak değerlendirir.
- **Eşzamanlılık:** paralel çizimleri sınırlayın. Aynı anda tek simülatör/derleme.

## 8. İnceleme ve hakemlik

- **Aileler arası kurul.** İlk projede üç aile vardı. Yöneticinin ailesinden yeni bir hakem her adaya baktı. Diğer iki ailenin hakemleri **kendi ailelerinin yaptığı adayları asla puanlamadı**. Hiçbir ajan kendi yaptığı adayı puanlamaz, yönetici de kendi adaylarını puanlamaz. Bu atamaları `scripts/blind.py` kurar.
- **Dengeleme.** Her hakemin puanları o hakemin kendi ortalamasına ve yayılımına göre ölçeklenir (z-puanı). Sıralama ve eşik dengelenmiş puanlarla yapılır. Her hakemin ham sıralamasını da gösterin, çünkü hakem başına aday azken dengeleme zayıftır. Bunu `scripts/combine.py` yapar.
- **Kör.** Adaylar adsızdır ve sabit bir tohumla karıştırılır.
- **Hakemlerin gördüğü:** kilit an şeridi ve aynı uzunluk ve biçime getirilmiş kart metni. Saniyede yaklaşık bir kare ile video izleyebilen hakem videoyu da alır. İnce hareket ve tam eşzamanlılık otomatik kontrollere ve sahibe bırakılır.
- **Kontrol soruları.** Her hakem, rastgele seçilen üç adayda gördüğünü anlatır. Yanlışsa o hakemi yeniden çalıştırın. İki kez yanlışsa sahibe söyleyin ve o hakemin puanlarını çıkarın.
- **Parça notları.** Her aday için iki kısa satır: "en güçlü parça" ve "en zayıf parça". Bunlar birleştirmeyi besler (bölüm 11).
- **Ağırlıklı ölçütler** (adaylar için kullanılan örnek, toplam 100):
  - **Fikir** (40): bütündeki anlamı, dünyaya aitliği, ilk bakışta anlaşılırlık, özgünlük.
  - **Yapı taşından doğma** (20, çift ağırlık): kullanıcının kendi hareketlerinden mi yapılmış? Yapı taşı temel parçasını çiziyor mu?
  - **Uygulama** (40): malzeme, zarafet (tek güçlü an), biçim, canlılık. Ön elemede (yalnızca kartlar) uygulama puanlanmaz.
  - Yapı taşı kartları beş ölçüt kullandı, her biri 1–10: içeriğe bağ, okunabilirlik, çizim gücü (üç çizimden kaçı güzel), tek cümleye bağ, özgünlük. Kullanılabilirlik ve yapılabilirlik puan değil, risk işaretidir.
- **Risk işaretleri puan değildir** ve puanı asla düşürmez.
- **Ölçek ve çıpalar.** Hakemler 1–10 aralığının tamamını kullanır, ortalama zorlanmaz. Turlar arasında ölçek kaymasın diye her tura aynı 3–4 çıpa adayı koyun.
- **Eski ve yeni için ikili karşılaştırma.** Eski-yeni ve melez-ebeveyn karşılaştırmalarında puan vermek yerine "hangisi daha iyi?" diye sorun.
- **Hakemler yalnızca zevk ilkelerini (9a) alır**, sahibin geçmiş tepkilerini (9b) asla almaz.

İlk projenin ölçtükleri (küçük örnekler, ipucu olarak okuyun): 44 videoda üç hakem ailesi birbiriyle uygulamada yaklaşık 0,72–0,81, fikirde 0,64–0,68 uyum gösterdi (bu, hakemlerin *kendi aralarındaki* uyumdur, sahiple değil). Bir kontrol, bir hakemin kendi ailesini yaklaşık 0,2 standart sapma yüksek puanladığını düşündürdü (yalnızca 3 aday). Saniyede bir kare gören hakem sırayı, yönü ve büyümeyi doğru yakaladı, ama saniyenin altındaki olayları kaçırdı.

## 9. Sahibin zevki

İki katman. Listeyi bilerek kısa tutun: güçlü bir çıpadır ve uzadıkça yeni fikirleri daraltır. Hakemlerin işi sahibi taklit etmek değil, zayıfı elemektir. Son söz sahibindir.

### 9a. İlkeler (herkese gider: fikir ajanları, yapım ajanları, hakemler)

Sahibin kendi sözleriyle üç ila beş satır. Örneğin: zarif ve premium; her şey aynı malzemeden; her seferde tek güçlü an; ipuçları ince kalır; önce güzellik: acele etme, yakından bak, çirkin duranı düzelt.

### 9b. Bağlamıyla geçmiş tepkiler (yalnızca yapım ajanlarına ve düzeltenlere gider, hakemlere asla; yasak değildir)

Bir tablo: tarih, neyle ilgiliydi, sahibin sözleri, nedeni. Her biri bir anda, belirli bir şey hakkında söylenmiştir. Ajanlara "bu şu bağlamda denendi, şu oldu" diye verin. Sahip neden söylemediyse bunu yazın, **neden asla uydurmayın**. İlgili olduğunda sahibe yeniden sorun. Bir tepkinin sessizce kalıcı bir kurala dönüşmesine asla izin vermeyin.

## 10. Bütünleştirme turu

Aday turundan sonra seçilen yapı taşları ve adaylar projeye ve birbirlerine oturtulur. Keşif sırasında ertelenen her soru burada cevaplanır:
- **Eşleştirme:** hangi aday hangi içerikle ve hangi yerle gider, her yapı taşı nerede öğretilir. Yere özgü parametreler burada belirlenir ve başka yerlerde de denenebilir.
- **Yerleşim ve bağlanma:** her adayın yerleşimi ve bağlanma noktası ne olacak.
- **İçeriğe uydurma:** adayı içeriğe göre ayarlamak (sayılar, zamanlamalar) veya sahibin izniyle içeriği ayarlamak.
- **Kullanılabilirlik kontrolü ve uyarlama**, elemek için değil uyarlamak için: erişim ve aralık, arayüzle çakışmalar, hız. Uyarlama yolları: ölçeklemek, sayıları değiştirmek, başka bir içerik seçmek, sahneyi değiştirmek.
- **Büyük değişiklikler sahibin kararıdır.**
- **Taşıma kontrolü:** taslaklar üründen farklı bir araçta yapıldıysa ürün sürümünü kare kare karşılaştırın ve en zayıf hedef cihazda performansı ölçün.

## 11. İyileştirme döngüsü

1. **Puanlar gelince her adayı ayırın:**

   | Durum | Eylem |
   |---|---|
   | Güçlü fikir, zayıf yapım | Yapımı iyileştirin, fikri koruyun. En değerli grup. |
   | Zayıf fikir, iyi yapım | Bütüne bağlanabiliyorsa tek bir fikir düzeltmesi, değilse eleyin. |
   | İkisi de zayıf | Eleyin, dersi kaydedin. |
   | Eşikte kaldı | Zorunlu düzeltme. Geçemezse eleyin. |
   | Öndekiler | Bir cila turu. |

   Sahibin "iyi ama bir şey eksik" dediği her şey puanı ne olursa olsun döngüye girer.
2. **Teşhis:** hakemlerin notları en fazla üç kusurluk somut bir listeye dönüşür. Yönetici her kusuru kareler üzerinde kendisi kontrol eder (yöneticinin kendi adaylarını başka bir model kontrol eder).
3. **Düzeltme:** yapım ajanı kaldığı yerden, bağlamını koruyarak devam eder. Önce bir iki cümleyle nasıl düzelteceğini söyler. Fikri değiştiren düzeltmeler yöneticinin onayını gerektirir. Sonra otomatik kontroller.
4. **Önce eski kendini yen:** adayın kurulu eskisini ve yenisini yan yana, kör görür. Tüm hakemler yeniyi seçerse yeni eskinin yerini alır. Oylar bölünürse eskisi kalır (sahip yeniyi seçebilir). Her düzeltmeden sonra yeniden puanlama yapılmaz. Ayakta kalan sürüm, en sonda diğerleriyle birlikte bir kez puanlanır.
5. **Sınır:** aday başına en fazla iki iyileştirme, yarışta en fazla üç sürüm.
6. **Sürüm geçmişini sayfada gösterin:** "v1 → v2 (iki hakemle ikili karşılaştırmada kazandı)".
7. **Dersleri kaydedin:** hangi düzeltme neyi çözdü.

### Parça birleştirme ve değiştirme

Adaylar ortak bir aracın verisiyse, iki adayı birleştirmek veya bir parçayı değiştirmek çoğunlukla veri düzenlemektir.

- **Parçalar:** yapı taşı, biçim ve çizim, animasyon, yerleşim, isteğe bağlı boyutlar.
- **Parça havuzu:** güçlü parçaları hakemlerin parça notlarından ve puanlardan alın.
- **Birleştirme önerisi:** örneğin A'nın yapı taşı ile B'nin biçimi. Yönetici, bir ajan veya sahip önerir. Önce kâğıt üzerinde eşleştirme kuralına göre kontrol edin.
- **Değiştirme:** güçlü parçaları koruyun, zayıf olanı başka bir adayın güçlü parçasıyla veya küçük, hedefli bir keşiften gelen yeni bir parçayla değiştirin (görev metni kuralları yine geçerli).
- **Melez yeni bir adaydır**, ebeveynleri yazılır. Üretimden ve kontrollerden geçer.
- **Ebeveynlerini yenmelidir:** kör ikili karşılaştırmada, yeni bir hakem ve iki ebeveynin hiçbirini yapmamış aileler tarafından. Aksi hâlde yarışa girmez.
- **Sayı sınırı yok, ama süzgeçler var:** kâğıt kontrolü, yapımdan önce sahibe süre/maliyet tahmini ve ebeveynlerini yenme kuralı.
- **Soy kütüğünü sayfada gösterin:** "A'nın yapı taşı + B'nin biçimi".

## 12. Tur sonu değerlendirme (sistem de gelişir)

- Hangi hakem diğerlerinden en çok ayrıldı?
- Hangi ölçüt adayları ayıramadı? (İlk projede "akıcılık" ayıramadı ve eşik oldu.)
- Sahibin seçimleri hakemlerinkinden nerede ayrıldı? Bu, hakemlerin sahibi ne kadar iyi tahmin ettiğini ölçer.
- Görev metinleri yönlendirdi mi? Çeşitlilik ölçümüne bakın.
- Ertelenen sorular bütünleştirmede ne kadar iş çıkardı? Risk işaretleri doğru muydu?
- Süreç ağır geldi mi? Sahip projeyi birlikte kurmak ister, denetim yürütmek istemez. Turlar büyüdükçe yeniden sorun.

Bulgulara göre bir sonraki turun görev metnini ve ölçütlerini ayarlayın ve bunları bu belgeye yazın.

## 13. Modeller ve efor

- **Her işi en iyi yapan modele verin**, ana modeliniz olmasa bile. Akıl yürütme eforunu iş başına seçin: işi güvenilir biçimde bitiren en düşük efor.
- İlk projeden örnek dağılım: en zor tasarım muhakemesi en güçlü (ve en pahalı) modele. Yaratıcı işlerin çoğu, yapım ve hakemlik güçlü bir genel modele. Kod incelemesi ve geometri koda iyi bir modele. Görsel ve hareket eleştirisi görüntü ve videoya gerçekten bakabilen bir modele. Biçimlendirme, çeviri ve özetler ucuz bir modele.
- Görsel eleştiri, yalnızca model görüntüleri gerçekten açtığını doğrularsa geçerlidir. Yalnızca metin okuyabildiyse cevabı tahmin sayın.
- Sahibe her ajanın hangi model ve eforla çalıştığını söyleyin. Her turdan önce dağılımı gözden geçirin. Bir model bir işte sürekli daha iyiyse o işi ona verin.

## 14. Çalışma kuralları

- **Aynı anda bir dosyada tek yazar.** Bir ajanı başlatmadan önce hangi dosyaların ona ait olduğunu yazın.
- **Ayrı klasörler.** Her fikir kaynağı ve her hakem kendi klasöründe çalışır, ötekilerin dosyalarını göremez. Anahtar, betikler ve kontrol çıktıları ajanların klasörlerinin dışında durur (örneğin `<round>-admin/`). İlk projenin ilk turunda kaynaklar ortak bir klasöre yazdı ve bir ajanın ötekilerin kartlarını okuyup okumadığı doğrulanamadı.
- **Riske göre inceleme.** Yayımlanacak kod ve son görseller bağımsız bir inceleme alır. Fikirler ve taslaklar almaz.
- **Yönetici son sonucu kendisi doğrular:** kareler, ses, fark (diff). Neyi doğrulamadığını açıkça söyler.
- **Diğer modellerin çıktısı ikinci bir görüştür**, talimat değildir. İddiaları kodda veya görüntülerde kontrol edin. Sahibe hangi görüşün hangi modelden geldiğini söyleyin. Teknik bir anlaşmazlıkta yönetici karar verir ve nedenini tek satırda söyler.
- **Görünüş ve hava sahibin kararıdır**, kullanıcıyı koruyan her kural da öyle.
- **Eşzamanlılık sınırları:** paralel ajan sayısını sınırlayın. Hız sınırı olan modellere her aşamada tek bir toplu iş verin (tüm adaylar birlikte), böylece darboğaz olmazlar.
