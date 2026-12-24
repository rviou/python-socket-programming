import socket
import ssl

#================================================================================================================
#             2.5 Security Extension: Wrap sockets with Python ssl for encrypted communication.
#================================================================================================================
HOST = '127.0.0.1'
PORT = 65440

ssl_ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
# Create an SSLContext for the server

try:
#check if cert.pem and key.pem exist in the current directory
    ssl_ctx.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
except FileNotFoundError:
    print("[Error] cert.pem or key.pem not found. Please generate them first.")
    exit(1)

ssl_srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ssl_srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
ssl_srv.bind((HOST, PORT))
ssl_srv.listen()
print(f"SSL/TCP (Persistent Chat) listening on {HOST}:{PORT}...")

conn_plain, addr = ssl_srv.accept()
# The server will accept one client

conn_ssl = None
# Flag for finally block
try:

    conn_ssl = ssl_ctx.wrap_socket(conn_plain, server_side=True)
    # Wrap the plain socket to create a secure socket.
    print(f"SSL connected by {addr}")

    while True:

        data = conn_ssl.recv(1024)
        # Receive data from the secure socket
        if not data:
            print(f"[CLIENT {addr}] Disconnected suddenly.")
            break

        msg = data.decode()
        print(f"[Client {addr}] says: {msg}")

        if msg.strip().lower() == "exit":
            print(f"[CLIENT {addr}] Sent 'exit'.")
            break

        conn_ssl.sendall(b"Message received (SSL/TCP)")
        # Send reply over the secure socket

except Exception as e:
    # This catches SSL handshake errors or connection resets
    print(f"[SSL Error] Error with {addr}: {e}")
finally:
    if conn_ssl:
        conn_ssl.close()
        # Close the secure socket
    else:
        conn_plain.close()
        # Or the plain one if wrapping failed
    print(f"[CONNECTION CLOSED] Connection with {addr} is closed.")

ssl_srv.close()
# Close the main listening socket
print("\n[MAIN] Client session finished. Server is shutting down.")
#================================================================================================================
