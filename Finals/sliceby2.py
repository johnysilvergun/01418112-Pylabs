seq = input()
n = len(seq)//2

if len(seq) % 2 == 0 :
    left = seq[:n]
    right = seq[n:]
    rev_left = left[::-1]
    rev_right = right[::-1]

    print(rev_left+rev_right)

elif len(seq) % 2 != 0 :
    left = seq[:n]
    right = seq[(n)+1:]
    middl = seq[(n)]
    rev_left = left[::-1]
    rev_right = right[::-1]
    
    print(rev_left+middl+rev_right)
