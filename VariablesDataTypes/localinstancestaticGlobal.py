city="dmm"
class Variables:
    name="sreenu"  #class or static variable
    def __init__(self,a,b): #instance variable
        self.a = a
        self.b = b
        print(a-b)
    def add(self): #local variables
        c=10
        d=20
        print(c+d)

obj=Variables(100,50)
obj.add()
print(Variables.a)
print(obj.name)
print(Variables.name)
print(city)



