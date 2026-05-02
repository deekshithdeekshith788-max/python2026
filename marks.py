#1,.get the mark from student
mark=int(input("enter the mark : "))
#2.check mark is greater than 35
if mark>=35:
    #3.print pass
    print("pass")
    #check mark is greater than 90
    if mark>=90:
        #print medical
        print("medical")
    #check marks is greater than 75
    elif mark>=75:
        #print Engineering
        print("Engineering")
        #print degree
    else:
        print("degree")
        #marks less than 35
else:
    #print fail
    print("failed")