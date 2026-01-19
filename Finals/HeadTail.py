word = input()
turn = int(input())

if len(word) != 0 :
    turn = turn % len(word)
front = word[:-turn]
back = word[-turn:]

print(back+front)


# if len(word) != 0 :