def cloth_size(width_list) :
    size = {'S' : 0, 'M' : 0, 'L' : 0}
    for alls in width_list :
        if alls <= 36 :
            size['S'] += 1
        elif 36< alls <= 44 :
            size['M'] += 1
        elif alls > 44 :
            size['L'] += 1
    return size


print(cloth_size([50, 44, 40, 48]))