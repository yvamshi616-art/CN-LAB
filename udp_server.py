import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("localhost", 12345))
print("Server started...")

while True:
    data, addr = s.recvfrom(1024)
    print("Client:", data.decode())
    reply = input("Server: ")
    s.sendto(reply.encode(), addr)