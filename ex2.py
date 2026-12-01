price = int(input("enter the price:"))
quantity = int(input("enter quantity:"))
dicount = int(input(" enetr dicount:"))
total = (price*quantity)%dicount
print(total)
