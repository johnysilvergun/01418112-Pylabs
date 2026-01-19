target = int(input("Enter a target (4-digit integer): "))
guess = int(input("Enter your guess (4-digit integer): "))
tempTGT = target
tempGuess = guess
positions_correct = 0
digits_correct = 0
i = 1
j= 1
while j <= 1000:
    if (target // j) % 10 == (guess // j) % 10:
        positions_correct += 1
    j *= 10
if positions_correct == 4:
    print("Congratulations, you just mastered my mind!!")
else:
    x = 1
    while x <= 1000:
        target_digit = (tempTGT // x) % 10
        y = 1
        found_digit = False
        while y <= 1000 and not found_digit:
            guess_digit = (tempGuess // y) % 10
            if target_digit == guess_digit:
                digits_correct += 1
                found_digit = True
                #หารออก
                tempGuess = (tempGuess//(y*10))*(y*10)+(tempGuess % y)
                tempTGT = (tempTGT//(x*10))*(x*10)+(tempTGT % x)
            #ทำหลักต่อไป
            y *= 10
        x *= 10
    digits_correct = digits_correct - positions_correct if digits_correct >= positions_correct else 0
    if positions_correct == 4:
        print("Congratulations, you just mastered my mind!!")
    else:
        pos_str = ""
        if positions_correct == 0:
            pos_str = "No positions correct"
        elif positions_correct == 1:
            pos_str = "One position correct"
        elif positions_correct == 2:
            pos_str = "Two positions correct"
        elif positions_correct == 3:
            pos_str = "Three positions correct"
        elif positions_correct == 4:
            pos_str = "Four positions correct"
        digit_str = ""
        if digits_correct == 0:
            digit_str = "no digits correct"
        elif digits_correct == 1:
            digit_str = "one digit correct"
        elif digits_correct == 2:
            digit_str = "two digits correct"
        elif digits_correct == 3:
            digit_str = "three digits correct"
        elif digits_correct == 4:
            digit_str = "four digits correct"
        
        
        print(f"{pos_str}, {digit_str}")