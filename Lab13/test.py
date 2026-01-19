n = int(input())
mode = str(input()).lower()
c = 0
error_flag = False
res = 1
a = 1
arr = []
arr2 = []


if n == 0 or n == 1:
    if mode not in ["e", "o"]:
        error_flag = True
    arr2.append(1)
elif n > 1 :
    while c <= n :
        if c == 0 :
            arr.append(1)
        elif c == 1 :
            arr.append(1)
        else :
            a, res = res, a + res
            arr.append(res)
        c += 1
    
    for i in range(len(arr)) :
        if mode == "e" :
            if i % 2 == 0 :
                arr2.append(arr[i])
        elif mode == "o" :
            if i % 2 > 0 :
                arr2.append(arr[i])
        else : 
            error_flag = True
            break
else :
    error_flag = True
    
if error_flag :
    print("ERROR")
else :
    print(sum(arr2))