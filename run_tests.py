import os
import subprocess

toplam = 0
gecen = 0

for ad in os.listdir("tests"):
    if ad.endswith(".txt") and not ad.endswith("_beklenen.txt"):
        toplam += 1
        yol = os.path.join("tests", ad)
        beklenen_ad = ad.replace(".txt", "_beklenen.txt")
        beklenen_yol = os.path.join("tests", beklenen_ad)

        sonuc = subprocess.run(["python", "vole.py", yol], capture_output=True, text=True)

        with open(beklenen_yol, encoding="utf-8") as f:
            beklenen_metin = f.read()

        if sonuc.stdout.strip() == beklenen_metin.strip():
            gecen += 1
            print("GEÇTİ", ad)
        else:
            print("KALDI", ad)

print(f"{gecen}/{toplam} test geçti")
