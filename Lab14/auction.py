# ex:
# ข้อมูลเข้า :
# kong 100
# saac 500
# kong 300
# pp 1000
# saac 900
# end

# ข้อมูลออก :

# kong bid at the price of 300.0 baht in 2 times.
# pp bid at the price of 1000.0 baht in 1 time.
# saac bid at the price of 900.0 baht in 2 times.
# The winner is pp.
#เรียงตามลำดับตัวอักษรของชื่อผู้ประมูล และสรุปผลการประมูล

bid = dict()
while True :
    name = input().strip()
    if name == "end":
        break
    else :
        name_price = name.split()
        bidder = name_price[0]
        price = float(name_price[1])
        if bidder in bid :
            bid[bidder]['count'] += 1
            if price > bid[bidder]['price'] :
                bid[bidder]['price'] = price
        else :
            bid[bidder] = {'price': price, 'count': 1}
print(bid)
for bidder in bid :
    print(f"{bidder} bid at the price of {bid[bidder]['price']} baht in {bid[bidder]['count']} times.")


max_price = -1  
winner = ""
for bidder in bid :
    if bid[bidder]['price'] > max_price :
        max_price = bid[bidder]['price']
        winner = bidder
print(f"The winner is {winner}.")



# sorted_bidders = list(bid.keys())
# sorted_bidders.sort()
# for bidder in sorted_bidders :
#     print(f"{bidder} bid at the price of {bid[bidder]['price']} baht in {bid[bidder]['count']} times.")
