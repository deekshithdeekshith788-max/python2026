# num=int(input("enter: "))
# total=0

# while num>0:
#     last=num%10
#     total=total*10+last
#     num=num//10
# print(total)    


num=int(input("enter: "))
total=0

while num>0:
    last=num%10
    total=total*10+last
    num=num//10
if original==total:   
    print("it is a palindrome")   
else:
    print("not a palindrome")