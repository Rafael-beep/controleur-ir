from machine import Pin
import time

# Récepteur infrarouge sur D2
ir_recv = Pin('D2', Pin.IN)

def lire_code_nec():
    while ir_recv.value():
        pass  # attend front descendant
    start = time.ticks_us()
    while not ir_recv.value():  # pulse bas ~9ms
        if time.ticks_diff(time.ticks_us(), start) > 10000:
            print("Timeout start LOW")
            return None
    while ir_recv.value():  # pause haut ~4.5ms
        if time.ticks_diff(time.ticks_us(), start) > 15000:
            print("Timeout start HIGH")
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

# === Main : apprentissage des touches ===
dico_ir = {}

print("Apprentissage IR. Ctrl+C pour arrêter.\n")

while True:
    touche = input("Nom de la touche : ").strip()
    print("Appuie sur la touche IR maintenant...")
    code = lire_code_nec()
    if code:
        print(f"Touche '{touche}' détectée : 0x{code:08X}")
        print(f"dico_ir[0x{code:08X}] = '{touche}'\n")
    else:
        print("Erreur ou pas de signal.\n")
