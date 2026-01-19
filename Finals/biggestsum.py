number = [] 

while True :
    n = int(input())
    if n == 0 :
        break
    number.append(n)

summ =  number[0]

for i in range(len(number)) :
    for j in range(i,len(number)) :
        point = sum(number[i:j+1:])
        if point > summ :
            summ = point

print(summ)