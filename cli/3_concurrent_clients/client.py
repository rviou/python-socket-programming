import socket

#================================================================================================================
#          2.3 Concurrent Clients (Threads/Async): Implement a multi-threaded or asyn chronous server
#                              to handle multiple clients simultaneously.
#================================================================================================================
HOST = '127.0.0.1'  # The server's IP address
PORT = 65402  # The server's port

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # AF_INET = IPv4, SOCK_STREAM = TCP

    client_socket.connect((HOST, PORT))
    # connect() initiates the TCP connection to the server.


    username = input("Enter your username: ")
    print(f"Welcome, {username}! You are connected.")
    print("Type 'exit' to quit.")
    # Asks the user for their name before the chat loop starts (task 2.4)

    while True:
        msg_body = input(f"[{username}] Enter message: ")
        # Get the message body from the user

        message_to_send = f"{username}: {msg_body}"
        # Format the message according to the Custom Protocol (username: message)

        client_socket.sendall(message_to_send.encode())
        # .encode() converts the string into bytes and sends it to the server


        if msg_body.strip().lower() == "exit":
        # check the message body for exit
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
#================================================================================================================

#================================================================================================================
#                         2.4 Custom Protocol: Define a format USERNAME: message
#                                 added to the previous code's tasks.
#================================================================================================================
