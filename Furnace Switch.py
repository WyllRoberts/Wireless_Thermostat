import socket 
import RPi.GPIO as gpio
from time import sleep

#Creates the host socket, finds the ip address(hostName) and port, and binds the socket to the ip and port
HostSocket = socket.socket(socket.AF_INET)
hostName = socket.gethostbyname_ex(socket.gethostname())
print(hostName)
PORT = 5000
HostSocket.bind(('0.0.0.0', PORT))

#Sets GPIO pin 4 as a pin that can be used to  output voltage to the furnace
gpio.setmode(gpio.BCM)
gpio.setwarnings(False)
FURNACE = 4
gpio.setup(FURNACE, gpio.OUT)

print(hostName)

#Begins looking for clients and connects to them 
#The listen statement only allows for one client to be connected at a time
CLIENTS_ALLOWED = 1
HostSocket.listen(CLIENTS_ALLOWED)
print(f"Server Listening on " + hostName+ ":"+ str(PORT))
Client_Socket, Client_Addr= HostSocket.accept()


#Notifies the host and the client that a connection has been made
print("Found Client")
test = "Host Connected"
Client_Socket.send(test.encode())
print("Looking for voltage")
#Infintely checks to see if any voltage has been detected on the client
while(True):
    voltage = Client_Socket.recv(1024).decode()
    #If a voltage is found and the furnace isn't on it turns it on
    if(voltage == "True"):
        gpio.output(4, True)
        print(gpio.input(4))
        print("on")
    #If a volatage isn't found and the furnace is on it turns off
    else:
        if(gpio.input(FURNACE) == 1):
            gpio.output(4, False)
            print("off")
    sleep(1)