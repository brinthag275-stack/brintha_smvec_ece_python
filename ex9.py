year = int(input("enter the yr:"))
print(("not a leap year","leap year")[(year%400 == 0) or (year%4 == 0 and year % 100 != 0)])  
