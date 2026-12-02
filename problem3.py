balance = int(input("enter the balance:"))
amount = int(input("enter the amount:"))
if(amount<=0):
    print("withdrawal amount")
elif(amount % 100 != 0):
    print(" multiple of 100")
elif(balance<amount):
    print("sufficient")
elif(balance - amount <1000):
     print("mimimum")
else:
    balance = balance - amount
    print("withdrawal success")
    print("remaining balance =", balance) 
