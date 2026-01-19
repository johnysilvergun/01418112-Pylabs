seq = input()
ans = ""

for i in range((len(seq)+1) // 2):
    ans += seq[i]
    if i != len(seq)-1-i :
        ans += seq[len(seq)-1-i]

print(ans)