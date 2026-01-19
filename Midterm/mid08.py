#count from start date to set point of distance Ex: day 4 to next 30 days that is 26 days apart
#so what is that 26th day from day 4?
#a week is 7 days
#so set sunday (0) - Saturday(6)
#devide the 26 by 7 and count the remainings
# which is 21 R 5 
#so the 5th day is Friday
# Sunday = 0 Monday = 1 Tuesday = 2 Wednesday = 3 Thursday = 4 Friday = 5 Saturday = 6

start_day = str(input())

dist = int(input())
if  (dist < 1 or dist > 31) or (start_day != 'Sunday' and start_day != 'Monday' and start_day != 'Tuesday' and start_day != 'Wednesday'and start_day != 'Thursday'and start_day != 'Friday'and start_day != 'Saturday'):
    print('ERROR')
else :
    day_point_start = 0
    if start_day == 'Sunday' :
        day_point_start = 0
    elif start_day == 'Monday' :
        day_point_start = 1
    elif start_day == 'Tuesday' :
        day_point_start = 2
    elif start_day == 'Wednesday' :
        day_point_start = 3
    elif start_day == 'Thursday' :
        day_point_start = 4
    elif start_day == 'Friday' :
        day_point_start = 5
    elif start_day == 'Saturday' :
        day_point_start = 6



    predict = (dist+(day_point_start-1))%7 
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
