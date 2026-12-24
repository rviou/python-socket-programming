import socket
import threading

#================================================================================================================
#          2.3 Concurrent Clients (Threads/Async): Implement a multi-threaded or asyn chronous server
#                              to handle multiple clients simultaneously.
#================================================================================================================
HOST = '127.0.0.1'  # Listen on localhost
PORT = 65402  # Port for this task


# This function will be run by each client in its own thread
def handle_client(conn, addr):
# This function will be run by each client in its own thread
    # conn is the client's socket, addr is (IP, port)
    print(f"[NEW CONNECTION] {addr} connected.")

    try:
        while True:
        # Loop for handling multiple messages from a single client
            data = conn.recv(1024)
            if not data:
                # If data is empty, client disconnected suddenly
                print(f"[CLIENT {addr}] Disconnected suddenly.")
                break

            message = data.decode()
            # Decode bytes to string


            username, msg_body = message.split(":", 1)
            # Split the message into username and message body (task 2.4)

            username = username.strip()
            msg_body = msg_body.strip()
            # .strip() removes any extra spaces

            print(f"[{username}] says: {msg_body}")

            if msg_body.lower() == "exit":
                print(f"[{username}] Sent 'exit'. Closing their connection.")
                break

            conn.sendall(f"Message received".encode())
            # Send a reply back to the client

    except Exception as e:
        # Catch any errors related to the client
        print(f"[Error] Error with {addr}: {e}")
    finally:
        conn.close()  # Close *this* client's socket
        print(f"[CONNECTION CLOSED] Connection with {addr} is closed.")


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Good practice
server_socket.bind((HOST, PORT))
server_socket.listen()
print(f"Server (Concurrent, Infinite) is listening on {HOST}:{PORT}...")

while True:
# loop for handling multiple clients at the same time
    print(f"\n[MAIN THREAD] Waiting for a new client connection...")

    conn, addr = server_socket.accept()
    # accept() blocks only the main thread, waiting for a new client

    client_thread = threading.Thread(target=handle_client, args=(conn, addr))
    # Create a new Thread object
    # target=handle_client: The function this thread will run
    # args=(conn, addr): The arguments to pass to that function

    client_thread.start()
    # .start() tells the thread to begin running the function

    print(f"[MAIN THREAD] Started a new thread for {addr}.")

#================================================================================================================

#================================================================================================================
#                         2.4 Custom Protocol: Define a format USERNAME: message
#                                 added to the previous code's tasks.
#================================================================================================================
