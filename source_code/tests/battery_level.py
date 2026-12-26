import time
import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

# Usando divisor de tensão com 10KOhms e 47KOhms

# Cria o barramento I2C
i2c = busio.I2C(board.SCL, board.SDA)

# Cria o objeto ADS1115 com o endereço I2C padrão
ads = ADS.ADS1115(i2c)

# Configura a entrada analógica no canal A0 (P0)
chan = AnalogIn(ads, 0)

print("Lendo o canal A0 do ADS1115 (Pressione Ctrl+C para sair)...")

while True:
    #print(f"Valor Bruto: {chan.value} | Tensão: {chan.voltage:.5f} V")
    battery_level = 5.745*chan.voltage
    print(f"Battery level: {battery_level:.2f}V")
    if (battery_level <= 12.7 and battery_level >= 10.8):
        print("Bateria em bom estado!")
    elif (battery_level <= 10.7 and battery_level <= 10.3):
        print("Bateria parcialmente descarregada")
    else:
        print("Bateria próxima a descarga total")

    time.sleep(0.5)
