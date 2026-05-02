# num=int(input("Enter: "))
# for i in range(2,num):
#     if num%i==0:
#         print("not a prime")
#         break
#     else:
#         print("prime")    

for num in range(10,61):
    for i in range(2,num):
        if num%i==0:
            break
    else:
            print(num)