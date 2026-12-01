n=abs(int(input("enter a number:")))
largest = 0
smallest = 9
if number == 0:
    largest = 0
    smallest = 0
while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    number //= 10
print("largest digit =", largest)
print("smallest digit =", smallest)
