# Vole Makinesi Simülatörü

BIL101 Bilgisayar Mühendisliğine Giriş — Dönem Projesi (2026-2027 Güz)
**Son teslim:** 16 Aralık 2026, 23:59

Brookshear *Computer Science: An Overview* (12. Global Baskı) Ek C'deki makine dili için Python simülatörü. Kitaptaki 1–C işlem kodlarına ek olarak D, E ve F komutları da desteklenir.

## Çalıştırma

```
python vole.py program.txt [--trace] [--start XY]
```

## Testler

Proje kök klasöründen:

```
python run_tests.py
```

`tests/` altındaki 6 test programını (`*.txt`) `vole.py` ile çalıştırır ve çıktıyı elle hesaplanmış `*_beklenen.txt` dosyasıyla karşılaştırır. Ayrıntılar ve sonuçlar: [`tests/TEST_RAPORU.md`](tests/TEST_RAPORU.md).

## Ekip ve roller

Roller sonradan değiştirilemez.

| Rol | Üye | GitHub | Dosyalar |
|---|---|---|---|
| A · Bellek ve yükleyici | Medine | medineerkek690 | `memory.py`, `vole.py` |
| B · CPU çekirdeği | Didem | didemozdmrr | `cpu.py` |
| C · Kayan nokta ve test | Mahmut Vahid | mvahidcintosun | `float8.py`, `tests/` |

## Klasör yapısı

```
vole.py      komut satırı, çıktı            (Rol A)
memory.py    bellek, yükleyici, dosya okuma (Rol A)
cpu.py       yazmaçlar, komut döngüsü       (Rol B)
float8.py    8 bitlik kayan nokta           (Rol C)
tests/       test programları + beklenen çıktılar (üye başına 2 test)
run_tests.py test çalıştırıcı               (Rol C)
KATKI.md     katkı günlüğü
```

## Çalışma kuralları

- Her üye yalnızca kendi dosyalarını değiştirir ve kendi adıyla commit atar.
- İşe başlamadan önce `git pull`, bitince `git add` → `git commit` → `git push`.
- Her gün küçük commit'ler atılır (sona yığılan commit puan kaybettirir).
- Her iş `KATKI.md` dosyasına eklenir.
- Testlerin beklenen çıktıları elle hesaplanır (YZ yasak).
