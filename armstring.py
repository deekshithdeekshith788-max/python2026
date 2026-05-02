num=int(input("enter: "))
original=num
total=0
while num>0:
    last=num%10
    total=total+last**3
    num=num//10
if original==total:
    print("armstrong number")
else:
    print("not armstrong")