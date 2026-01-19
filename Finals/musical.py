note_sequence = input().split(",")
tgt = int(input()) 
b = 7 
index = (tgt - 1) % b
print(note_sequence[index])