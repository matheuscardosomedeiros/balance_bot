import pigpio
import time

pi = pigpio.pi()

# DEFINIÇÃO DOS PINOS:

ENABLE = 22

# PINOS MOTOR DIREITA

STEP_DIREITA = 23
DIR_DIREITA = 24

# PINOS MOTOR ESQUERDA

STEP_ESQUERDA = 17
DIR_ESQUERDA = 27

pi.set_mode(STEP_DIREITA, pigpio.OUTPUT)
pi.set_mode(DIR_DIREITA, pigpio.OUTPUT)
pi.set_mode(ENABLE, pigpio.OUTPUT)

def set_motor_speed(motor_pin, freq, dir_pin, direction, duty):
    pi.set_PWM_frequency(motor_pin, freq)
    pi.set_PWM_dutycycle(motor_pin, duty)
    pi.write(dir_pin, direction)

pi.write(ENABLE, 0) # Habilita o driver para controlar o motor de passo

#Editando o código brabo monstro
#Mais uma edição boa

set_motor_speed(STEP_DIREITA, 1200, DIR_DIREITA, 0, 128) # Gira o motor da direita no sentido horário
#set_motor_speed(STEP_ESQUERDA, 1200, DIR_ESQUERDA, 1, 128) # Gira o motor da esquerda no sentido
time.sleep(5)
set_motor_speed(STEP_DIREITA, 0, DIR_DIREITA, 0, 0)
#set_motor_speed(STEP_ESQUERDA, 0, DIR_ESQUERDA, 1, 0)
pi.write(ENABLE, 1)
