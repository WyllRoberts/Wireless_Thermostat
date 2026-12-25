import socket
import time
import sys
import random

#CHANGE TO THE DEVICE NAME OF THE HOST
HOST = "Wylls_Laptop"
RECV_TIMEOUT = 15
RECONNECT_TIMEOUT_MAX = 1

#Globals
HostIP = ""

def CreateConnection():
    global HostIP
    #Gets the IP address for the host based on the given device name
    notConnected = True
    while(notConnected):
        global HostIP
        try:
            print("Attempting to connect to host")
            ClientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            ClientSocket.settimeout(RECV_TIMEOUT)
            HostIP = socket.gethostbyname(HOST)
            notConnected = False
        except socket.gaierror:
            print("Host could not be found on network.\n" \
            "Check host and client are on and connecten\n" \
            "Waiting 15 Seconds then retrying")
            time.sleep(15)
    return ClientSocket

def Connect(CltSocket:socket):
    global HostIP
    #Connects to the server
    notConnected = True
    while(notConnected):
        print("Connecting")
        time.sleep(random.randint(0, RECONNECT_TIMEOUT_MAX))
        try:
            CltSocket.connect((HostIP, 5000))
            print("Connected")
            notConnected = False
        except ConnectionRefusedError as ex:
            print("Server Either Refused Connection or Hasn't Started \n" \
            "Will Reattempt in 3 Second")
            time.sleep(3)
        except OSError as ex:
            time.sleep(random.randint(0, RECONNECT_TIMEOUT_MAX))
            CltSocket.close()
            CltSocket = CreateConnection()
    return CltSocket
            

def ReceiveMessages(CltSocket:socket.socket):
    while(True):
            try:
                receivedMessage = "F"
                data = CltSocket.recv(1024)
                if(data != ""):
                    print(data.decode())
                    receivedMessage = "T"
                    CltSocket.send(receivedMessage.encode())
            except TimeoutError:
                print("Recv Timed Out, Assuming Connection Lost \n"
                      "Attempting Reconnect")
                CltSocket.close()
                CltSocket = Connect(CreateConnection())

def main():
    ClientSocket = CreateConnection()
    ClientSocket = Connect(ClientSocket)
    while(True):
        try:
            ReceiveMessages(ClientSocket)
        except ConnectionResetError: #Occurs when the host crashes and notifies the clients of the failure
            print("Server Closed, Attempting to Reconnect")
            ClientSocket = Connect(ClientSocket)
        except OSError as ex: #Occurs when the host disconnects from the network and can't notify the clients
            ClientSocket = CreateConnection()
            ClientSocket = Connect(ClientSocket)
if(__name__ == "__main__"):
    main()
