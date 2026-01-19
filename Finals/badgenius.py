original_message = input()
msg = []
encoder = input()
enc_dicy = {}
decode_key = input()
dc_mssg = ""


for char in original_message:
    if char not in msg and char != " ":
        msg.append(char)

for i in range(len(msg)) :
    enc_dicy[encoder[i]] = msg[i]

for char in decode_key :
    if char in enc_dicy :
        dc_mssg += enc_dicy[char]
    elif char not in enc_dicy or char == " " :
        dc_mssg += char

print(dc_mssg)