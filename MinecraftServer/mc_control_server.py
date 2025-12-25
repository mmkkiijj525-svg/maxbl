import socket
import subprocess
import os
import threading

HOST = "0.0.0.0"
PORT = 8090

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))
SERVER_JAR = "server.jar"

process = None

def start_mc():
    global process
    if process is None:
        os.chdir(SERVER_DIR)
        process = subprocess.Popen([
            "java",
            "-Xms1G",
            "-Xmx4G",
            "-jar",
            SERVER_JAR,
            "nogui"
        ])
        return "Minecraft server started"
    return "Server already running"

def stop_mc():
    global process
    if process:
        process.terminate()
        process = None
        return "Minecraft server stopped"
    return "Server not running"

def handle_client(conn):
    try:
        cmd = conn.recv(1024).decode().strip()
        if cmd == "start":
            res = start_mc()
        elif cmd == "stop":
            res = stop_mc()
        else:
            res = "Unknown command"
        conn.send(res.encode())
    finally:
        conn.close()

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"🟢 Python server listening on port {PORT}")

    while True:
        conn, _ = s.accept()
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()

if __name__ == "__main__":
    main()
