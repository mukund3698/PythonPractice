# calling class properties out side of the class with creation of object
class Calculations:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b

def abc():
    print("abc")
obj=Calculations(10,20)
print(obj.add(10,20))
print(obj.sub(10,20))
abc()

# calling class properties out side of the class with self reference
class Car:
    wheels=4
    def carmodel(self):
        print("seltos")
    def noofwheels(self):
        name="KIA"
        self.carmodel()
        print(self.wheels)

car=Car()
car.noofwheels()
print(car.wheels)


# Assigning method params to class variable using self keyword
# Initializing class variable using method params
# we cannot assign one method params to another method because scope of those variables
# exist with in the method only, if we want to access those variables in the other method
#we need to add those varaibles to class varaiables

#problem
class Cars2:
    def cardetails(self,name,model,mileage):
        print(name,model,mileage)
    #def cardetails2(self):
       # print(name,model,mileage)

car2=Cars2()
car2.cardetails("TATA","NEXON",17)
#car2.cardetails2()

#solution:

class Cars2:
    def cardetails(self,name,model,mileage):
        self.name=name
        self.model=model
        self.mileage=mileage
        print(name,model,mileage)
    def cardetails2(self):
        print(self.name,self.model,self.mileage)

car2=Cars2()
car2.cardetails("Hyundai","Creta",17)
car2.cardetails2()