def decode(b):
    isaret = (b >> 7) & 1
    us = (b >> 4) &0b111
    us -= 4
    mantis = b &0b1111
    return isaret, us, mantis

def encode(isaret, us, mantis):
    us_bits = (us + 4) & 0b111
    mantis_bits = mantis & 0b1111
    isaret_bits = ( isaret &1 ) << 7
    return isaret_bits | (us_bits << 4) | mantis_bits



# Bicim: S EEE MMMM  (1 isaret, 3 bit us excess-4, 4 bit mantis .MMMM)
# Kural: 6 isleminde Python float YOK, sadece tam sayi ve bit islemleri.


# --- 1. decode: byte -> (isaret, us, mantis) ---


# --- 2. encode: (isaret, us, mantis) -> byte ---


# --- 3. add: iki byte -> bir byte (6 komutu) ---


# --- deneme (sonra tests/ altina tasinacak) ---
print(decode(0x5C))
print(hex(encode(0, 1, 12)))
print(hex(encode(1, 1, 12)))