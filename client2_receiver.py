import socket
from algorithms import check_integrity

HOST = '127.0.0.1'
PORT = 6000

def start_receiver():
    print(f"--- CLIENT 2 STARTED ---")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Listening on: {PORT}...")
        
        while True:
            conn, addr = s.accept()
            with conn:
                data = conn.recv(1024).decode()
                if data and "|" in data:
                    content, method, incoming_hash = data.split("|")

                    is_valid, calc_hash = check_integrity(content, method, incoming_hash)
                    print("-" * 30)
                    print(f"Received Data: {content}")
                    print(f"Method: {method}")
                    print(f"Received Hash: {incoming_hash}")
                    print(f"Calculated Hash: {calc_hash}")
                    
                    if is_valid:
                        print("Status: Data CORRECT")
                    else:
                        print("Status: Data CORRUPTED")
                    print("-" * 30)

if __name__ == "__main__":
    start_receiver()