#count from start date to set point of distance Ex: day 4 to next 30 days that is 26 days apart
#so what is that 26th day from day 4?
#a week is 7 days
#so set sunday (0) - Saturday(6)
#devide the 26 by 7 and count the remainings
# which is 21 R 5 
#so the 5th day is Friday
start_day = int(input())
dist = int(input())
if  dist < 1 or dist > 31 or start_day > 7 or start_day < 1:
    print('ERROR')
else :
    predict = (dist-start_day)%7 
    if predict == 0 :
        print('Sunday')
    elif predict == 1 :
        print('Monday')
    elif predict == 2 :
        print('Tuesday')
    elif predict == 3 :
        print('Wednesday')
    elif predict == 4 :
        print('Thursday')
    elif predict == 5 :
        print('Friday')
    elif predict == 6 :
        print('Saturday')
