n = int(input('Enter a number: '))
find_digit = int(input('Enter a digit: '))
found = 0

if (find_digit > 9 or find_digit < 0) and (n < 0) :
    print('Invalid number.')
    print('Invalid digit.')
elif n < 0 :
    print('Invalid number.')
elif find_digit > 9 or find_digit < 0 :
    print('Invalid digit.')

else :

    while True :
        if n == 0 :
            break
        temp_n = n % 10
        n//=10
        if ( find_digit // temp_n) == 1 and ( find_digit % temp_n) == 0:
            found += 1
    if found == 1 :
        print(f'Digit {find_digit} occurs {found} time.')
    elif found > 1 or found == 0:
        print(f'Digit {find_digit} occurs {found} times.')