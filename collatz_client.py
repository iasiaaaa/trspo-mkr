# collatz_client.py
import os
import socket

SERVER_HOST = os.environ.get("SERVER_HOST", "server")
SERVER_PORT = int(os.environ.get("SERVER_PORT", 9000))
COLLATZ_COUNT = int(os.environ.get("COLLATZ_COUNT", 10))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((SERVER_HOST, SERVER_PORT))
    s.sendall(str(COLLATZ_COUNT).encode())
    data = s.recv(1024)
    print(f"Average Collatz steps for 1..{COLLATZ_COUNT}: {data.decode()}")