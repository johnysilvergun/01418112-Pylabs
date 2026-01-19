#กำหนดจำนวนเงินสามารถมีรูปแบบได้ดังนี้
# ตัวเลขอย่างเดียว เช่น 1200
# ตัวเลขจุดทศนิยมสองตำแหน่ง เช่น 1200.50
# ตัวเลขที่มีเครื่องหมาย , เช่น 4,200,257
# ตัวเลขที่มีทั้งเครื่องหมาย , และ . เช่น 1,200.50
#output Error เมื่อเป็นตามข้อกำหนดดังนี้
#ไม่ใช่ทศนิยม2ตำแหน่ง เช่น 1200.5
#แบ่ง , ผิดตำแหน่ง เช่น ,1200 หรือ 1200, หรือ 1525,451 
#มีตัวอกศรษร
#ใส่ , ผิดตำแหน่ง เช่น 42,00.50
#ถ้าถูกรูปแบบทุกประการให้บวกค่าเข้าไปกับตัวเลขนั้นอีก 1
#edgecase : 2,145 >>> expected 2146 but got 2146.0
number = input()
def valid_commas(num_str):
    if "." in num_str:
        integer= num_str.split(".")
    else:
        integer= num_str
    parts = integer.split(",")
    if len(parts[0]) > 3 or len(parts[0]) == 0:
        return False
    for p in parts[1:]:
        if len(p) != 3:
            return False
    return True


for i in number:
    if i.isalpha():
        print("ERROR")
        break
else :
    if "," not in number and "." not in number:
        print(int(number) + 1)
    elif "," in number and "." not in number:
        if not valid_commas(number):
            print("ERROR")
        else:
            print(int(number.replace(",", "")) + 1)
    elif "," not in number and "." in number:
        if len(number.split(".")[1]) != 2:
            print("ERROR")
        else:
            back = number.split(".")[1]
            front = number.split(".")[0]
            print(f"{int(front)+1}.{back}")
    elif "," in number and "." in number:
        if len(number.split(".")[1]) != 2 or not valid_commas(number.split(".")[0]):
            print("ERROR")
        else:
            back = number.split(".")[1]
            front = number.split(".")[0].replace(",", "")
            print(f"{int(front)+1}.{back}")
    else:
        print("ERROR")
