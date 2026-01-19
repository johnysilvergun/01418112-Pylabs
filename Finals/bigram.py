word = input()
word = word.lower()
bigram = []
for i in range(len(word)-1):
    bigram.append(word[i:i+2])
bigram.sort()
remove_dupelicate = []
for i in bigram :
    if i not in remove_dupelicate :
        remove_dupelicate.append(i)
bigram = remove_dupelicate
bigram.sort()
for char in bigram :
    print(char)