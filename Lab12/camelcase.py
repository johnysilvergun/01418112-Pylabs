# camelCase คือวิธีการตั้งชื่อที่แต่ละคำจะอยู่ติดกันโดยไม่มีสัญลักษณ์คั่นกลาง โดยที่่คำแรกจะเป็นตัวอักษรตัวเล็กทั้งหมด 
# ส่วนคำต่อๆ ไปจะขึ้นต้นคำด้วยตัวอักษรตัวใหญ่แต่ตัวอักษรอื่นจะเป็นตัวเล็ก 
# เช่นคำว่า helloWorld หรือ goodGame แบบนี้ถือว่ามีรูปแบบเป็น camelCase
# ให้เขียนโปรแกรมรับชื่อเข้ามาแล้วเปลี่ยนให้เป็น camelCase โดยชื่อที่รับเข้ามานั้นจะแบ่งคำด้วยสัญลักษณ์ - _ = . $ เท่านั้น
# ex: hello_world  ->	helloWorld
# A-very.long$name -> 	aVeryLongName

word = input()
symbols = ['-','_','=','.','$']
def cameling(words):
    words = words.split()
    if not words: 
        return ""
    words[0] = words[0].lower()
    for i in range(1,len(words)):
        words[i] = words[i].capitalize()
    return ''.join(words)

for s in symbols:
    word = word.replace(s,' ')
print(cameling(word))