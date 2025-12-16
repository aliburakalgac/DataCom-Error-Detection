import zlib

def calculate_parity(data):
    
    binary_data = ''.join(format(ord(i), '08b') for i in data)
    count_ones = binary_data.count('1')
    return "1" if count_ones % 2 != 0 else "0"

def calculate_2d_parity(data):

    if not data: return "0:0"
    matrix = [format(ord(c), '08b') for c in data]
    
    row_parities = []
    for row in matrix:
        if row.count('1') % 2 != 0:
            row_parities.append('1')
        else:
            row_parities.append('0')
            
    col_parities = []
    for col_idx in range(8):
        count = 0
        for row in matrix:
            if row[col_idx] == '1':
                count += 1
        
        if count % 2 != 0:
            col_parities.append('1')
        else:
            col_parities.append('0')
            
    return "".join(row_parities) + ":" + "".join(col_parities)

def calculate_crc(data):

    crc_val = zlib.crc32(data.encode())
    return f"{crc_val & 0xffffffff:08X}"

def get_control_info(data, method):

    if method == "PARITY":
        return calculate_parity(data)
    elif method == "2DPARITY":
        return calculate_2d_parity(data)
    elif method == "CRC":
        return calculate_crc(data)
    else:
        return "UNKNOWN_METHOD"

def check_integrity(data, method, incoming_hash):

    calculated_hash = get_control_info(data, method)
    
    if calculated_hash == incoming_hash:
        return True, calculated_hash
    else:
        return False, calculated_hash