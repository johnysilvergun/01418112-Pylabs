#บรรทัดแรก เป็นจำนวนกรณีทดสอบ N ชุด (1 <= N <= 100)
#ถัดมา N บรรทัด แต่ละบรรทัดจะระบุไพ่ 5 ใบที่อยู่ถัดไปในกอง 
#ไพ่แต่ละใบสามารถเป็น A, 2, 3, …, 10, J, Q หรือ K คั่นด้วยเว้นวรรค 
#ข้อมูลออก
#สำหรับแต่ละกรณีทดสอบ ให้แสดงคำตอบ 1 บรรทัด
#ไม่เกิน 21 คะแนน ให้แสดงคะแนนรวมนั้น
#กรณีที่คะแนนรวมเกิน 21 คะแนน ให้แสดงว่า “busted”
number = int(input())
c = 0
total_cards = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
strong_card = "A"
mem = []

while c < number :
    cards = input().split(" ")
    points = 0 
    hand_count = 0
    for hand in cards : 
        hand_count += 1
        if hand in ["J", "Q", "K"] :
            points += 10
        elif hand == "A" :
            points += 1
        else :
            points += int(hand)
        if total_cards.index(hand) > total_cards.index(strong_card):
            strong_card = hand
        if points > 16 or hand_count == 5:
            break
    if points > 21:
        mem.append("busted")
    else:
        mem.append(points)
    c += 1 

for res in mem :
    print(res)

