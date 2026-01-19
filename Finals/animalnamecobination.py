animal1 = input()
animal2 = input()
vowels = "AEIOUaeiou"


father = ""
f_count = 0
for letters in range(len(animal1)) :
    if animal1[letters] in vowels :
        f_count += 1
    if f_count == 2 :
        break
    father += animal1[letters]
if f_count < 2 or father == "":
    father = animal1

mother = ""
m_count = 0
for letters in range(len(animal2)) :
    if animal2[letters] in vowels :
        m_count += 1
        mother += animal2[letters+1:]
    if m_count == 1 :
        break
if m_count == 0 or mother == "" :
    mother = animal2

print(father+mother)
