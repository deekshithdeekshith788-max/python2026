a=5

def hi():
    a=10
    print(a)
    globals()['a']=15
    def inner():
        print(a)
    inner()    

hi()
print(a)        