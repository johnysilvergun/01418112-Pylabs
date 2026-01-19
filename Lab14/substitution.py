# แทนค่าตัวแปรในโปรแกรมจำลอง

# โเริ่มต้นกำหนดค่าให้กับตัวแปรก่อน หลังจากนั้น สร้างโปรแกรมจำลองที่ใช้ตัวแปรเหล่านั้น

# โดยตัวแปรที่ใช้ในโปรแกรมจะมีเครื่องหมายปีกกา ({}) ครอบดังตัวอย่างด้านล่าง

# จะต้องแทนค่าตัวแปรในโปรแกรมจำลอง และพิมพ์ผลลัพธ์หลังการแทนค่าออกมา

# ให้ใช้ -1 เป็นการระบุว่า ได้กำหนดค่าตัวแปรเสร็จสิ้นและสร้างโปรแกรมจำลองเสร็จสิ้น
# EX :
# Enter variables and values:
# x = 5
# y = 6
# -1
# Enter your program:
# z = {x} + {y}
# print({x})
# print({y})
# -1
# Result:
# z = 5 + 6
# print(5)
# print(6)

var_val = dict()

print("Enter variables and values:")
while True : 
    var = input()
    if var == "-1" :
        break
    else :
        var = var.split("=")
        key = var[0].strip()
        value = var[1].strip()
        var_val[key] = value

prog = []
print("Enter your program:")
while True :
    progl = input()
    if progl == "-1" :
        break
    else :
        prog.append(progl)
        
print("Result:")
for p in prog :
    line = p
    for k, v in var_val.items() :
        line = line.replace("{" + k + "}", v)
        
    print(line)