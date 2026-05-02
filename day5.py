# import arith

# print(arith.sqrt(5,2))

# a=5
# print(type(a))
# class building:
#     #def staircase()
#     pass

# building1=building()
# print(type(building1))


# class building:
#     #def staircase()
#     pass

# building1=building()
# print(type(building1))



# class computer:
#     def poweron(self):
#         print("computer switched on...")

# com1=computer()
# # computer.poweron(com1)
# com1.poweron()



# class computershop:
#     def __init__(self,r,h):
#         self.ram=r
#         self.hdd=h
#     def poweron(self):
#         print("computer switched on...")    

#     def config(self):
#         print(f"{self.ram} of Ram and {self.hdd} of HDD")

# com1=computershop("8 GB","500 GB")
# com1.config()

# com2=computershop("32 GB","500 GB")
# com2.config()



# class student:
#     def __init__(self,n,r,m1,m2,m3):
#         self.name=n
#         self.roll=r
#         self.marks1=m1
#         self.marks2=m2
#         self.marks3=m3

#     def config(self):
#             print(f"Name of {self.name} roll no  {self.roll} marks1 {self.marks1} marks2 {self.marks2}  marks3 {self.marks3}")

# student1=student("deekshith","25","45","75","95")
# student1.config()            


# class student:
#     def __init__(self,name,reg,m1,m2,m3):
#         self.name=name
#         self.reg=reg
#         self.m1=m1
#         self.m2=m2
#         self.m3=m3

#     def avf(self):
#         print((self.m1+self.m3+self.m3)/3)
#         s1=student("logu",123,85,56,89)
#         s2=student("deekshith",25,89,67,87)
#         s3=student("abhi",45,78,87,98)


class student:
    def __init__(self,name,reg,m1,m2,m3):
        self.name=name
        self.reg=reg
        self.m1=m1
        self.m2=m2
        self.m3=m3

    def avg(self):
        print((self.m1+self.m2+self.m3)/3)

count=int(input("how many students: "))
st_lst=[]
for i in range(count):
    name=input("student name: ")
    reg=int(input("reg no: "))
    m1=int(input("mark 1: "))
    m2=int(input("mark 2: "))
    m3=int(input("mark 3: "))
    st=student(name,reg,m1,m2,m3)
    st_lst.append(st)

for stud in st_lst:
    print(f"{stud.name} : {stud.avg()}")                