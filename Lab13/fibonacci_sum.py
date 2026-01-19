# n = int(input())
# mode = str(input()).lower().strip()
# c = 0
# error_flag = False
# res = 1
# a = 1
# arr = []
# arr2 = []


# if n < 0 or (mode != "e" and mode != "o"):
#     error_flag = True

# if n == 0 or n == 1:
#     arr2.append(1)
# elif n > 1 :
#     while c <= n :
#         if c == 0 :
#             arr.append(1)
#         elif c == 1 :
#             arr.append(1)
#         else :
#             a, res = 1, 1  
#             arr = [a] * min(n + 1, 2)
#         for i in range(2, n + 1) :
#                 a, res = res, a + res
#                 arr.append(res)
#         c += 1

#     for i in range(len(arr)) :
#         is_even_index = (i % 2 == 0)
#         if mode == "e" and is_even_index:
#             arr2.append(arr[i])
#         elif mode == "o" and not is_even_index:
#             arr2.append(arr[i])

# if error_flag :
#     print("ERROR")
# else :
#     print(sum(arr2))

# n = int(input())
# mode = str(input()).lower().strip()
# error_flag = False
# arr2 = []
# arr = []

# if n < 0 or (mode != "e" and mode != "o"):
#     error_flag = True

# def fibb(n) :
#     a, res = 1, 1  
#     arr = [a] * min(n + 1, 2)
#     for _ in range(2, n + 1):
#         a, res = res, a + res
#         arr.append(res)
#     return arr

# if not error_flag :
#     if n == 0 :
#         if mode == "e" :
#             arr2.append(1)
#     elif n >= 1 :
#         fibb(n)
#     if mode == "e":
#         for i in range(len(arr)):
#             if i % 2 != 0:
#                 arr[i] = 0
#     elif mode == "o":
#         for i in range(len(arr)):
#             if i % 2 == 0:
#                 arr[i] = 0
# if error_flag :
#     print("ERROR")
# else :
#     print(sum(arr))



n = int(input())
mode = str(input()).lower().strip()
c = 0
error_flag = False
res = 1
a = 1
arr = []
arr2 = []


if mode not in ["e", "o"]:
    error_flag = True
elif n < 0 :
    error_flag = True
elif n == 0 or n == 1:
    pass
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
