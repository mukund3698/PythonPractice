def add(a,b,c):
    c=a+b+c
    return c

print(add(1,2,3))
#default args with out passing method param
def name(name="hello"):
    return name

print(name())

#default args with passing method param
def name(name="hello"):
    return name

print(name("Bhargava"))

