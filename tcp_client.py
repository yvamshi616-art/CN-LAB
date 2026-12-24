import socket
c = socket.socket()
c.connect(('localhost', 9999))
fname = input("Enter file name: ")
c.send(fname.encode())
data = c.recv(4096)
open('received.txt', 'wb').write(data)
print(data.decode())
print("File received successfully")