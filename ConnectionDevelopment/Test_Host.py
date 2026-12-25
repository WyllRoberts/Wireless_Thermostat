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
    HostSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    HostSocket.bind(('0.0.0.0', PORT))
    HostSocket.listen(CLIENTS_ALLOWED)

def ListenForClient():
    #Begins looking for clients and connects to them after a disconnect
    time.sleep(random.randint(0, RECONNECT_TIMEOUT_MAX))
    HostSocket.settimeout(None)
    print(f"Server Listening on {HOSTNAME}:{str(PORT)}")
    ClientSocket, ClientAddr= HostSocket.accept()
    ClientSocket.settimeout(15)
    print("Found Client")
    return ClientSocket

def SendMessage(ClientSocket:socket.socket):
    while True:
        time.sleep(CHECK_INTERVAL)
        message = "Test Message"
        print("Sending Message")
        ClientSocket.sendall(message.encode())
        messageReceived = ClientSocket.recv(1024)
        if messageReceived != b'T':
            raise ConnectionError("Client disconnected or sent an invalid response")

def main():
    #Creates the host socket, finds the ip address(hostName) and port, and binds the socket to the ip and port
    CreateNewSocket()
    print(f"Server Listening on {HOSTNAME}:{str(PORT)}")
    while True:
        ClientSocket = ListenForClient()
        try:
            SendMessage(ClientSocket)
        except OSError as ex:
            print(f"Lost connection to client ({ex}), reconnecting...")
        finally:
            ClientSocket.close()
       

if(__name__ == "__main__"):
     main()