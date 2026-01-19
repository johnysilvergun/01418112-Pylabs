#get input wi=hich is a full number as n
#get the sum of A and B 
#where as A x B = n and A + B is the least
#Find the numbers that is divisible by n 
#find the total of divisor 
#show the least total
n = int(input())
i = 1

least = 0
most = 0
while i <= n :
    
    if n % i  == 0 :
        total = 0
        b = n // i 
        total = i + b
        if total > most :
            most = total
        elif least == 0 or (total < most and  total < least): # must be less than Most but not Exceed The Least value IE: 12 is less than 21 BUT its not less than 9
            least = total
    i += 1
print (least)