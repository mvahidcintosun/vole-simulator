def decode(b):
    isaret = (b >> 7) & 1
    us = (b >> 4) &0b111
    us -= 4
    


# Bicim: S EEE MMMM  (1 isaret, 3 bit us excess-4, 4 bit mantis .MMMM)
# Kural: 6 isleminde Python float YOK, sadece tam sayi ve bit islemleri.


# --- 1. decode: byte -> (isaret, us, mantis) ---


# --- 2. encode: (isaret, us, mantis) -> byte ---


# --- 3. add: iki byte -> bir byte (6 komutu) ---


# --- deneme (sonra tests/ altina tasinacak) ---
