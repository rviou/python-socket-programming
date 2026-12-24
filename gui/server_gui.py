import threading
import ssl
import socket
import tkinter as tk
from tkinter import scrolledtext, messagebox


class ServerDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Server Control Panel")
        self.root.geometry("600x500")

        tk.Label(root, text="Network Project Server Manager", font=("Arial", 16, "bold")).pack(pady=10)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Task 1: Simple (3 Msgs)", command=lambda: self.start_server("task1"),
                  bg="#dddddd").grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 2.1: Persistent Chat", command=lambda: self.start_server("task2.1"),
                  bg="#dddddd").grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 2.2: Sequential", command=lambda: self.start_server("task2.2"),
                  bg="#dddddd").grid(row=0, column=2, padx=5, pady=5)

        tk.Button(btn_frame, text="Task 2.3: Concurrent", command=lambda: self.start_server("task2.3"),
                  bg="#dddddd").grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 3: UDP Server", command=lambda: self.start_server("udp"), bg="#ffcccc").grid(
            row=1, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 2.5: SSL Secure", command=lambda: self.start_server("ssl"), bg="#ccffcc").grid(
            row=1, column=2, padx=5, pady=5)

        tk.Button(root, text="Stop Current Server", command=self.stop_server, bg="red", fg="white").pack(pady=10)

        tk.Label(root, text="Server Logs:", font=("Arial", 10)).pack(anchor="w", padx=10)
        self.log_area = scrolledtext.ScrolledText(root, state='disabled', height=15)
        self.log_area.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        self.server_socket = None
        self.running = False
        self.current_task = None

    def log(self, msg):
        self.log_area.config(state='normal')
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.see(tk.END)
        self.log_area.config(state='disabled')

    def stop_server(self):
        self.running = False
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        self.server_socket = None
        self.log("[SYSTEM] Server stopped.")

    def start_server(self, task_type):
        if self.running:
            messagebox.showwarning("Warning", "Stop the current server first!")
            return

        self.running = True
        self.current_task = task_type
        threading.Thread(target=self.run_server_logic, daemon=True).start()

    def run_server_logic(self):
        HOST = '127.0.0.1'

        if self.current_task == "task1":
            PORT = 65432
        elif self.current_task == "task2.1":
            PORT = 65433
        elif self.current_task == "task2.2":
            PORT = 65400
        elif self.current_task == "task2.3":
            PORT = 65402
        elif self.current_task == "udp":
            PORT = 65434
        elif self.current_task == "ssl":
            PORT = 65440

        try:
            if self.current_task == "udp":
                self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                self.server_socket.bind((HOST, PORT))
                self.log(f"[UDP] Server started on {PORT}")
                while self.running:
                    try:
                        data, addr = self.server_socket.recvfrom(1024)
                        msg = data.decode()
                        self.log(f"[UDP Client {addr}]: {msg}")
                        if msg == "shutdown_udp": break
                    except:
                        break
                return

            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((HOST, PORT))
            self.server_socket.listen()
            self.log(f"[{self.current_task.upper()}] Server listening on {PORT}...")

            ssl_ctx = None
            if self.current_task == "ssl":
                try:
                    ssl_ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                    ssl_ctx.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
                except:
                    self.log("[Error] cert.pem/key.pem missing!")
                    return

            while self.running:
                try:
                    self.server_socket.settimeout(1.0)
                    try:
                        conn, addr = self.server_socket.accept()
                    except socket.timeout:
                        continue

                    if self.current_task == "ssl":
                        conn = ssl_ctx.wrap_socket(conn, server_side=True)

                    if self.current_task in ["task2.3", "ssl", "task2.2", "task2.1"]:
                        threading.Thread(target=self.handle_client, args=(conn, addr), daemon=True).start()
                    else:
                        self.handle_client(conn, addr)

                except OSError:
                    break

        except Exception as e:
            self.log(f"[Error] Server crashed: {e}")
        finally:
            self.stop_server()

    def handle_client(self, conn, addr):
        self.log(f"[NEW CONN] {addr} connected.")
        try:
            if self.current_task == "task1":
                for i in range(3):
                    data = conn.recv(1024)
                    if not data: break
                    self.log(f"[{addr}] Msg {i + 1}: {data.decode()}")
                    conn.sendall("Received".encode())

            else:
                while True:
                    data = conn.recv(1024)
                    if not data: break
                    msg = data.decode()
                    self.log(f"[{addr}]: {msg}")

                    if msg.lower() == "exit": break

                    response = f"Ack from {self.current_task}"
                    conn.sendall(response.encode())

        except Exception as e:
            self.log(f"[Error {addr}]: {e}")
        finally:
            conn.close()
            self.log(f"[CLOSED] Connection with {addr} ended.")


if __name__ == "__main__":
    root = tk.Tk()
    ServerDashboard(root)
    root.mainloop()
