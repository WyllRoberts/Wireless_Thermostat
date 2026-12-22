import socket

CLIENTS_ALLOWED = 1
PORT = 5000

#TODO Write a 

def SendMessage(socket):
    try:
        message = input("What message do you want to send?")
        socket.send(message.encode())
    except Exception as ex:
        print(f"An Error Occured: {ex}")

#Creates the host socket, finds the ip address(hostName) and port, and binds the socket to the ip and port
HostSocket = socket.socket(socket.AF_INET)
hostName = socket.gethostbyname_ex(socket.gethostname())

HostSocket.bind(('0.0.0.0', PORT))

#Begins looking for clients and connects to them
HostSocket.listen(CLIENTS_ALLOWED)
print(f"Server Listening on {hostName}:{str(PORT)}")
Client_Socket, Client_Addr= HostSocket.accept()

#Notifies the host and the client that a connection has been made
print("Found Client")
while(True):
    SendMessage(Client_Socket)
