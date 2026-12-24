# Socket Programming with Python: TCP, UDP and TLS

A set of client-server programs written with Python's `socket` module. It starts with a simple TCP exchange and builds up to a multi-threaded server and an encrypted chat over TLS, with a small Tkinter interface to run the tasks.

Individual course project by **Ruba Ali Mahdi** for Computer Networking and Protocols (CYB253), Cybersecurity, Taibah University.

## The idea

Each step adds one networking concept to the one before it:

| Step | What it shows | Folder |
|---|---|---|
| 1 | TCP client sends 3 messages and gets a reply to each | `cli/1_core_tasks` |
| 2 | Server listens on `0.0.0.0` so another machine on the network can connect | `cli/1_core_tasks` |
| 3 | The same exchange over UDP, with no connection | `cli/1_core_tasks` |
| 4 | Error handling when the server is off or stops suddenly | all clients |
| 2.1 | Persistent chat until the client types `exit` | `cli/1_core_tasks` |
| 2.2 | Sequential server: one client after another | `cli/2_sequential_clients` |
| 2.3 | Concurrent server: one thread per client | `cli/3_concurrent_clients` |
| 2.4 | Simple message format, `USERNAME: message` | `cli/3_concurrent_clients` |
| 2.5 | TCP socket wrapped with TLS | `cli/4_tls_chat` |
| Bonus | Graphical control panels for the server and client | `gui` |

## Network design

```mermaid
flowchart LR
    C1[Client] -- "TCP 65432: 3 messages" --> S[Server]
    C2[Client on the same network] -- "TCP 65433: LAN test" --> S
    C3[Client] -- "UDP 65434: no connection" --> S
    C4[Clients, one at a time] -- "TCP 65400: sequential" --> S
    C5[Clients, at the same time] -- "TCP 65402: one thread each" --> S
    C6[Client] -- "TLS over TCP 65440" --> S
```

The persistent chat (2.1) also uses TCP 65433, after the LAN test has finished. Everything runs on `127.0.0.1` except the LAN test server, which listens on all interfaces.

## Tools

- Python 3 standard library only: `socket`, `threading`, `ssl`, `tkinter`
- OpenSSL, to generate the self-signed certificate
- PyCharm

## How to run

You need Python 3. There is nothing to install with `pip`. Run every command from the main folder of the repository, and always start the server first.

**Command-line programs** (use two terminals):

```bash
python cli/1_core_tasks/server.py    # terminal 1
python cli/1_core_tasks/client.py    # terminal 2
```

Replace `1_core_tasks` with any other folder in `cli/`. For the concurrent server, open several clients at once.

**TLS chat:** create your own certificate and key first. They are not included here because a private key should never be published.

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem -days 365 -subj "/CN=127.0.0.1"
```

**Graphical version:**

```bash
python gui/server_gui.py    # terminal 1
python gui/client_gui.py    # terminal 2
```

Choose the same task in both windows, server first.

**From another machine:** in step 2 of `cli/1_core_tasks/client.py`, replace `127.0.0.1` with the server's local IP address. Use a network you trust.

## Screenshots

**Server and client control panels: TCP, then UDP**

![Server and client windows showing three TCP messages followed by three UDP packets](screenshots/gui.png)

**TCP and UDP in the terminal** (server on the left, client on the right)

![Terminal output of the TCP and UDP tasks](screenshots/tcp_udp_terminal.png)

**TLS chat in the terminal**

![Terminal output of a chat over TLS](screenshots/tls_terminal.png)

## What I learned

- How TCP and UDP differ in practice: TCP sets up a connection and delivers data reliably and in order, while UDP just sends packets with less overhead.
- Why a sequential server makes other clients wait, and how giving each client a thread solves that.
- How to wrap a TCP socket with TLS so the messages are encrypted on the network.
- How to handle a server that is not running or that stops in the middle of a session.

## Known limitations

This is a learning project, not production software.

- The TLS client does not verify the server's certificate, because the certificate is self-signed. Traffic is encrypted, but the client cannot prove who the server is, so a man-in-the-middle attack is still possible.
- Messages have no length header, so each program assumes one `recv(1024)` is one full message.
- On Linux, the persistent chat (2.1) can fail with "Address already in use", because it reuses port 65433 right after the LAN test. The project was developed on Windows.
- In the graphical version, the "Sequential" option also uses a thread per client. The real sequential server is in `cli/2_sequential_clients`.
