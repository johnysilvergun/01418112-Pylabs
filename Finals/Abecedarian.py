word = input().lower()
count = 1

for letters in range(1,len(word)) :
    if word[letters] <= word[letters-1] :
        break
    else :
        count += 1
if word == "" :
    print("0")
else:
    print(count)
