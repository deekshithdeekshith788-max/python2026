num=int(input("enter a number: "))


temp=num
sum=0
while num>0:
    last=num%10
    num=num//10
    rev=rev*10+last
print(rev)     