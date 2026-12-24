import tkinter as tk
from tkinter import scrolledtext, simpledialog, messagebox
import socket
import threading
import ssl


class ClientDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Client Control Panel")
        self.root.geometry("600x650")

        tk.Label(root, text="Client Operations Manager", font=("Arial", 16, "bold")).pack(pady=10)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Task 1: Simple (3 Msgs)", command=self.run_task_1, width=22, bg="#e1e1e1").grid(
            row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 2.1: Persistent Chat", command=lambda: self.start_chat_task("task2.1"),
                  width=22, bg="#e1e1e1").grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 2.2: Sequential", command=lambda: self.start_chat_task("task2.2"), width=22,
                  bg="#e1e1e1").grid(row=0, column=2, padx=5, pady=5)

        tk.Button(btn_frame, text="Task 2.3: Concurrent", command=lambda: self.start_chat_task("task2.3"), width=22,
                  bg="#e1e1e1").grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Task 3: Send UDP", command=self.run_udp_task, width=22, bg="#ffcccc").grid(row=1,
                                                                                                              column=1,
                                                                                                              padx=5,
                                                                                                              pady=5)
        tk.Button(btn_frame, text="Task 2.5: Secure SSL", command=self.connect_ssl, width=22, bg="#ccffcc").grid(row=1,
                                                                                                                 column=2,
                                                                                                                 padx=5,
                                                                                                                 pady=5)
        tk.Label(root, text="Chat Interface:", font=("Arial", 10, "bold")).pack(anchor="w", padx=10, pady=(15, 0))

        self.chat_display = scrolledtext.ScrolledText(root, state='disabled', height=18)
        self.chat_display.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        input_frame = tk.Frame(root)
        input_frame.pack(padx=10, pady=5, fill=tk.X)

        self.msg_entry = tk.Entry(input_frame)
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.msg_entry.bind("<Return>", lambda e: self.send_msg())

        self.send_btn = tk.Button(input_frame, text="Send", command=self.send_msg, state='disabled', bg="#007bff",
                                  fg="white")
        self.send_btn.pack(side=tk.RIGHT, padx=5)

        tk.Button(root, text="Disconnect / Exit", command=self.disconnect, bg="red", fg="white").pack(pady=10)

        self.client_socket = None
        self.is_connected = False
        self.current_task = None
        self.username = ""

    def log(self, text):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, text + "\n")
        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')

    def run_task_1(self):
        def thread_target():
            try:
                self.log("--- Starting Task 1 ---")
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.connect(('127.0.0.1', 65432))
                self.log("[Connected] Sending 3 messages...")
                for i in range(3):
                    msg = f"Message {i + 1} from Client"
                    s.sendall(msg.encode())
                    self.log(f"Me: {msg}")
                    data = s.recv(1024).decode()
                    self.log(f"Server: {data}")
                s.close()
                self.log("[Finished] Task 1 done.")
            except Exception as e:
                self.log(f"[Connection Error] {e}")

        threading.Thread(target=thread_target).start()

    def start_chat_task(self, task_name):
        if self.is_connected:
            messagebox.showwarning("Warning", "Disconnect current session first!")
            return

        if task_name == "task2.1":
            port = 65433
        elif task_name == "task2.2":
            port = 65400
        elif task_name == "task2.3":
            port = 65402
            self.username = simpledialog.askstring("Username", "Enter your username:")
            if not self.username: return

        self.current_task = task_name

        def thread_target():
            try:
                self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                self.log(f"Connecting to {task_name} on port {port}...")
                self.client_socket.connect(('127.0.0.1', port))

                if task_name == "task2.1":
                    self.client_socket.sendall(b"y")
                    self.log("[System] Sent handshake 'y'")

                self.is_connected = True
                self.log(f"[Connected] You can start chatting.")

                self.root.after(0, lambda: self.send_btn.config(state='normal'))

                while self.is_connected:
                    data = self.client_socket.recv(1024)
                    if not data: break
                    self.log(f"Server: {data.decode()}")
            except Exception as e:
                self.log(f"[Connection Error] {e}")
                self.disconnect()
            finally:
                if self.is_connected: self.disconnect()

        threading.Thread(target=thread_target, daemon=True).start()

    def run_udp_task(self):
        def thread_target():
            try:
                udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                addr = ('127.0.0.1', 65434)
                self.log("--- Sending 3 UDP Messages ---")
                for i in range(3):
                    msg = f"UDP Packet {i + 1}"
                    udp.sendto(msg.encode(), addr)
                    self.log(f"Sent: {msg}")

                udp.sendto(b"shutdown_udp", addr)
                self.log("[System] Sent shutdown signal.")
                udp.close()
            except Exception as e:
                self.log(f"[UDP Error] {e}")

        threading.Thread(target=thread_target).start()

    def connect_ssl(self):
        if self.is_connected: return

        self.current_task = "ssl"

        def thread_target():
            try:
                ssl_ctx = ssl.create_default_context()
                ssl_ctx.check_hostname = False
                ssl_ctx.verify_mode = ssl.CERT_NONE

                raw_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                self.client_socket = ssl_ctx.wrap_socket(raw_sock, server_hostname="localhost")

                self.log("Connecting to SSL Server (65440)...")
                self.client_socket.connect(('127.0.0.1', 65440))

                self.is_connected = True
                self.log("[Secure] Connected securely.")
                self.root.after(0, lambda: self.send_btn.config(state='normal'))

                while self.is_connected:
                    data = self.client_socket.recv(1024)
                    if not data: break
                    self.log(f"SSL Server: {data.decode()}")
            except Exception as e:
                self.log(f"[SSL Error] {e}")
                self.disconnect()

        threading.Thread(target=thread_target, daemon=True).start()

    def send_msg(self):
        if not self.is_connected or not self.client_socket: return

        msg = self.msg_entry.get()
        if not msg: return

        try:
            if self.current_task == "task2.3":
                final_msg = f"{self.username}: {msg}"
            else:
                final_msg = msg

            self.client_socket.sendall(final_msg.encode())
            self.log(f"Me: {msg}")
            self.msg_entry.delete(0, tk.END)

            if msg.lower() == "exit":
                self.disconnect()
        except:
            self.disconnect()

    def disconnect(self):
        self.is_connected = False
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
        self.client_socket = None
        self.root.after(0, lambda: self.send_btn.config(state='disabled'))
        self.log("[System] Disconnected.")


if __name__ == "__main__":
    try:
        root = tk.Tk()
        ClientDashboard(root)
        root.mainloop()
    except Exception as e:
        print(e)
        input("Error occurred. Press Enter...")
