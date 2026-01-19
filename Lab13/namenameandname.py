def namelist(names) :
    output = ""
    if len(names) == 1 :
        return names[0]
    if len(names) == 0 :
        return output
    else :
        head = ", ".join(names[:-1])
        output = f"{head} & {names[-1]}"

    return output
print( namelist(['Bart', 'Viola', 'Peter', 'Nostel']) )