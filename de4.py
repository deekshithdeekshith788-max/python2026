n=5
mid=n//2
for i in range(n):
    for j in range(n):
        if j==0 or j==n-1 or(i==j and i<=id) or  (i+j==n-1 and i<=mid):
            print("#",end=" ")
        else:
            print(" ",end=" ")
    print()        