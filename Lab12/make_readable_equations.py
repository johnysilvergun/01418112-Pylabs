#ทำ = ให้ตรงกัน
#รับบรรทัดของสมการเข้ามาทีละบรรทัด จนเจอ "-1" ค่อยหยุด
#จากนั้นมาจัดบรรทัดโดย ใส่ช่องว่าง เพื่อ ให้เครื่องหมาย = *อันแรก* ของทุกบรรทัดตรงกัน 
#กำหนดว่าจะมีช่องว่างแค่ 1 ช่องอยู่ทางซ้ายและขวาของเครื่องหมาย = อันแรกเท่านั้น
#ถ้ามีเครื่องหมาย = หลายอันให้จัดบรรทัดให้ตรงกับเครื่องหมาย = อันแรกเท่านั้น
#EX : 
#a= equations of time 
#integer    =      365
#b=c
#-1
#ข้อมูลออก:
#      a = equations of time
#integer = 365
#      b = c
shown = []
def center_equal(eq):
    eq_pos = []
    for symbol in eq :
        if "=" in symbol :
            LHS,RHS = symbol.split("=",1)
            LHS = LHS.rstrip()
            RHS = RHS.lstrip()
            eq_pos.append((LHS,RHS))
        else :
            eq_pos.append((symbol,None))
    max_left = 0
    for LHS, RHS in eq_pos:
        if RHS is not None:
            if len(LHS) > max_left:
                max_left = len(LHS)
        result = []
    for LHS, RHS in eq_pos:
        if RHS is None: 
            result.append(LHS)
        else:
            result.append(f"{LHS.rjust(max_left)} = {RHS}")
    return result
        
while True :
    equation = input()
    if equation == "-1" :
        break
    shown.append(equation)
output = center_equal(shown)
print("\n".join(output))
