def hex_to_binary(hex_str):
    return bin(int(hex_str, 16))[2:].zfill(len(hex_str*4))

def hex_to_char(hex_str):
    if hex_str == "09": return "0"
    if hex_str == "20": return "1"
    if hex_str == "0a": return "\n"
    return 

binary_output = ""

hex_strs = []
mapping = {}
with open("whitespaces_xxd.txt", "r+") as hex_file:
    file = "".join(hex_file.readlines())
    hex_strs = file.split()

    for i in hex_strs:
        mapping[i[:2]] = hex_to_binary(i[:2])
        mapping[i[2:]] = hex_to_binary(i[2:])
        
    
    for i in hex_strs:
        binary_output += hex_to_char(i[:2])                        
        binary_output += hex_to_char(i[2:])
            
        

def write_to_file(content):
    with open("decrypted_binary.txt", "w") as output:
        output.write(content)
        
print(mapping)
    
# 09: tab
# 20: space
# 0a: line

decrypted_msg_bytes = ""
bit_counter = 0
for char in binary_output:
    if char == "\n":
        decrypted_msg_bytes += " 00001010"
        continue
    
    if bit_counter == 8:
        decrypted_msg_bytes += " "
        bit_counter = 0
    else:
        decrypted_msg_bytes += char
    bit_counter += 1
    

write_to_file(decrypted_msg_bytes)

# ===========================================================================================
# ===========================================================================================

# IMPORTANT: once you get the binary file output, go to any websites that converts binary to ASCII, copy paste that file and see the decrypted message

# ===========================================================================================
# ===========================================================================================












