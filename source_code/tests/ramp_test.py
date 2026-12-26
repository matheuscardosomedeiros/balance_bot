import pigpio
import time

# -------------------------
# Configurações do motor
# -------------------------

# PINOS MOTOR DIREITA

STEP_DIREITA = 23
DIR_DIREITA = 24

# PINOS MOTOR ESQUERDA

STEP_ESQUERDA = 17
DIR_ESQUERDA = 27

ENABLE = 22

VELOCIDADE_INICIAL = 100    # passos/s
VELOCIDADE_FINAL = 1200      # passos/s

PASSO_ACELERACAO = 100       # incremento de Hz
TEMPO_RAMPA = 0.25           # segundos entre incrementos

TEMPO_GIRO = 5               # segundos na velocidade máxima


# -------------------------
# Conecta ao pigpio
# -------------------------

pi = pigpio.pi()

if not pi.connected:
    raise Exception("Não foi possível conectar ao pigpiod")


# Configura GPIOs

pi.set_mode(STEP_DIREITA, pigpio.OUTPUT)
pi.set_mode(DIR_DIREITA, pigpio.OUTPUT)
pi.set_mode(ENABLE, pigpio.OUTPUT)

pi.set_mode(STEP_ESQUERDA, pigpio.OUTPUT)
pi.set_mode(DIR_ESQUERDA, pigpio.OUTPUT)
pi.set_mode(ENABLE, pigpio.OUTPUT)

# Define direção
pi.write(DIR_DIREITA, 1)
pi.write(DIR_ESQUERDA, 1)
pi.write(ENABLE,0)

# -------------------------
# Funções
# -------------------------

def set_speed(freq):
    """
    Define a velocidade do motor.
    freq = frequência dos pulsos STEP (passos/s)
    """

    pi.set_PWM_frequency(STEP_DIREITA, freq)
    pi.set_PWM_frequency(STEP_ESQUERDA, freq)

    # Duty cycle de 50%
    # 0-255 no pigpio
    pi.set_PWM_dutycycle(STEP_DIREITA, 128)
    pi.set_PWM_dutycycle(STEP_ESQUERDA, 128)



def parar_motor():
    """
    Desliga os pulsos STEP
    """

    pi.set_PWM_dutycycle(STEP_DIREITA, 0)
    pi.set_PWM_dutycycle(STEP_ESQUERDA, 0)



def acelerar(inicio, fim):
    """
    Rampa de aceleração
    """

    for freq in range(inicio, fim + 1, PASSO_ACELERACAO):
        set_speed(freq)
        time.sleep(TEMPO_RAMPA)



def desacelerar(inicio, fim):
    """
    Rampa de desaceleração
    """
    pi.write(DIR_DIREITA, 0)
    pi.write(DIR_ESQUERDA, 0)
    for freq in range(inicio, fim - 1, -PASSO_ACELERACAO):
        set_speed(freq)
        time.sleep(TEMPO_RAMPA)
    pi.write(ENABLE, 1)


# -------------------------
# Execução
# -------------------------

try:

    print("Acelerando...")
    acelerar(
        VELOCIDADE_INICIAL,
        VELOCIDADE_FINAL
    )


    print("Velocidade máxima...")
    time.sleep(TEMPO_GIRO)


    print("Desacelerando...")
    desacelerar(
        VELOCIDADE_FINAL,
        VELOCIDADE_INICIAL
    )


finally:

    parar_motor()
    pi.stop()	
    print("Motor parado")
