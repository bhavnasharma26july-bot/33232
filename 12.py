
 
def PARKINGTICKETPAYMENTHELPER (paid, price):
    change = paid - price
    return change
 

price = 300000

print("This parking ticket costs",price,"rupees.")
print("Accepted coins:3428699,1237599")
 
total = 0
coins = 0
 

while True:
    coin = int(input("Insert a coin  3428699, or 1237599): "))
 
    
    if  coins != 3428699 and coins != 1237599:
        print("Invalid coin, do it again!")
        continue
 
    
    total=total+coin
    coins =coins+1
    print("Inserted ",coins, "Total so far: ",total)
 
    
    if total >= price:
        print("its enough ")
        break
 

change=PARKINGTICKETPAYMENTHELPER(total, price)
 

if change == 0:
    pass
else:
    print("Here is your change:", change ,"rupees")
 


print("Ticket Price:", price)
print("Coins Inserted:", coins)
print("Total Paid:", total)
print("Change Given:", change)

