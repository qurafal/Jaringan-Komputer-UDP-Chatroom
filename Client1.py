import socket
import threading
import os

os.system('')

SERVER_IP = '127.0.0.1' 
SERVER_PORT = 8888

def receive_messages(client_socket, client_identity):
    while True:
        try:
            data, addr = client_socket.recvfrom(1024)
            print(f"\r\033[K{data.decode('utf-8')}")
            print(f"{client_identity}> ", end="", flush=True)
        except:
            print("\r\033[K[ERROR] Koneksi terputus dari server.")
            break

def main():
    print("=== UDP CHATROOM ===")
    client_ip = input("Masukkan IP Client Anda: ").strip()
    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    try:
        client_socket.bind((client_ip, 0))
    except Exception as e:
        print(f"\n[Gagal] Tidak bisa menggunakan IP {client_ip}.")
        return

    allocated_port = client_socket.getsockname()[1]
    client_identity = f"{client_ip}#{allocated_port}"

    init_msg = "telah bergabung ke dalam chatroom!"
    client_socket.sendto(init_msg.encode('utf-8'), (SERVER_IP, SERVER_PORT))

    t_recv = threading.Thread(target=receive_messages, args=(client_socket, client_identity))
    t_recv.daemon = True
    t_recv.start()

    print(f"\nBerhasil terhubung sebagai {client_identity}\n")
    print(f"{client_identity}> ", end="", flush=True)

    while True:
        try:
            msg = input()
            if msg:
                if msg.upper() == "EXIT":
                    break
                
                # Cetak ke terminal sendiri secara rapi menimpa input mentah
                local_display = f"{client_identity}>{msg}"
                print(f"\033[A\r\033[K{local_display}")
                
                # Kirim HANYA teks pesannya saja ke server.
                client_socket.sendto(msg.encode('utf-8'), (SERVER_IP, SERVER_PORT))
            
            print(f"{client_identity}> ", end="", flush=True)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()