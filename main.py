import time
from machine import Pin

# Configuration de la LED IR sur D3
ir_led = Pin('D3', Pin.OUT)

def send_carrier(duration_us):
    """Émet un signal carré 38kHz pendant duration_us µs"""
    period = 26  # ~38kHz = 26µs
    on_time = 8
    off_time = 18
    cycles = duration_us // period
    for _ in range(cycles):
        ir_led.on()
        time.sleep_us(on_time)
        ir_led.off()
        time.sleep_us(off_time)

def send_nec(code):
    """Envoie un code IR NEC 32 bits"""
    # Start: 9ms burst + 4.5ms space
    send_carrier(9000)
    time.sleep_us(4500)

    # Send 32 bits (LSB first)
    for i in range(32):
        bit = (code >> i) & 1
        send_carrier(562)  # Mark
        if bit == 1:
            time.sleep_us(1687)  # Space for 1
        else:
            time.sleep_us(562)   # Space for 0

    # Final burst
    send_carrier(562)

def power_on_projector():
    code = 0xC1AA09F6  # Power toggle for EB-955W
    print("Envoi du code IR...")
    for _ in range(60):  # Répéter 5 fois pour garantir la réception
        send_nec(code)
        time.sleep(0.5)

# Lancement automatique après un court délai
time.sleep(1)
power_on_projector()
