from http.server import BaseHTTPRequestHandler, HTTPServer
from gpiozero import LED
import RPi.GPIO as GPIO

my_led = LED(8)  # GPIO pin 8 for green LED
# try the other way
GPIO.setmode(GPIO.BOARD)
GPIO.setup(8,GPIO.OUT)

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/led/on":
            print("LED ON command received")
            my_led.on()
            GPIO.output(8,True)
        if self.path == "/led/off":
            print("LED OFF command received")
            my_led.off()
            GPIO.output(8,False)
        # status code 200 means OK
        self.send_response(200)
        #self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Hello, this is a simple web server running on Raspberry Pi!\n")

httpd = HTTPServer(('', 8080), MyHandler)
print("Starting web server on port 8080...")
httpd.serve_forever()   