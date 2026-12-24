"""
from mpu6050 import mpu6050
import paraconsistent   
import time

mpu6050 = mpu6050(0x68)

while True:
    accel_X = mpu6050.get_accel_data()["x"]
    accel_Y = mpu6050.get_accel_data()["y"]
    accel_Z = mpu6050.get_accel_data()["z"]
    #gyro_Y = mpu6050.get_gyro_data()["y"]
    print(f"Ax = {accel_X:.2f} | Ay = {accel_Y:.2f} | Az = {accel_Z:.2f}")
    time.sleep(0.5)
"""

import smbus
import math
from time import sleep

# Endereço I2C do MPU6050 -> 0x68
Device_Addr = 0x68
PWR_MGMT_1 = 0x6B
ACCEL_CONFIG = 0x1C
SMPLRT_DIV = 0x19
CONFIG = 0x1A
GYRO_CONFIG = 0x1B
ACCEL_XOUT = 0x3B
ACCEL_YOUT = 0x3D
ACCEL_ZOUT = 0x3F

bus = smbus.SMBus(1)

# Demais endereços do MPU6050
def MPU_INIT():
    bus.write_byte_data(Device_Addr, PWR_MGMT_1, 0x00) # POWER_MGMT_1 Acordar o sensor
    bus.write_byte_data(Device_Addr, ACCEL_CONFIG, 0x10) # Configura para 8g
    bus.write_byte_data(Device_Addr, SMPLRT_DIV, 4) # TAXA DE AMOSTRAGEM EM 200Hz
    bus.write_byte_data(Device_Addr, CONFIG, 0x03) # DLPF = 3 ~ 42~44 Hz de Banda
    bus.write_byte_data(Device_Addr, GYRO_CONFIG, 0x08) # Configura giroscópio para 500°/s

def read_raw_data(addr):
    high = bus.read_byte_data(Device_Addr, addr)
    low = bus.read_byte_data(Device_Addr, addr+1)

    value = (high << 8 ) | low
    
    if value >= 32768:
        value -= 65536
    
    return value

MPU_INIT()

while True:
    ax_raw = read_raw_data(ACCEL_XOUT)
    ay_raw = read_raw_data(ACCEL_YOUT)
    az_raw = read_raw_data(ACCEL_ZOUT)

    # Valores convertidos para g e calibrados:
    ax = ax_raw / 4096.0 - 0.1
    ay = ay_raw / 4096.0 + 0.03
    az = az_raw / 4096.0 + 0.06

    anglePitch = math.degrees(-math.atan(ax/(math.sqrt(ay*ay + az*az))))
    angleRoll = math.degrees(math.atan(ay/(math.sqrt(ax*ax + az*az))))

    #print(f"Ax = {ax:.2f} | Ay = {ay:.2f} | Az = {az:.2f}")

    print(f"Roll: {angleRoll:.2f}° | Pitch: {anglePitch:.2f}°")

    sleep(0.15)

