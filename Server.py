import socket
import threading
import os

os.system('')

SERVER_IP = '0.0.0.0'  
SERVER_PORT = 8888
clients = set()

def receive_messages(server_socket):
    while True:
        try:
            data, addr = server_socket.recvfrom(1024)
            raw_message = data.decode('utf-8')
            
            if addr not in clients:
                clients.add(addr)
            
            formatted_msg = f"{addr[0]}#{addr[1]}>{raw_message}"
            
            # format msg
            print(f"\r\033[K{formatted_msg}")
            print("Server> ", end="", flush=True)
            
            for client in list(clients):
                if client != addr:
                    try:
                        server_socket.sendto(formatted_msg.encode('utf-8'), client)
                    except:
                        clients.remove(client)
        except ConnectionResetError:
            continue
        except Exception:
            continue

def send_messages(server_socket):
    while True:
        try:
            msg = input()
            if msg:
                full_msg = f"Server>{msg}"
                # timpa baris input
                print(f"\033[A\r\033[K{full_msg}")
                
                for client in list(clients):
                    try:
                        server_socket.sendto(full_msg.encode('utf-8'), client)
                    except:
                        clients.remove(client)
            print("Server> ", end="", flush=True)
        except (KeyboardInterrupt, SystemExit):
            print("\nServer dihentikan.")
            break

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((SERVER_IP, SERVER_PORT))
    
    print(f"=== SERVER CHATROOM | PORT: {SERVER_PORT} ===")
    print("Server> ", end="", flush=True)

    t_recv = threading.Thread(target=receive_messages, args=(server_socket,))
    t_recv.daemon = True
    t_recv.start()

    send_messages(server_socket)

if __name__ == "__main__":
    main()