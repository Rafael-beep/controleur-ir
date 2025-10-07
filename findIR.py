from machine import Pin
import time

# Récepteur infrarouge branché sur D2
ir_recv = Pin('D2', Pin.IN)

# Dictionnaire des codes IR
dico_ir = {
    0xC1AA09F6: 'poweron/poweroff',
    0xC1AA31CE: 'sourceSearch',
    0xC1AA59A6: 'menu',
    0xC1AA21DE: 'escape',
    0xC1AA49B6: 'freeze',
    0xC1AAC936: 'A/Vmute',
    0xC1AA19E6: 'volume+',
    0xC1AA9966: 'volume-',
    0xC1AA619E: 'pageUp',
    0xC1AAE11E: 'pageDown',
    0xC1AA0DF2: 'flecheUp',
    0xC1AA4DB2: 'flecheDown',
    0xC1AACD32: 'flecheGauche',
    0xC1AA8D72: 'flecheDroite'
}

# Fonction pour lire un code IR NEC (32 bits)
def lire_code_nec():
    while ir_recv.value():
        pass
    start = time.ticks_us()
    while not ir_recv.value():
        if time.ticks_diff(time.ticks_us(), start) > 10000:
            return None
    while ir_recv.value():
        if time.ticks_diff(time.ticks_us(), start) > 15000:
            return None

    bits = ""
    for _ in range(32):
        while not ir_recv.value():
            pass
        t1 = time.ticks_us()
        while ir_recv.value():
            pass
        dur = time.ticks_diff(time.ticks_us(), t1)
        bits += '1' if dur > 1000 else '0'

    try:
        code = int(bits, 2)
        return code
    except:
        return None

# Alias compatible avec le main
def lire_code_ir():
    return lire_code_nec()

# Stub pour la compatibilité
def envoyer_code_nec(code):
    print(f"[IR] → Simulation d'envoi au projecteur du code : {hex(code)}")
