import socket
import marketdata

HOST = "127.0.0.1"  # The server's hostname or IP address
PORT = 65432  # The port used by the server

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    while True:
        user_input = input("Give me a ticker for one company you want to buy stock from: ")
        marketdata.market_data(user_input)
        user_input = input("Select the stock: ")
        user_bytes = user_input.encode("utf-8")
        s.sendall(user_bytes)
        data = s.recv(1024)

        print(f"Received {data!r}")