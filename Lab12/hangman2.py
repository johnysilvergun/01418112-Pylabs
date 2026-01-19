#บรรทัดแรก รับคำศัพท์ของโจทย์ที่ให้ผู้เล่นทาย โดยเป็นตัวอักษร a - z ตัวเล็กทั้งหมด ไม่มีช่องว่าง หรือ อักขระพิเศษอื่น และ ไม่เป็น string ว่าง
#ถัดไป รับตัวอักษร (a-z ตัวเล็ก)ที่ผู้เล่นทายทีละตัว จนจะใส่ 0
#output บรรทัดเดียว แสดงข้อความเหมือนโจทย์ เฉพาะตำแหน่งที่ทายตัวอักษรถูกแล้ว และตำแหน่งที่ยังทายตัวอักษรไม่ถูก ให้แสดง -
start_word = input()
guessed_letters = []
result = ""
while True :
    guess = input()
    if guess == "0":
        break
    guessed_letters.append(guess)

for char in start_word:
    if char in guessed_letters:
        result += char
    else:
        result += "-"
print(result)