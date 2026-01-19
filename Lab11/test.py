#          P
#        y P y
#      t y P y t
#    h t y P y t h
#  o h t y P y t h o
#n o h t y P y t h o n

#get string input
#put into list
#build a pyrimid
#where as the row = length of the input
#spaces align as = length of input -2 
#spaces decrease by 2 as row increase
#the first letter is always at the center of pyrimid
#letter is added on left and right at same time
#added number letter is the second letter of the input
# the number of letter is increased as the row increases
# n = input()
# word_ls = list(n)
# length = len(word_ls)
# spaces = (length - 1) * 2

# for row in range(length):
#     print(' ' * spaces, end='')
#     for i in range(row, -1, -1):
#         print(word_ls[i], end=' ')
#     for i in range(1, row + 1):
#         print(word_ls[i], end=' ')
#     print()
#     spaces -= 2
