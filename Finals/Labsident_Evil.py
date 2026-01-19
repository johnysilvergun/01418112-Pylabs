bullet_dmg = int(input())
zomb = input()
zomb = list(zomb.split())
zomb_hp = []
shots = 0
use_shots = []

for i in range(len(zomb)) :
    zomb_hp.append(int(zomb[i]))

for hp in zomb_hp :
    temp = hp
    while temp > 0:
        temp -= bullet_dmg
        shots += 1
        if temp <= 0 :
            use_shots.append(shots)

print(shots)
for i in use_shots :
    print(i,end=" ")