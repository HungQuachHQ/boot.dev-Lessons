def get_server_size_in_bits(binary_string):
    bytes = int(binary_string, 2)
    bits = bytes * 8
    return bits