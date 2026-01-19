
import math
n = int(input())
c = 0
ls = []
dist = 0
while c < n :
    num = int(input())
    ls.append(num)
    c += 1
ls.sort()
mini_dist = math.inf

for i in range(1,len(ls)) :
    dist = ls[i]-ls[i-1]
    if dist <= mini_dist :
        mini_dist = dist

for i in range(1,len(ls)) :
    dist = ls[i]-ls[i-1]
    if dist == mini_dist :
        print(ls[i-1],ls[i])


