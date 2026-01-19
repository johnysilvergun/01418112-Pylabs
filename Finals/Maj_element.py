n = int(input())
store = {}
c = 0
maj = n//2
big = "0"

while c < n :
    thing = input()
    if thing not in store :
        store[thing] = 1
    else :
        store[thing] += 1
    c += 1

for m in store :
    if store[m] > maj :
        big = m


print(big)