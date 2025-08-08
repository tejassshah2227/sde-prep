import socket
import random

def handle_client(client_socket):
    numbers = [random.randint(1, 100) for _ in range(20)]
    nums_str = ','.join(map(str, numbers))
    body_size = len(nums_str)
    message = f"b:{body_size}:{nums_str}"
    client_socket.send(message.encode())
    client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('0.0.0.0', 8001))

    server.listen(5)
    print("[*] Listening on 0.0.0.0:8001")

    try:
        while True:
            client, addr = server.accept()
            print(f"[*] Accepted connection from {addr[0]}:{addr[1]}")

            handle_client(client)

    except KeyboardInterrupt:
        print("\n[*] Shutting down server")
        server.close()

if __name__ == "__main__":
    start_server()