import socket

#================================================================================================================
#                    1. Modify the client to send multiple messages before closing
#================================================================================================================
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # creating server's socket object
# socket.AF_INET: the type of addresses is IPv4, socket.SOCK_STREAM: specifies that we will use TCP protocol.
server_socket.bind(('127.0.0.1', 65432))
# '127.0.0.1' is a loopback refer to the current device's IP address (The local host)
server_socket.listen()
print("Server is listening on port 65432...")
# it tells the socket to become ready to accepting incoming connection requests and creating queue.
conn, addr = server_socket.accept()
print(f"Connected by {addr}")
# accept() waits for an incoming connection. When a client connects, "conn" returns a new socket.
# Also returns "addr" which is the client's (IP, port) tuple.

for i in range(3):
    # Starting a loop to receive 3 messages from the client.
    data = conn.recv(1024)
    # recv is for receiving data from the client and 1024 is the buffer size (maximum bytes to recive)
    if not data:
        print("Client disconnected early.")
        break
    # if a client closed the connection (No data received), the server will end the connection close too.
    message = data.decode()
    # After checking if the data is received from the client, we decode it to string.
    # decode is for converting the byets to string
    print(f"(Message {i + 1}/3):", message)
    conn.sendall("Your message has been received by the server.".encode())

print("Received 3 messages. Closing connection with client.")
conn.close()
# Ending the TCP connection with the client, so no more data can be sent or received through the socket.
# Sending a Fin (finish) packet to the client.
#================================================================================================================


#================================================================================================================
#                    2.Change the IP address so the client connects from another machine.
#================================================================================================================
server_socket2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket2.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# setsockopt: Sets options for the socket.
# SOL_SOCKET: Option level (at the socket itself).
# SO_REUSEADDR: Allows the server to reuse the port immediately.
# This is to avoid "Address already in use" errors.
server_socket2.bind(('0.0.0.0', 65433))
# We bind to '0.0.0.0' to accept connections from any machine,
# instead of '127.0.0.1'(localhost) only accepts connections from the same machine.
# This allows other computers on the Local Area Network (LAN) to connect to this server.
# Use a new port "65433" to avoid conflict with the first server.
server_socket2.listen()
print("Server is listening on port 65433...")
# socket to become ready to accepting incoming connection
conn2, addr2 = server_socket2.accept()
print(f"Connected by {addr2}")
# accept() waits for an incoming connection,"conn" returns a new socket, "addr" returns client's (IP, port) tuple.

for i in range(3):
# Starting a loop to receive 3 messages from the new client.
    data2 = conn2.recv(1024)
    # Receive data from the client
    if not data2:
        # If client disconnects, recv() returns empty data
        print("Client disconnected early.")
        break

    message2 = data2.decode()
    # Decode bytes to string

    if message2.strip().lower() == "no":
    # Custom exit condition
        break

    print(f"Client says (Msg {i + 1}/3):", message2)

    conn2.sendall("Message received".encode())

print("Closing connection with client 2.")
conn2.close()
# Close the client's connection
server_socket2.close()
# Close the main server socket
#================================================================================================================

#================================================================================================================
#                        3. Replace SOCK STREAM with SOCK DGRAM to test UDP.
#================================================================================================================
udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# socket.SOCK_DGRAM Specifies that we will use UDP protocol.
udp_socket.bind(('127.0.0.1', 65434))
# bind() reserves the port 65434 on this machine.
print("UDP server ready to receive messages.")
# No listen() and no accept() methods because UDP is connectionless.
# The server doesn't accept connections, it just receive data.
while True:
    data, addr = udp_socket.recvfrom(1024) # 1024 is buffer size
    message = data.decode()
    if message.strip().lower() == "shutdown_udp":
    # If the client sends the shutdown signal after 3 messages or by selecting 'n'
        print(f"Shutdown signal received from {addr}. Closing UDP server...")
        break
    print(f"Received message from client {addr}:", message)

udp_socket.close()
#closing the UDP socket
#================================================================================================================


#================================================================================================================
#                       4. Add error handling for cases where the server is not running.
#                              error handling added to the previous code's tasks.
#================================================================================================================



#================================================================================================================
#    2.1 Persistent Chat: Modify client and server to exchange multiple messages until the client types exit.
#================================================================================================================
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# creating server's socket object using TCP.

server_socket.bind(('127.0.0.1', 65433))
# '127.0.0.1' is the local host

server_socket.listen()
print("Server is listening for a persistent chat on port 65433...")
# it tells the socket to become ready to accepting incoming connection requests.

conn, addr = server_socket.accept()
# accept() waits for an incoming connection.
print(f"Connected by {addr}, Waiting for client's decision...")

choice_data = conn.recv(1024)
# Receive data from the client for the choice (yes or no)
if not choice_data:
# Check if client disconnected before making a choice
    print("Client disconnected before making a choice.")
else:
    choice = choice_data.decode().strip().lower()

    if choice == 'y':
    # If the client chose yes, start the chat session.
        print("Starting persistent chat session...")
        while True:
        # We change the for loop from the first task to a while True loop to run until the client types exit.
            data = conn.recv(1024)
            # recv is for receiving data from the client


            if not data:
            # Check if the client disconnected unexpectedly
                print("Client disconnected unexpectedly.")
                break

            message = data.decode()
            # decode is for converting the bytes to string
            print(f"Client says: {message}")

            if message.strip().lower() == "exit":
            # Check if client types exit then close the connection
                print("Client sent 'exit'. Closing this chat session.")
                break

            conn.sendall("Message received".encode())
    else:
        print("Client chose NO. Session will not start.")

print("Closing connection with client.")
conn.close()
# Ending the TCP connection
server_socket.close()
# Closing the main server socket.
print("Server is shutting down.")
#================================================================================================================
