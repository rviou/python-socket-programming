import socket

#================================================================================================================
#    2.2 Multiple Clients (Sequential): Extend the server to accept multiple clients one after another.
#================================================================================================================
HOST = '127.0.0.1'
PORT = 65400

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()
# Creating socket and Start listening for connections

print(f"Server (Sequential, 3 Clients) is listening on {HOST}:{PORT}...")

while True:
# loop for handling multiple clients, The server will serve clients one after another (sequentially).

    print(f"\n[Server] Waiting for a new client...")
    conn, addr = server_socket.accept()
    print(f"[Server] Connected by client at {addr}")

    while True:
    #loop for handling multiple messages from a single client
        data = conn.recv(1024)

        if not data:
        # Check if the client disconnected unexpectedly
            print(f"[Client {addr}] Disconnected suddenly.")
            break

        message = data.decode()
        # decode is for converting the bytes to string
        print(f"[Client {addr}] says: {message}")

        if message.strip().lower() == "exit":
        # Check if client types exit then close the connection
            print(f"[Client {addr}] Sent 'exit'. Closing connection.")
            break

        conn.sendall("Message received by sequential server".encode())

    conn.close()
    # Ending the TCP connection

    print(f"[Server] Connection with {addr} is closed.")

#===============================================================================================================

