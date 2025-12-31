import socket
import sys
import RPi.GPIO as GPIO
# A simple web server running on your Raspberry Pi.
# create a socket client object
# create a TCP/IP socket

# from the client side just run: nc 127.0.0.1 1234 
try:
    ms=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    # allow to reuse the same address
    ms.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
except socket.error as err:
    print("Socket creation failed with error %s" %err)
    sys.exit()

try:
    # try to get the socket address info of that port
    ainfo = socket.getaddrinfo(None,1234)
    #print(ainfo)
    ms.bind(ainfo[3][4])
    # Bind the socket to localhost on port 80   
    #ms.bind(('localhost', 80))
except socket.error as err:
    print("Socket binding failed with error: %s" %err)
    sys.exit()  

# Enable the server to accept connections (max 5 queued connections)
ms.listen(5)
print("Socket is listening for incoming connections...")

# create a Live server
while True:
    conn, addr = ms.accept()
    print("Connection established with:", addr)
    #receive data from the client
    #while True:
    #recv() performs a blocking wait by default — meaning it will pause execution until data arrives.
    data = conn.recv(10000)
    if not data:
        break
    print("Got a request!")
    #print("Received data:", data.decode())
# close the connection
conn.close()
# close the socket
ms.close()
    #send data back to the client
    #conn.sendall(data)

# control some LEDs here
# led_pin = 14  # Example GPIO pin number

# if data.decode().strip() == b"on": # it is a byte string
#     print("Turning LED ON")
#     GPIO.output(led_pin, True)
# elif data.decode().strip() == b"off":
#     print("Turning LED OFF")
#     GPIO.output(led_pin, False)

