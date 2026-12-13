import socket
import time

def Connect():
    #Connects to the server
    notConnected = True
    while(notConnected):
        try:
            print("Connecting")
            ClientSocket.connect((HostName, 5000))
            print("Connected")
            notConnected = False
        except ConnectionRefusedError:
            print("Server Either Refused Connection or Hasn't Started \n" \
            "Will Reattempt in 3 Second")
            time.sleep(3)

def ReceiveMessages():
    while(True):
            data = ClientSocket.recv(1024)
            print(data.decode())

#Gets the IP address for the host based on the given device name
#CHANGE TO THE DEVICE NAME OF THE HOST
HOST = "Wylls_Laptop"
ClientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
HostName = socket.gethostbyname(HOST)

Connect()

while(True):
    try:
        ReceiveMessages()
    except ConnectionResetError:
        print("Server Closed, Attempting to Reconnect")