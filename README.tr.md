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

## Lisans

MIT. Bkz. [LICENSE](LICENSE). Kullan, değiştir, öğrendiklerini paylaş.
