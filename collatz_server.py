# collatz_server.py
import socket

def collatz_steps(n):
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps

def average_collatz(n):
    total_steps = sum(collatz_steps(i) for i in range(1, n + 1))
    return total_steps / n

HOST = '0.0.0.0'  # слухаємо на всіх інтерфейсах
PORT = 9000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server listening on {HOST}:{PORT}")
    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}")
        data = conn.recv(1024)
        if data:
            N = int(data.decode())
            avg_steps = average_collatz(N)
            conn.sendall(str(avg_steps).encode())