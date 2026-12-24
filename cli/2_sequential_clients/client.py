import socket

#================================================================================================================
#    2.2 Multiple Clients (Sequential): Extend the server to accept multiple clients one after another.
#================================================================================================================
HOST = '127.0.0.1'
PORT = 65400

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # creating the client's socket object using TCP
    client_socket.connect((HOST, PORT))
    # connect() initiates the TCP connection to the server.
    print(f"Connected to server at {HOST}:{PORT}")

    while True:
    # loop for each client, The server will serve clients one after another (sequentially).
        msg = input("Enter message (type 'exit' to quit): ")
        client_socket.sendall(msg.encode())
        # Send the user's message to the server, encoded as bytes

        if msg.strip().lower() == "exit":
        # If the user typed exit we send it to the server first then break the loop.
            print("Sending 'exit', closing connection.")
            break

        data = client_socket.recv(1024).decode()
        print("Server says:", data)
        # Wait for the server to send its Message received reply

except ConnectionRefusedError:
    print("Connection refused. The server isn't running.")
    exit(1)
except ConnectionResetError:
    print("Connection reset. The server stopped running.")
    exit(1)
finally:
    client_socket.close()
    print("Connection closed.")
#===============================================================================================================
