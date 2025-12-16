import socket
import random

HOST = '127.0.0.1'
LISTEN_PORT = 5000
DEST_PORT = 6000

def bit_flip(text):
    if not text: return text
    byte_array = bytearray(text.encode())
    idx = random.randint(0, len(byte_array) - 1)
    bit_pos = random.randint(0, 7)
    byte_array[idx] ^= (1 << bit_pos)
    return byte_array.decode('latin-1')

def char_substitution(text):
    if len(text) == 0: return text
    text_list = list(text)
    idx = random.randint(0, len(text) - 1)
    text_list[idx] = 'X'
    return "".join(text_list)

def inject_error(content):
    if random.choice([True, False]):
        return content, "NONE"
    
    error_type = random.choice(["BIT_FLIP", "CHAR_SUB"])
    if error_type == "BIT_FLIP":
        return bit_flip(content), "BIT_FLIP"
    elif error_type == "CHAR_SUB":
        return char_substitution(content), "CHAR_SUB"
    return content, "NONE"

def start_server():
    print(f"--- SERVER STARTED ---")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_listen:
        s_listen.bind((HOST, LISTEN_PORT))
        s_listen.listen()
        
        while True:
            conn, addr = s_listen.accept()
            with conn:
                packet = conn.recv(1024).decode()
                if packet and "|" in packet:
                    content, method, ctrl = packet.split("|")
                    print(f"\n[PACKET RECEIVED]: {content}")
                    
                    corrupted_content, error_log = inject_error(content)
                    
                    if error_log != "NONE":
                        print(f"ERROR INJECTED ({error_log})")
                        print(f" Old: {content} > New: {corrupted_content}")
                    else:
                        print("Packet transmitted cleanly")
                    
                    new_packet = f"{corrupted_content}|{method}|{ctrl}"
                    
                    try:
                        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_send:
                            s_send.connect((HOST, DEST_PORT))
                            s_send.sendall(new_packet.encode())
                    except:
                        print("Error: Could not reach Client 2.")

if __name__ == "__main__":
    start_server()