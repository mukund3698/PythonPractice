from tkinter.font import names

from pyexpat import model

class Car3:

    def __init__(self,name,model,mileage):
        self.name=name
        self.model=model
        self.mileage=mileage
        print(self.name,self.model,self.mileage)


    def cardetails(self,name4,model5,mileage6):
       print(name4,model5,mileage6)

#Cars=Car3()
#Cars.cardetails('KIA','SELTOS',50)

Cars=Car3('KIA','SELTOS',50)
Cars.cardetails("BMW","M4",200)



