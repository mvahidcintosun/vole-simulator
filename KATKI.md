# Katkı Günlüğü

Her iş için bir satır ekleyin. Commit bağlantısı: GitHub'da commit'e tıklayıp adresini kopyalayın.

| Tarih | Üye | Yapılan iş | Süre (saat) | Commit |
|---|---|---|---|---|
| 07.12.2026 | Mahmut Vahid | Depo oluşturuldu, README ve katkı günlüğü eklendi | 0.5 | |
| 08.12.2026 | Mahmut Vahid | Beklenen çıktı videosu incelendi, üç örnek program samples/ klasörüne eklendi | 0.5 | |
| 08.12.2026 | Medine | Memory list and read function | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/ba167d6d05fb58bdcbb4e028def07efc42d4819f |
| 09.12.2026 | Didem | CPU sınıfı, yazmaçlar, PC, IR ve başlangıç durumu eklendi | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/7c1ac18eee86c51e3387f3b1fe8bee4168b55103 |
| 09.12.2026 | Didem | fetch ve decode metotları eklendi, örnek komutlarla test edildi | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/eaa9f25b95ee645b7e7bf5b2b413bc9778e37f87 |
| 09.12.2026 | Mahmut Vahid | float8.py: decode (byte → işaret, üs, mantis) ve encode yazıldı, 5C ve DC ile test edildi; kâğıt üzerinde normalleştirme çalışıldı | 2 | https://github.com/mvahidcintosun/vole-simulator/commit/a23be1e51ed6cb019ee568c8872ce736f93cea4a |
| 09.12.2026 | Medine | Bellek: write eklendi; Yükleyici: dosya okuma ve açıklama/boş satır atlama eklendi | 1.5 | https://github.com/mvahidcintosun/vole-simulator/commit/57628b61c74ebaf2910d64640bcb2c0180444394 |
| 10.12.2026 | Mahmut Vahid | float8.py: add fonksiyonu başlatıldı; sıfır kontrolü, üs hizalama, işarete göre toplama/çıkarma yazıldı ve örneklerle (70+4B, 4C+C8, 48+C8) test edildi | 2 | https://github.com/mvahidcintosun/vole-simulator/commit/32f49347e4c2d73241d8b43bbc69370fd5e41287 |
| 10.12.2026 | Mahmut Vahid | float8.py: add tamamlandı; normalleştirme (taşmada sağa kaydırma, sol bit 0 iken sola kaydırma) eklendi, import sırasında çöken deneme satırları kaldırıldı | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/18b1c68df2547d69781932a792f1cdd44b68baa8 |
| 10.12.2026 | Didem | execute metodu eklendi: 4 (MOVE), 7 (OR), 8 (AND), 9 (XOR), C (HALT) ve 0 (geçersiz komut) test edildi | 1.5 | https://github.com/mvahidcintosun/vole-simulator/commit/64c581f231f2fb660fb69678df84b14d04a15592 |
| 10.12.2026 | Medine | Yükleyici: satır adres ve değere ayrıldı, 2 ve 4 haneli değerler belleğe yazıldı, açıklama ve boş satırlar atlandı, `:` olmayan satırlar numarasıyla listelendi | 2.0 | https://github.com/mvahidcintosun/vole-simulator/commit/a8ca9e4da4594a9b436cbe5d5f9f1d236bc1bdb4 |
| 11.12.2026 | Didem | 5 (ikiye tümleyen ADD ve taşma), 6 (float8.add ve taşma), A (ROTATE), B (JUMP) ve 1000 adım sınırlı step/run döngüsü eklendi, test edildi | 2 | https://github.com/mvahidcintosun/vole-simulator/commit/868417699c400af81ee0d419f014ab65ed4a441e |
| 12.12.2026 | Medine | Yükleyici: adres ve değer uzunluğu, onaltılık karakter ve FF adresi kontrolleri eklendi | 1.5 | https://github.com/mvahidcintosun/vole-simulator/commit/960f0f9e1560b211e8411fd6cdcb09587c8dd2ba |
| 12.12.2026 | Didem | disassemble (16 işlem kodu) ve videodaki biçime uygun --trace satırları eklendi, test edildi | 1.5 | https://github.com/mvahidcintosun/vole-simulator/commit/072d7464c2f6acb23e7e7b4d26c90dbbc4518d26 |
| 12.12.2026 | Medine | Komutlar: 1, 2, 3, D, E ve F (4 çıktı modu) eklendi; yükleyici hata listesini döndürüyor | 1.5 | https://github.com/mvahidcintosun/vole-simulator/commit/b9780bcbb02f19c4ba91fb6de09fad5907aa5375 |
| 13.12.2026 | Mahmut Vahid | tests/test_float8.py: float8.add için elle hesaplanmış 3 test (48+58, 4C+C8, 70+4B) eklendi, beklenen ve fonksiyon sonucu yan yana yazdırılıyor; üçü de tuttu | 1.5 | https://github.com/mvahidcintosun/vole-simulator/commit/c2e206cfa7f8f5ee575a21557244076740ee9b96 |
| 13.12.2026 | Mahmut Vahid | tests/float_1: kayan nokta test programı (4C + C8, farklı işaret, sola normalleştirme) yazıldı; beklenen çıktı (OUTPUT ve FINAL STATE) videodaki biçimde elle hesaplandı | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/f40ee7cb536b5a26868fd8fbeef983fdb1970d05 |
| 13.12.2026 | Mahmut Vahid | tests/float_2: kayan nokta taşma testi (7F + 7F) yazıldı; taşmada programın durduğu ve sonraki komutun çalışmadığı beklenen çıktı elle hesaplandı | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/8857b19046bb4fec3fe70eac7066dc14a788d299 |
| 13.12.2026 | Medine | vole.py: komut satırı (--trace, --start), hatalı satırların videodaki biçimde listelenmesi, dosya yoksa ve --start bozuksa çökmeme, CPU'yu başlatma eklendi; yükleyici hata mesajlarını döndürüyor | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/ac6a4521be5a56e137628a4d4aaed8e1d9467932 |
| 14.12.2026 | Medine | vole.py: OUTPUT, TRACE başlığı, FINAL STATE (durma nedeni, 16 yazmaç, değişen bellek) çıktıları videodaki biçimde eklendi | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/9fd2add4e33e72a431a61c2eaba46a2792aafb31 |
| 14.12.2026 | Didem | 1, 2, 3, D, E, F komutları memory.py ile bağlandı; tüm örnek programlar ve float testleri vole.py üzerinden uçtan uca doğrulandı | 1 | https://github.com/mvahidcintosun/vole-simulator/commit/5172473556d55ca66ae1b1739093a456e7e360f1 |