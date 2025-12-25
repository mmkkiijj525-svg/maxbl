import socket
import sys

if len(sys.argv) != 3:
    print("Usage: python cmd.py <IP> <start|stop>")
    sys.exit(1)

HOST = sys.argv[1]
PORT = 8090   # نفس المنفذ اللي طلع معك
CMD = sys.argv[2]

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
s.send(CMD.encode())
print(s.recv(1024).decode())
s.close()
