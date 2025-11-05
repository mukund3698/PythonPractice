print("Give any number")
a=int(input())
b=5
if a>b:
    print("a is greater than b")
else:
    print("a is less than b")


print("Enter age")
age=int(input())

if age>=18 and age<=65:
    print("Person is major")
elif age<18:
    print("person is minor")
elif age>65 and age<100:
    print("person is senior citizen")
else:
    print("person is not exist")

