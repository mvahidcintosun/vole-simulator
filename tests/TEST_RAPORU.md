# Vole Simülatörü · Ekip Test Raporu

| | |
|---|---|
| **Hazırlayan** | Mahmut Vahid (Rol C) |
| **Tarih** | 14.12.2026 |
| **Test sayısı** | 6 (üye başına 2) |
| **Sonuç** | 5/6 geçti, memory_1 düzeltme bekliyor |

---

## 1. Testler nasıl çalıştırılır

Proje kök klasöründe (`vole-simulator`):

```
python run_tests.py
```

Testler, vole-simulator proje kök klasöründen `python run_tests.py` komutuyla çalıştırılır; `os.listdir("tests")` ve `["python", "vole.py", yol]` ifadeleri mevcut çalışma dizinini esas aldığı için komutun kök klasörden verilmesi gerekir.

`run_tests.py` sırasıyla şunları yapar:

1. `tests` klasöründeki dosyaları tarar.
2. `_beklenen.txt` ile bitmeyen `.txt` test programlarını seçer.
3. Her biri için ilgili `_beklenen.txt` adını üretir.
4. Her programı `vole.py` ile çalıştırıp çıktısını alır.
5. Sondaki boşluk ve satır sonlarını `.strip()` ile temizleyerek beklenen çıktıyla karşılaştırır.
6. GEÇTİ/KALDI durumunu basar ve sonunda toplam geçiş özetini yazar.

---

## 2. Test listesi

| Test | Sahibi | Konu |
|---|---|---|
| `cpu_1` | Didem (Rol B) | İleri sayan döngü |
| `cpu_2` | Didem (Rol B) | İkiye tümleyen ve taşma |
| `memory_1` | Medine (Rol A) | Bellek yazma, okuma, dolaylı adresleme |
| `memory_2` | Medine (Rol A) | F çıktı modları |
| `float_1` | Mahmut Vahid (Rol C) | Farklı işaretli 8-bit float toplama |
| `float_2` | Mahmut Vahid (Rol C) | 8-bit float üst sınır taşması |

### cpu_1 · İleri sayan döngü
- **Neyi kontrol ediyor:** Koşullu atlama (B), koşulsuz atlama (B0..), döngü ve toplama
- **Kenar durum:** Çoklu döngü tekrarı; adım sayısının (18) ve döngü sınırının (0C) tam tutması

### cpu_2 · İkiye tümleyen ve taşma
- **Neyi kontrol ediyor:** Tam sayı toplama (5) ve işaretli onluk çıktı (F..1)
- **Kenar durum:** Taşma (100 + 50 = 150 → -106); taşmada durmadan devam etmesi

### memory_1 · Bellek yazma, okuma, dolaylı adresleme
- **Neyi kontrol ediyor:** Dolaylı bellek erişimi (D/E) ve doğrudan bellek erişimi (1/3)
- **Kenar durum:** İki bellek hücresinin (50 ve 51) değişmesi ve Changed memory satırı

### memory_2 · F çıktı modları
- **Neyi kontrol ediyor:** F komutunun 4 çıktı modu (hex, işaretli onluk, ASCII, 8-bit float)
- **Kenar durum:** FF byte'ının moda göre farklı okunması (en büyük byte vs. -1)

### float_1 · Farklı işaretli 8-bit float toplama
- **Neyi kontrol ediyor:** 4C + C8 = 38 (0.25) toplama, hex/float çıktı ve bellek kaydı ([80])
- **Kenar durum:** Zıt işaretlerde çıkarma (1100 - 1000), sola normalleştirme ve üs azalması

### float_2 · 8-bit float üst sınır taşması
- **Neyi kontrol ediyor:** 7F + 7F toplamasında +4 üs taşması ve durma davranışı
- **Kenar durum:** Üssün +3 sınırını aşması; taşma sonrası komutların çalışmaması ve FLOAT OVERFLOW

---

## 3. Beklenen çıktılar nasıl hazırlandı

Beklenen çıktılar, ilgili programların komutları ve 8-bit kayan noktalı sayı (S EEE MMMM, excess-4 üs) kuralları kâğıt üzerinde adım adım izlenerek elle hesaplandı. Her komutun register, bellek ve program sayacı (PC) üzerindeki etkisiyle adım sayısı tek tek takip edilip `OUTPUT:` ve `FINAL STATE:` kalıplarına döküldü.

---

## 4. Sonuçlar

İlk aşamada (Medine'nin düzeltmesini çekmeden önce) `run_tests.py` çıktısı şu şekildeydi:

```
GEÇTİ cpu_1.txt
GEÇTİ cpu_2.txt
GEÇTİ float_1.txt
GEÇTİ float_2.txt
KALDI memory_1.txt
GEÇTİ memory_2.txt
5/6 test geçti
```

İlk çalıştırmada 6 testten 5'i geçti; yalnızca `memory_1.txt` beklenen dosyadaki girinti farkı nedeniyle kaldı. İlgili düzeltme uygulandıktan sonra testlerin yeniden çalıştırılmasıyla sonucun 6/6 seviyesine çıkması beklenmektedir.

15 Aralık'ta memory_1_beklenen.txt dosyasındaki girinti 4 boşluktan 2 boşluğa düzeltildi (değerler değişmedi, YZ yardımıyla yapıldı ve beyan edildi). Yeniden çalıştırmada 6/6 test geçti.

GEÇTİ cpu_1.txt
GEÇTİ cpu_2.txt
GEÇTİ float_1.txt
GEÇTİ float_2.txt
GEÇTİ memory_1.txt
GEÇTİ memory_2.txt
6/6 test geçti

---

## 5. Testlerle bulunan sorunlar ve çözümleri

### Sorun 1 · memory_1 girinti farkı
- **Sorun:** memory_1 beklenen dosyasında FINAL STATE satırlarının 4 boşlukla girintilenmiş olması
- **Nasıl fark edildi:** Runner çıktıyı karşılaştırırken memory_1.txt için KALDI vermesiyle fark edildi; değerlerin doğru olduğu görüldü
- **Çözüm:** Girintinin 2 boşluğa çekilmesi için Medine'ye bildirildi (düzeltme sonrası 6/6 için yeniden çalıştırılacak)

### Sorun 2 · Sondaki satır sonu
- **Sorun:** vole.py çıktısının sonunda fazladan satır sonu bulunması, beklenen dosyaların çoğunda bulunmaması
- **Nasıl fark edildi:** İlk denemede 6 testten 5'inin KALDI vermesiyle fark edildi
- **Çözüm:** Karşılaştırma öncesi her iki metne `.strip()` uygulanarak sondaki boşluk ve satır sonları temizlendi

### Sorun 3 · CRLF / LF farkı
- **Sorun:** Dosyalarda CRLF (`\r\n`) ve LF (`\n`) satır sonu farkı
- **Nasıl fark edildi:** Windows'ta hazırlanan dosya ile diğer dosyaların farklı satır sonlarına sahip olduğu görüldü
- **Çözüm:** Dosyalar metin modunda (`text=True` / `open(..., encoding="utf-8")`) okunduğu için Python satır sonlarını normalize etti; ek sorun çıkmadı

### Sorun 4 · float_2 durma satırı
- **Sorun:** float_2 beklenen çıktısında durma satırına önce ERROR yazılması
- **Nasıl fark edildi:** Simülatördeki durma nedeni ifadesiyle karşılaştırıldığında FLOAT OVERFLOW kullanıldığı görüldü
- **Çözüm:** float_2 beklenen çıktısındaki durma satırı `FLOAT OVERFLOW at PC=04 after 3 steps` olarak güncellendi

### Sorun 5 · HALT satırındaki PC ve adım sayısı
- **Sorun:** float_1 için HALT satırındaki PC ve adım sayısının kontrol ihtiyacı
- **Nasıl fark edildi:** Örnek çalıştırmalarda HALT komutunun kendi adresinin PC olarak yazıldığı ve HALT'un da adıma dahil edildiği görüldü
- **Çözüm:** float_1 için `HALT at PC=0C after 7 steps` değeri bit ve adım hesabıyla doğrulandı
