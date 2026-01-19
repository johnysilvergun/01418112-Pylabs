norm = {1:"one", 
        2:"two",
        3:"three",
        4:"four",
        5:"five",
        6:"six",
        7:"seven",
        8:"eight",
        9:"nine",
        10:"ten",
        11:"eleven", 
        12:"twelve", 
        13:"thirteen", 
        14:"fourteen", 
        15:"fifteen", 
        16:"sixteen", 
        17:"seventeen", 
        18:"eighteen", 
        19:"nineteen",
        20:"twenty",
        30:"thirty",
        40:"forty",
        50:"fifty",
        60:"sixty",
        70:"seventy",
        80:"eighty",
        90:"ninety",
        0:"zero"
        }

number = input()
word = ""
special = ["2","3","4","5","6","7","8","9"]
error_flag = False
for i in range(len(number)) :
    if not number[i].isdigit():
        error_flag = True
        break

if len(number) > 3 or len(number) < 1 or error_flag:
    print("ERROR")
else :
    if len(number) == 3 :
        for i in range(len(number)) :
            if i == 0:
                word += f"{norm[int(number[i])]}-hundred"
            if i == 1 and (number[i+1] == "0") and number[i] != "0":
                word += f"-{norm[int(number[i])*10]}"
                break
            elif i == 1 and number[i+1] != "0" :
                if number[i] == "1" :
                    word += f"-{norm[int(number[i]+number[i+1])]}"
                    break
                elif number[i] in special :
                    word += f"-{norm[int(number[i])*10]}-{norm[int(number[i+1])]}"
                    break
                elif number[i] == "0" :
                    word += f"-{norm[int(number[i+1])]}"
                    break


    elif len(number) == 2 :
        for i in range(len(number)) :
            if i == 0 and (number[i+1] == "0"):
                word += f"{norm[int(number[i])*10]}"
                break
            elif i == 0 and (number[i+1] != "0" and number[i] not in special):
                word += f"{norm[int(number[i]+number[i+1])]}"
                break
            elif i == 0 and (number[i]) in special :
                word += f"{norm[int(number[i])*10]}-{norm[int(number[i+1])]}"
                break
    elif len(number) == 1 :
        word += f"{norm[int(number)]}"

if word != "":
    print(word)