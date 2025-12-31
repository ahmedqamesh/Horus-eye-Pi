import RPi.GPIO as GPIO
from gpiozero import LED
import time

GPIO.setmode(GPIO.BOARD)
GPIO.setup(8,GPIO.OUT)

while True:
    GPIO.output(8,True)
    time.sleep(1)
    GPIO.output(8,False)
    time.sleep(1)
    
    # Another way to control the LED
    red = LED(8)
    red.on()

#GPIO.setup(13,GPIO.IN)
#value = GPIO.input(13)



#pwm_obj = GPIO.PWM(18,400)
#pwm_ob.start(100) # set the duty cycle
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                