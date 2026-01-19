word = input()
new_word = word.split()
no = ["for", "and", "with", "of" ]
fixed = []
for i in new_word : 
    if i not in no :
        fixed.append(i.capitalize())
    else :
        fixed.append(i)

print(" ".join(fixed))