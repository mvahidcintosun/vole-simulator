import sys
sys.path.append(".")
from float8 import add

print("--- Soru: 48 + 58 ---")
print("Benim kağıt üstünde bulduğum sonuç : 5C")
print("Fonksiyonun bulduğu sonuç : ", format(add(0x48,0x58), "02X"))

print("--- Soru: 4C + C8 ---")
print("Benim kağıt üstünde bulduğum sonuç: 38")
print("Fonksiyonun bulduğu sonuç : ",format(add(0x4C,0xC8), "02X"  ) )

print("--- Soru: 70 + 4B ---")
print("Benim kağıt üstünde bulduğum sonuç: 4B")
print("Fonksiyonun bulduğu sonuç: ",format(add(0x70,0x4B), "02X"))