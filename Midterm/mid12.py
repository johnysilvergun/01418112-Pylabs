#Throw 2 dice (Each have 1-6 Faces)
#IF the sum of dice face == 7 or 11 IN FIRST ROUND >> WIN
#IF the sum of dice is 2 or 3 or 12 IN FIRST ROUND >> LOOSE
#IF the sum of dice is 4  5, 6, 8, 9 or 10 IN FIRST ROUND
#THE POINT will be set as TARGET POINT
#TO WIN you must MATCH THE TARGET POINT
#IF the SUM is 7 >>> LOOSE
target_points = 0
count = 0
while True :
    total = 0
    dice_face = int(input())
    dice_face2 = int(input())
    count += 1
    total = dice_face + dice_face2
    if (dice_face <= 0 or dice_face2 <= 0 ) or (dice_face >6 or dice_face2 >6 ) :
        print('ERROR')
        total = 0
        count -= 1
    else :
        if total == target_points :
            print(f'{count} {total} W')
            break
        elif total == 7 and target_points > 0 : 
            print(f'{count} {total} L')
            break
        elif total == 7 and count > 1 : 
            print(f'{count} {total} L')
            break
        elif (total == 7 or total == 11) :
            print(f'{count} {total} W')
            break
        elif (total == 2 or total == 3 or total == 12) :
            print(f'{count} {total} L')
            break
        elif (total == 4 or total == 5 or total == 6 or total == 8 or total == 9 or total == 10) and count > 0:
            if target_points == 0 :
                target_points = total
            elif target_points > 0 :
                target_points = target_points
    print(f'TOTAL POINTS IS : {total}')
    print(f'TARGET POINTS IS : {target_points}')

