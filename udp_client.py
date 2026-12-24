import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
while True:
    msg = input("Client: ")
    s.sendto(msg.encode(), ("localhost", 12345))
    data, addr = s.recvfrom(1024)
    print("Server:", data.decode())