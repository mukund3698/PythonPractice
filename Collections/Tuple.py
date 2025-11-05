#tuple is immutable so insertion,deletion and updation is not possible
tuple=(8,6,3,9,3)


print(tuple[0:4])

print(len(tuple))
print(tuple)
print(tuple[1])
for tu in tuple:
    print(tu)
print(type(tuple))
print(tuple.count(3))
print(max(tuple))

print(5 in tuple)
print(5 not in tuple)

#nested tuple and list inside tupel is possible
nested=(77,88,(99,100),[150,190],200)
print(nested)
print(nested[2][1])
print(nested[3][0])

# we can update list inside tuple
nested2=(77,88,[150,190],200)
nested2[2][1]=199
print(nested2)
