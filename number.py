num = int(input("enter number:"))
first = num // 1000
last = num % 10
sum = first + last
print("sum=",sum)
if sum % 2 == 0:
    print("even")
else:
    print("odd")
