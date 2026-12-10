def decode(b):
    isaret = (b >> 7) & 1
    us = (b >> 4) &0b111
    us -= 4
    mantis = b &0b1111
    return isaret, us, mantis

def encode(isaret, us, mantis):
    if us > 3:
        raise ValueError("FLOAT OVERFLOW")
    if us < -4:
        return 0
    if mantis == 0:
        return 0
    
    us_bits = (us + 4) & 0b111
    mantis_bits = mantis & 0b1111
    isaret_bits = ( isaret &1 ) << 7
    return isaret_bits | (us_bits << 4) | mantis_bits

def add(b1, b2):
    i1, u1, m1 = decode(b1)
    i2, u2, m2 = decode(b2)
    
    if m1 == 0 and m2 == 0:
        return 0
    if m1 == 0:
        return encode(i2, u2, m2)
    if m2 == 0:
        return encode(i1, u1, m1)
    if u1 < u2:
        fark = u2 - u1
        m1 = m1 >> fark 
        u1 = u2
    elif u2 < u1:
        fark = u1 - u2
        m2 = m2 >> fark 
        u2 = u1
    u = u1 
    if i1 == i2:
        m = m1 + m2
        i = i1
    else:
        if m1 >= m2:
            m = m1 - m2
            i = i1
        else:
            m = m2 - m1
            i = i2
    if m == 0:
        return 0       
    





# --- deneme (sonra tests/ altina tasinacak) ---
print(decode(0x5C))
print(hex(encode(0, 1, 12)))
print(hex(encode(1, 1, 12)))
print(hex(encode(0, -5, 12)))   # 0x0
print(hex(encode(1, 2, 0)))     # 0x0
print(hex(encode(0, 4, 12)))    # FLOAT OVERFLOW