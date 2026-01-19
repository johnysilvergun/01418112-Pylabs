# ความยาวสูงสุดของชื่อไฟล์คือ 15 ตัวอักษร
# ความยาวสูงสุดของนามสกุลไฟล์คือ 3 ตัวอักษร
# มีเครื่องหมาย . ได้อันเดียว คืออันที่คั่นระหว่างชื่อกับนามสกุลไฟล์ (อันสุดท้าย)
# ห้ามใช้เครื่องหมาย \ / * : | " < > ในการตั้งชื่อไฟล์
# ห้ามมีช่องว่างในชื่อไฟล์
# เปลี่ยนช่องว่างให้เป็น _
# เปลี่ยนอักขระต้องห้ามให้เป็น _
# เปลี่ยน . ให้เป็น _ ยกเว้นอันสุดท้าย
# ตัดชื่อและนามสกุลไฟล์ให้มีความยาวไม่เกินที่กำหนด
# ถ้าไฟล์ไม่มีนามสกุลก็ไม่ต้องใส่นามสกุลและไม่ต้องใส่ . ตัวสุดท้าย
#edge cases : Is this too difficult? >>> must be shown as  Is_this_too_dif 
#but got : Is_this_too_difficult? must remove 15th char
filename = input()
for ch in '/*:|"<>\\':
    filename = filename.replace(ch,'_')
filename = filename.replace(' ','_')
parts = filename.split('.')
if len(parts) == 1:
    name = parts[0][:15]
    ext = ''
else:
    ext = parts[-1][:3]
    name = '.'.join(parts[:-1])
    name = name.replace('.','_')[:15]
filename = name
if ext != '':
    filename += '.' + ext
print(filename)
