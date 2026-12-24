import pigpio
from time import sleep
import smbus
import math

# Configurações motor de passo
MAX_VELOCITY = 1200 # 1200 Hz
DUTY_CYCLE = 128
STEP = 23
DIR = 24
ENABLE = 22

pi = pigpio.pi()

pi.set_mode(STEP, pigpio.OUTPUT)
pi.set_mode(DIR, pigpio.OUTPUT)
pi.set_mode(ENABLE, pigpio.OUTPUT)

# Configurações MPU6050
bus = smbus.SMBus(1)

Device_Addr = 0x68
PWR_MGMT_1 = 0x6B
ACCEL_CONFIG = 0x1C
SMPLRT_DIV = 0x19
CONFIG = 0x1A
GYRO_CONFIG = 0x1B
ACCEL_XOUT = 0x3B
ACCEL_YOUT = 0x3D
ACCEL_ZOUT = 0x3F
motor_speed = 0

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

def getAngle():
    ax_raw = read_raw_data(ACCEL_XOUT)
    ay_raw = read_raw_data(ACCEL_YOUT)
    az_raw = read_raw_data(ACCEL_ZOUT)

    # Valores convertidos para g e calibrados:
    ax = ax_raw / 4096.0 - 0.1
    ay = ay_raw / 4096.0 + 0.03
    az = az_raw / 4096.0 + 0.06

    angleRoll = math.degrees(math.atan(ay/(math.sqrt(ax*ax + az*az))))

    return angleRoll
 
def setSpeed(frequency):
    if frequency > MAX_VELOCITY:
        frequency = MAX_VELOCITY

    pi.set_PWM_frequency(STEP, frequency)
    pi.set_PWM_dutycycle(STEP, DUTY_CYCLE)

def stopMotor():
    pi.set_PWM_dutycycle(STEP, 0)

def map_data(x, in_min, in_max, out_min, out_max):
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

MPU_INIT()
pi.write(ENABLE, 0)
while True:
    roll_angle = getAngle()
    if (roll_angle >= 1.2):
        if (roll_angle > 85.4):
            roll_angle = 85.4
        motor_speed = math.ceil(map_data(roll_angle, 1.2, 85.4, 0, MAX_VELOCITY))
        pi.write(DIR, 1)
        setSpeed(motor_speed)
        print("HORÁRIO")
    elif (roll_angle <= -0.5):
        if (roll_angle < -89):
            roll_angle = -89
        motor_speed = math.ceil(map_data(roll_angle, -0.5, -89, 0, MAX_VELOCITY))
        pi.write(DIR, 0)
        setSpeed(motor_speed)
        print("ANTI-HORÁRIO")
    else:
        stopMotor()
    print(f"Roll Angle: {roll_angle:.2f} | Motor Speed: {motor_speed} Hz")
    sleep(0.15)
pi.write(ENABLE, 0)

