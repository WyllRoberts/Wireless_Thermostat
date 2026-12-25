import socket
import time
import sys
import random

#CHANGE TO THE DEVICE NAME OF THE HOST
HOST = "Debian13"
RECV_TIMEOUT = 15
RECONNECT_TIMEOUT_MAX = 5

#Globals
HostIP = ""

def CreateConnection():
    global HostIP
    #Gets the IP address for the host based on the given device name
    while True:
        try:
            print("Attempting to connect to host")
            HostIP = socket.gethostbyname(HOST)
            ClientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            ClientSocket.settimeout(RECV_TIMEOUT)
            return ClientSocket
        except socket.gaierror:
            print("Host could not be found on network.\n" \
            "Check host and client are on and connected to the network\n" \
            "Waiting 15 Seconds then retrying")
            time.sleep(15)

def Connect(CltSocket:socket):
    global HostIP
    #Connects to the server
    while True:
        print("Connecting")
        time.sleep(random.randint(0, RECONNECT_TIMEOUT_MAX))
        try:
            CltSocket.connect((HostIP, 5000))
            print("Connected")
            return CltSocket
        except ConnectionRefusedError:
            print("Server Either Refused Connection or Hasn't Started \n" \
            "Will Reattempt in 3 Second")
            CltSocket.close()
            time.sleep(3)
            CltSocket = CreateConnection()
        except OSError:
            CltSocket.close()
            time.sleep(random.randint(0, RECONNECT_TIMEOUT_MAX))
            CltSocket = CreateConnection()

def ReceiveMessages(CltSocket:socket.socket):
    while True:
        data = CltSocket.recv(1024)
        if not data:
            raise ConnectionError("Host closed the connection")
        print(data.decode())
        CltSocket.sendall(b"T")

def main():
    while True:
        ClientSocket = Connect(CreateConnection())
        try:
            ReceiveMessages(ClientSocket)
        except ConnectionResetError:
            print("Server Closed, Attempting to Reconnect")
            ClientSocket = Connect(ClientSocket)
        except OSError as ex:
            ClientSocket = CreateConnection()
if(__name__ == "__main__"):
    main()
