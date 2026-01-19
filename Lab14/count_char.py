def count_char(word) :
    word = word.lower()
    not_allowed = [' ', '.', ',', '!', '?', ';', ':', '-', '_', '(', ')', '[', ']', '{', '}', '"', "'"]
    for char in word :
        if char in not_allowed :
            word = word.replace(char, '')
    letters = dict()
    for char in word: 
        if char not in letters :
            letters[char] = 1
        else :
            letters[char] += 1
    return letters
print(count_char('Hello, There'))