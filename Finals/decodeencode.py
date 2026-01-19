original_word = input()
original_word = original_word.replace(" ","")
original_password = input()
encoded = input()
decoded = ""
for word in encoded :
    if word in original_password :
        index = original_password.find(word)
        decoded += original_word[index]
    else :
        decoded += word
print(decoded)
