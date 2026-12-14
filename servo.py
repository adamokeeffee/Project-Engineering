from gpiozero import Servo
from time import sleep

def move_left(servo):
    servo.min()
    sleep(1)

def move_center(servo):
    servo.mid()
    sleep(1)

def move_right(servo):
    servo.max()
    sleep(1)
    