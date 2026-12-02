bill = int(input("enter the bill"))
if(bill>10000):
  discount = 20
elif(bill>5000):
  discount = 10
elif(bill>2000):
  discount = 5
else:
    print("no discount")
final=bill-(bill*discount)/100
print(final)
