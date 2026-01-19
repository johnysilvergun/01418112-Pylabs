#รับวันที่สองวัน โดยรูปแบบคือ วัน-เดือน
#เครื่องหมาย "-" คั่นกลาง
#อาจมี 0 นำหน้า

#รับวันที่ เป็นวันอาทิตย์แรก ของ เดือนมกราคม 
#พิมพ์จำนวนวันอาทิตย์ที่อยู่ในช่วงของวันที่สองวันข้างต้น
#กำหนดให้เดือนกุมภาพันธ์มี 28 วัน

c = 0 
days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
calendar = []
while c < 2 :
    daymonth = input().split("-")
    calendar.append(daymonth)
    c += 1

sunday_start = int(input())
day_error = False
month_error = False


if int(calendar[0][1]) < 1 or int(calendar[0][1]) > 12 :
    month_error = True
if int(calendar[0][0]) < 1 or int(calendar[0][0]) > 31 :
    day_error = True
if int(calendar[1][1]) < 1 or int(calendar[1][1]) > 12 :
    month_error = True
if int(calendar[1][0]) < 1 or int(calendar[1][0]) > 31 :
    day_error = True

def day_of_year(d_str, m_str):
    d = int(d_str)
    m = int(m_str)
    return sum(days_in_month[:m-1]) + d

day1 = day_of_year(calendar[0][0], calendar[0][1])
day2 = day_of_year(calendar[1][0], calendar[1][1])
start = min(day1, day2)
end = max(day1, day2)
count = 0

total_days = sum(days_in_month)
while sunday_start <= total_days:
    if start <= sunday_start <= end:
        count += 1
    sunday_start += 7


if month_error :
    print("Wrong Month")
    if day_error :
        print("Wrong Day")
elif day_error: 
    print("Wrong Day")
else :
    print(count)