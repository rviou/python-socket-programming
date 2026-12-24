import socket
import ssl

#================================================================================================================
#             2.5 Security Extension: Wrap sockets with Python ssl for encrypted communication.
#================================================================================================================
HOST = '127.0.0.1'
PORT = 65440


ssl_ctx = ssl.create_default_context()
# Create a default SSLContext for client
# 2. Disable verification (ONLY for testing self-signed certs)
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

sslsocket = None
# Flag for the 'finally' block
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sslsocket = ssl_ctx.wrap_socket(sock, server_hostname="localhost")
    # Wrap the socket before connecting

    sslsocket.connect((HOST, PORT))
    # Connect using the secure socket
    print(f"Connected to SSL/TCP {HOST}:{PORT}")
    print("Start chatting (type 'exit' to quit).")

    while True:
        msg = input("Enter message: ")
        sslsocket.sendall(msg.encode())
        # Send data over the secure socket

        if msg.strip().lower() == "exit":
            print("Sending 'exit', closing connection.")
            break


        resp = sslsocket.recv(1024).decode()
        # Receive reply from the secure socket
        print("SSL server says:", resp)

except Exception as e:
    # This will catch ConnectionRefusedError or SSL errors
    print(f"[Error] An error occurred: {e}")
    exit(1)
finally:
    if sslsocket:
        sslsocket.close()
        # Close the secure socket
    print("Connection closed.")
#================================================================================================================
