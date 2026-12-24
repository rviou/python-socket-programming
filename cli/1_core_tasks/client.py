import socket

#================================================================================================================
#                    1. Modify the client to send multiple messages before closing
#================================================================================================================
try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # creating the client's socket object using TCP protocol.
    # the constructor parameter:
    # socket.AF_INET specifies what type of addresses the socket will use, here it's IPv4.
    # socket.SOCK_STREAM specifies how data will be transmitted (Which protocol it will use), here it's TCP.
    client_socket.connect(('127.0.0.1', 65432))
    # connect() method is used by the client to initiate the TCP connection to the server.
    # It takes one argument: a tuple containing the server's IP and Port.

    for i in range(3):
    # Starting a loop to send 3 messages.
        msg = input(f"Enter message {i + 1}/3: ")
        client_socket.sendall(msg.encode())
        # sendall() ensures the entire message is sent.
        # .encode() converts the string 'msg' into bytes, which is the format sockets use.
        data = client_socket.recv(1024).decode()
        print(data)

    print("Finished sending 3 messages.")

except ConnectionRefusedError:
# In case that the client tries to connect, but the server is not running (not listening).
    print("Connection refused. The server isn't running.")
    exit(1)
except ConnectionResetError:
#In case that the server was running, but it crashed or closed the connection unexpectedly.
    print("Connection reset. The server stopped running.")
    exit(1)
finally:
# The finally block always runs, whether the try was successful or an exception happened.
# For cleaning up resources.
    print("Closing connection.")
    client_socket.close()
    # Closes the client's socket, sending a FIN packet to the server to end the TCP connection.

# ================================================================================================================




#================================================================================================================
#                    2.Change the IP address so the client connects from another machine.
#================================================================================================================
new_socket = None
# Made for finally block, to determine if the socket was created or not.
# To avoid calling .close() on a socket that was never created
try:
    use_remote = input("Connect to another server IP? (y/n): ").strip().lower()
    if use_remote == "y":
        new_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Create the socket object
        new_socket.connect(('127.0.0.1', 65433))
        # Connect to the server's IP address on the network (LAN IP).

        for i in range(3):
        # Starting a loop to send 3 messages.
            msg = input(f"Enter message {i + 1}/3 for new server: ")
            new_socket.sendall(msg.encode())
            # Send the encoded (bytes) message
            data = new_socket.recv(1024).decode()
            # Receive the decoded (string) message from the server
            print("New server says:", data)

        print("Sent 3 messages to new server.")
    elif use_remote == "n":
        notify = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        notify.connect(('127.0.0.1', 65433))
        notify.sendall("no".encode())
        notify.close()
        # this step is making a temporary socket connection to the server, so that the server can know that the client
        # doesn't want to connect from another machine and for skipping this part of the code.

except ConnectionRefusedError:
# In case that the client tries to connect, but the server is not running (not listening).
# Also if the IP address is wrong.
    print("Connection refused. The server isn't running.")
    exit(1)
except ConnectionResetError:
#In case that the server was running, but it crashed or closed the connection unexpectedly.
    print("Connection reset. The server stopped running.")
    exit(1)
finally:
    if new_socket:
    # Only close if the socket was created
        new_socket.close()
#================================================================================================================




#================================================================================================================
#                        3. Replace SOCK STREAM with SOCK DGRAM to test UDP.
#================================================================================================================
UDP_IP = '127.0.0.1'
UDP_PORT = 65434

udp_client = None
# Made for finally block
try:
    use_udp = input("Do you want to send UDP messages? (y/n): ").strip().lower()
    if use_udp == "y":
        udp_client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # creating the client's socket object using UDP protocol.
        # socket.AF_INET means IPv4 & socket.SOCK_DGRAM Specifies the protocol UDP (User Datagram Protocol).
        # UDP is connectionless, it just sends packets, so there's no listen() or accept() method.
        print(f"UDP server's address: {UDP_IP}, {UDP_PORT}")

        for i in range(3):
            msg = input(f"Enter UDP message {i + 1}/3: ")
            udp_client.sendto(msg.encode(), (UDP_IP, UDP_PORT))
            # We use sendto() instead of connect() + sendall().
            # sendto() sends the data to the destination address (IP, port)
        print("Sent 3 UDP messages.")
        udp_client.sendto(b"shutdown_udp", (UDP_IP, UDP_PORT))
        # Automatically send the shutdown signal after the loop is done (3 messages sent).

    elif use_udp == "n":
        tmp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        tmp.sendto(b"shutdown_udp", (UDP_IP, UDP_PORT))
        tmp.close()
        # this step is making a temporary socket and sending shutdown message to the server,
        # and that for skipping this part of the code.
except Exception as e:
# Catching general exceptions, as UDP errors are different from TCP since there's no connection in UDP
    print("UDP error", e)
finally:
    if udp_client:  # Only close if it was created
        udp_client.close()
#================================================================================================================



#================================================================================================================
#                       4. Add error handling for cases where the server is not running.
#                              error handling added to the previous code's tasks.
#================================================================================================================



#================================================================================================================
#    2.1 Persistent Chat: Modify client and server to exchange multiple messages until the client types exit.
#================================================================================================================
try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # creating the client's socket object using TCP.

    client_socket.connect(('127.0.0.1', 65433))
    # connect() method to initiate the TCP connection to the server.

    choice = input("Start multi-message session? (y/n): ").strip().lower()
    client_socket.sendall(choice.encode())
    # asking the user if he wants to start a multi-message session and sending the reply to the server.

    if choice == 'y':
        print("Server accepted. Start chatting (type 'exit' to quit).")
        while True:
            msg = input("Enter message: ")

            client_socket.sendall(msg.encode())
            # .encode() converts the string msg into bytes.


            if msg.strip().lower() == "exit":
                # If the user types exit, we break the loop after sending it.
                print("Sending 'exit' signal. Shutting down.")
                break
                # Exit the loop


            data = client_socket.recv(1024).decode()
            print("Server says:", data)
            # Wait for the server's reply

    else:
        # if the user doesn't want to start a multi-message session
        print("You chose NO. Shutting down.")

except ConnectionRefusedError:
    print("Connection refused. The server isn't running.")
    exit(1)
except ConnectionResetError:
    print("Connection reset. The server stopped running.")
    exit(1)
finally:
    # The 'finally' block always runs.
    print("Closing connection.")
    client_socket.close()
    # Closes the client's socket, sending a FIN packet.
#================================================================================================================
