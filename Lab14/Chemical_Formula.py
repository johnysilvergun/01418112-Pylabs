# ธาตุอาจเป็นตัวอักษรภาษาอังกฤษตัวใหญ่ตัวเดียว เช่น H หรือตัวอักษรภาษาอังกฤษตัวใหญ่ 1 ตัว และตัวเล็ก 1 ตัว ติดกัน เช่น Fe
# จากสูตรเคมี สามารถหาจำนวนอะตอมของธาตุ โดยดูจากตัวเลขที่ตามหลังสัญลักษณ์ธาตุ หากไม่มีตัวเลขตามหลัง ให้ถือว่ามีจำนวนอะตอมเป็น 1
# สูตรเคมีอาจอยู่ในรูปแบบสูตรโครงสร้าง เช่น น้ำส้มสายชู CH3COOH ซึ่งมี C 2 อะตอม, H 4 อะตอม และ O 2 อะตอม เมื่อเขียนเป็นสูตรโมเลกุล จะได้เป็น C2H4O2 
# ข้อมูลเข้า
# บรรทัดแรก สูตรเคมีของสารประกอบหนึ่งในรูปของสูตรโมเลกุล
# บรรทัดที่สอง ระบุธาตุที่ต้องการค้นหาจำนวนอะตอมของธาตุในสูตรเคมี 
# ข้อมูลออก
# บรรทัดเดียว แสดงคำตอบ 1 บรรทัด ซึ่งเป็นจำนวนอะตอมของธาตุในสูตรเคมี 
# Ex 1:
# ข้อมูลเข้า :
# Fe3H2Na2O45Si
# O
# ข้อมูลออก :
# 45
# Ex 2:
# ข้อมูลเข้า :
# Sr2RuO4
# Ru
# ข้อมูลออก :
# 1

formula = input().strip()
element = input().strip()

element_storage = dict()
i = 0

while i < len(formula) :
    if formula[i].isupper() :
        elem = formula[i]
        i += 1
        if i < len(formula) and formula[i].islower() :
            elem += formula[i]
            i += 1
        num_str = ''
        while i < len(formula) and formula[i].isdigit() :
            num_str += formula[i]
            i += 1
        if num_str == '' :
            num = 1
        else :
            num = int(num_str)
        if elem in element_storage :
            element_storage[elem] += num
        else :
            element_storage[elem] = num
    else :
        i += 1

if element in element_storage :
    print(element_storage[element])
else :
    print(0)