from machine import Pin, PWM
from utime import sleep

#Set pin for sensor data
DIN = Pin(22,Pin.IN)

#Set servo pin and frequency
servo = PWM(Pin(15))
servo.freq(50)

#Servo angle function
def set_angle(angle):
    duty = int((2000 * angle / 180 + 500) * 65535 / 20000)
    print(angle)
    servo.duty_u16(duty)

while True:
    if(DIN.value() == 1):
        print("The Magnet is far, stay closed")
        set_angle(0)
    else:
        print("The Magnet is near, open up!")
        set_angle(90)
        #Stay open for 10 seconds
        sleep(10)
    sleep(0.5)