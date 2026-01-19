#must sperarate which > 2 string together = word > 2 number together = a number :done
#using pointers as current and char type to evaluate if two should combine


# def extract_string(text):
#     temp = []
#     current = text[0]
#     if current.isdigit():
#         current_type = 'digit'
#     elif current.isalpha():
#         current_type = 'alpha'
#     else:
#         current_type = 'other'

#     for char in text[1:]:
#         if char.isdigit():
#             char_type = 'digit'
#         elif char.isalpha():
#             char_type = 'alpha'
#         else:
#             char_type = 'other'

#         if char_type == current_type:
#             current += char
#         else:
#             if current_type == 'digit':
#                 temp.append(int(current))
#             else:
#                 temp.append(current)
#             current = char
#             current_type = char_type

#     # อย่าลืมเพิ่มตัวสุดท้ายเข้า temp
#     if current_type == 'digit':
#         temp.append(int(current))
#     elif current_type == 'alpha' or current_type == 'other':
#         temp.append(current)
#     return temp


def extract_string(text) :
    if not text:
        return []
    
    temp = []
    current = text[0]
    if current.isdigit():
        current_type = 'digit'
    elif current.isalpha():
        current_type = 'alpha'
    else :
        current_type = 'none'
    for char in text[1:]:
        if char.isdigit():
            char_type = 'digit'
        elif char.isalpha():
            char_type = 'alpha'
        else :
            char_type = 'none'
        if char_type == current_type:
            current += char
        elif (char_type == 'none' and current_type == 'alpha') or (char_type == 'alpha' and current_type == 'none'):
            current += char
        else:
            if current_type == 'digit':
                temp.append(int(current))
            elif current_type == 'alpha' or current_type == 'none':
                temp.append(current)
            current = char
            current_type = char_type
    if current_type == 'digit':
        temp.append(int(current))
    elif current_type == 'alpha' or current_type == 'none':
        temp.append(current)
    return temp
print( extract_string("") )