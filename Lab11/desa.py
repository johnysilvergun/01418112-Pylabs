def fibo(n):
    if n <= 0:
        return 0
    elif n == 1 or n == 2:
        return 1
    a = 1
    b = 1
    count = 2
    while count < n:
       a, b = b, a + b
       count += 1
    return b
n = int(input("Enter n: "))
print("fibo({:d}) = {:d}" .format(n,fibo(n)) )
# print("Alternating Sum from 1 to {:d} is {:d}".format)