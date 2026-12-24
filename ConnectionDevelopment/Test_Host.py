import socket
import time
import random

CLIENTS_ALLOWED = 1
PORT = 5000
CHECK_INTERVAL = 7
RECONNECT_TIMEOUT_MAX = 1
HOSTNAME = socket.gethostbyname_ex(socket.gethostname())

def CreateNewSocket():
    global HostSocket
    HostSocket = socket.socket(socket.AF_INET)
    HostSocket.bind(('0.0.0.0', PORT))
    HostSocket.listen(CLIENTS_ALLOWED)

def ListenForClient():
    #Begins looking for clients and connects to them after a disconnect
    time.sleep(random.randint(0, RECONNECT_TIMEOUT_MAX))
    HostSocket.settimeout(None)
    print(f"Server Listening on {HOSTNAME}:{str(PORT)}")
    ClientSocket, ClientAddr= HostSocket.accept()
    HostSocket.settimeout(15)
    print("Found Client")
    return ClientSocket

def SendMessage(socket:socket.socket):
         messageYetToSend = True
         while(messageYetToSend):
            try:
                time.sleep(CHECK_INTERVAL)
                message = "Test Message"
                print("Sending Message")
                socket.send(message.encode())
                messageReceived = socket.recv(1024)
                if(messageReceived.decode() == 'T'):
                     continue
                else:
                     raise ConnectionAbortedError
                messageYetToSend = True
            except ConnectionAbortedError:
                ListenForClient()
                print("Error occured when trying to send message. \n"
                "Reestablishing Connection\n")
            except TimeoutError:
                 print("Response from client not received, Assuming lost connection")
                 ListenForClient()

def main():
    #Creates the host socket, finds the ip address(hostName) and port, and binds the socket to the ip and port
    CreateNewSocket()
    print(f"Server Listening on {HOSTNAME}:{str(PORT)}")
    ClientSocket, ClientAddr= HostSocket.accept()
    print("Found Client")
    while(True):
        try:
            SendMessage(ClientSocket)
        except ConnectionResetError:
            print("Lost Connection to Client,\n" \
            "Reconnecting...")
            ClientSocket = ListenForClient()
       

if(__name__ == "__main__"):
     main()