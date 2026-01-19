# บรรทัดแรก
#รับข้อมูลจำนวนของประเภทธนบัตร (n)
# บรรทัดที่ 2
#รับมูลค่าของธนบัตรทีละใบ
# เรียงลำดับ




n = int(input())
c = 0
bank = []

while c < n :
    cash = int(input())
    bank.append(cash)
    c += 1
bank.sort(reverse=True)

wallet = int(input())
bank_notes = 0
store = []

for i in range(len(bank)) :
    bank_notes = wallet // bank[i]
    wallet -= bank[i]*bank_notes
    store.append(bank_notes)
    bank_notes = 0

for j in range(len(bank)) :
    print(f"{bank[j]}: {store[j]}")