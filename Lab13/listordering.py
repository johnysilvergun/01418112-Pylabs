
def check_order(l):
    if len(l) == 0 :
        print("The list is empty.")
    else :
        non_increasing = True
        non_decreasing = True
        for i in range(len(l)-1) :
            if l[i] < l[i+1] :
                non_increasing = False
            if l[i] > l[i+1] :
                non_decreasing = False
        if non_increasing and non_decreasing :
            print("The list is in non-increasing and non-decreasing order.")
        elif non_increasing :
            print("The list is in non-increasing order.")
        elif non_decreasing :
            print("The list is in non-decreasing order.")
        else :
            print("The list is in random order.")

l = []

while True :
    n = int(input("Enter a number (-1 to end): "))
    if n == -1 :
        break
    elif n < 0 or n > 100 :
        print("Number is out of range.")
        continue
    else :
        l.append(n)


print("-----")
print("Original list:")
print(l)
check_order(l)
