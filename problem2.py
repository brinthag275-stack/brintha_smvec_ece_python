m1 = int(input("Enter m1:"))
m2 = int(input("enter m2:"))
m3 = int(input("enter m3:"))
m4 = int(input("enter m4:"))
m5 = int(input("enter m5:"))
total = m1+m2+m3+m4+m5
avg=(m1+m2+m3+m4+m5)/5
if(avg>=90):
    print("grade A")
elif(avg>=80):
    print("grade B")
elif(avg>=70):
    print("grade C")
elif(avg>=60):
    print("grade D")
elif(avg>=50):
    print("grade E")
else:
    print("fail")
