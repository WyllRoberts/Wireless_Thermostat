import socket
import busio
import board
import adafruit_ads1x15.ads1115 as Converter
from adafruit_ads1x15.analog_in import AnalogIn
from time import sleep
#Gets the IP address for the host based on the given device name
#CHANGE TO THE DEVICE NAME OF THE HOST
HOST = "furnace"
ClientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
HostName = socket.gethostbyname(HOST)

#Connects to the server, the first print allows the user to know that It has started looking for hosts.
#The second will print a message from the host telling the client it has connected
print("connecting")
ClientSocket.connect((HostName, 5000))
data = ClientSocket.recv(1024)
print(data.decode())

#Initilizes the Analog to Digital Converter
i2c = busio.I2C(board.SCL, board.SDA)
ads = Converter.ADS1115(i2c)
sensor = AnalogIn(ads, Converter.P0)

#Lets the user know that it has begun checking for voltage
#If a voltage is detected it tells the host server that one was detected
print("Checking for Voltage")
while(True):
	if(sensor.voltage > 0.1):
		ClientSocket.send(str(True).encode())
	else:
		ClientSocket.send(str(False).encode())
	#For ease of testing leave at 1 second
	sleep(1)
		
