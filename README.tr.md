# unsigned-ideas (tur sistemi)

**Birkaç yapay zekâ modeliyle yaratıcı fikirleri üretmenin, adil biçimde puanlamanın ve iyileştirmenin bir yöntemi.**

Tek bir modelden fikir istersen o modelin zevkini alırsın. Kendi fikirlerini puanlamasını istersen onları beğenir. Bu repo bunun sınanmış bir çaresi: fikirler farklı model ailelerinden bağımsız ajanlardan gelir, hakemler **kör** puanlar, hiçbir hakem **kendi ailesinin işini puanlamaz**, puanlar **dengelenir** (sert hakemle cömert hakem eşit sayılır). Her son kararı bir insan, projenin sahibi verir.

Görsel ağırlıklı bir mobil oyun tasarlanırken (yeni mekanikler ve figürler) kuruldu, ama içinde oyuna özel bir şey yok.

English: [README.md](README.md)

## İçinde ne var

| Dosya | Ne |
|---|---|
| [YONTEM.md](YONTEM.md) | Yöntemin tamamı: roller, turlar, görev metni kuralları, hakemlik, iyileştirme döngüsü, melezler, tur sonu değerlendirme |
| [METHOD.md](METHOD.md) | Aynısı, İngilizce |
| [scripts/blind.py](scripts/blind.py) | Adayları karıştırır, isimsiz kimlik verir, hakemleri aile kuralına göre dağıtır, her hakeme ayrı klasör ve ayrı bir anahtar dosyası yazar |
| [scripts/combine.py](scripts/combine.py) | Hakem cevaplarını okur, her hakemin puanını dengeler, sıralar, ortanca eşiği koyar, eşik ihlallerini ve hakemlerin birbiriyle uyumunu raporlar |
| [templates/](templates/) | Görev metni şablonları: fikir görevi, hakem görevi, kartları eşitleme |
| [examples/](examples/) | Çalıştırılabilir küçük bir örnek |

## Bir dakikada temel fikirler

1. **Görev metninde yalnız kural ve hedef olur, örnek fikir olmaz.** Ajanlar örnekleri kopyalar. Önceki kazananları örnek veren bir görev metni, 36 fikrin çoğunu birbirine benzetti. Göndermeden önce başka bir model metni yönlendirmeye karşı okur.
2. **Her fikir ajanına farklı bir çerçeve** ("kullanıcı ne hissetsin?", "bu dünyanın fiziği ne?") ve sonra çeşitlilik ölçümü.
3. **Geçti/kaldı eşikleri puandan ayrıdır.** Eşik yalnız açık ihlali eler; kalite puanla ölçülür.
4. **Puanlamadan önce kartlar eşitlenir.** Hiçbirini yazmamış bir model hepsini aynı biçime ve uzunluğa getirir; hakem kaynağı tahmin edemez, uzun kartı ödüllendiremez.
5. **Aileler arası kör panel.** Hiçbir hakem kendi işini, (temiz bir hakem dışında) kendi ailesinin işini puanlamaz. Kontrol soruları okumayan hakemi yakalar.
6. **Önce dengele, sonra sırala.** Ham sıralamalar da gösterilir; küçük turlarda dengeleme zayıftır.
7. **İyileştir, yeniden yarıştır.** Düzeltilen aday eski hâlini kör kıyasta geçmeli. Melez (A'nın mekaniği + B'nin figürü) ebeveynlerini geçmeli.
8. **Sahip karar verir.** Hakemler zayıfı eler, sahibi taklit etmez. Zevk ilkeleri herkese gider; sahibin geçmiş tepkileri yalnız yapım ajanlarına, bağlamıyla gider, hakemlere gitmez.
9. **Sistem de iyileşir.** Her tur sonunda: hangi hakem saptı, hangi ölçüt ayırt etmedi, sahip hakemlerden nerede ayrıldı.

## Dene

Python 3.8+, yalnız standart kütüphane. Komutlar için [README.md](README.md#try-it) içindeki "Try it" bölümüne bak.

## Kullandığımız modeller

Yöntem her modelle çalışır. Bizim kullandığımız dağılım şuydu (Aralık 2026). Kendi modellerini koyabilirsin; önemli olan, hakemlerin birden fazla model ailesinden gelmesi.

| Model | Görevi | Efor |
|---|---|---|
| Claude Opus 5.5 (yönetici oturum) | Görev metinlerini yazar, turu yürütür, parçaları bütünleştirir, son sonucu kendisi denetler | — |
| Claude Fable | En zor tasarım işi: derin düşünme isteyen fikir kartları | high |
| Claude Opus | Fikirlerin çoğu, taslakların yapımı, bütün adaylara bakan temiz hakem | high |
| GPT-6.2 Astra | Fikirler, kod incelemesi, risk işaretleri, görev metinlerinin yönlendirme denetimi, hakemlik | medium–high |
| Gemini 4 Neon | Fikirler, görsel eleştiri (taslak videoları saniyede yaklaşık bir kare olarak, sesiyle izliyor), hakemlik | high |
| Claude Sonnet | Bütün kartları aynı uzunluğa ve biçime getirmek, çeviri | low–medium |

**Hakem paneli:** Temiz bir Claude hakemi bütün adayları puanlar. Astra GPT'nin, Neon Gemini'nin ürettiği adayları puanlamaz. Hiçbir ajan kendi yaptığını puanlamaz, yönetici de kendi fikirlerini puanlamaz.

## Lisans

MIT. Bkz. [LICENSE](LICENSE). Kullan, değiştir, öğrendiklerini paylaş.
