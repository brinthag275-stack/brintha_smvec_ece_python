a = input("enter the halltickte:")
b = input("enter the id")
c = input("enter the attendance:")
if(a=="yes"):
    if(b=="yes"):
        if(c=="no"):
            print("permitted exam")
        else:
            print("no attendance")
    else:
        print("id")
else:
    print("hallticket")
