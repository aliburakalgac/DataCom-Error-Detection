import socket
from algorithms import get_control_info

HOST = '127.0.0.1'
SERVER_PORT = 5000 

def start_sender():
    print(f"--- CLIENT 1 STARTED ---")
    
    while True:
        text = input("\nEnter text to send (Type 'Q to quit): ")
        if text.lower() == 'Q': break
        
        print("Methods: [1] Parity  [2] 2D Parity  [3] CRC")
        choice = input("Select Method (1, 2 or 3): ")
        
        if choice == '1':
            method = "PARITY"
        elif choice == '2':
            method = "2DPARITY"
        elif choice == '3':
            method = "CRC"
        else:
            method = "CRC"
        
        ctrl_info = get_control_info(text, method)
        
        packet = f"{text}|{method}|{ctrl_info}"
        
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((HOST, SERVER_PORT))
                s.sendall(packet.encode())
                print(f"Packet Sent: {packet}")
                print(f"> Method: {method}")
                print(f"> Control Code: {ctrl_info}")
        except ConnectionRefusedError:
            print("ERROR: Server is not running.")

if __name__ == "__main__":
    start_sender()