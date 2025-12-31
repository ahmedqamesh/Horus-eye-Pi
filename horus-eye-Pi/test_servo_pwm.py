import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BOARD)
GPIO.setup(12,GPIO.OUT)
# Set frequency to 50Hz for servo control
pwm_obj = GPIO.PWM(12,50)
pwm_obj.start(0) # set the duty cycle to 0 initially
#set the Duty cycle from 0 to 100
for dc in range(0,100,1):
    pwm_obj.ChangeDutyCycle(dc)
    #GPIO.output(12,True)
    time.sleep(0.1)
#set the Duty cycle from 100 to 0
for dc in range(100,0,-1):
    pwm_obj.ChangeDutyCycle(dc)
    #GPIO.output(12,False)
    time.sleep(0.1)
pwm_obj.stop()
GPIO.cleanup()  