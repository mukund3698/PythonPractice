dict1={"name":"Saarya","age":3,"profession":"doctor","location":"apc","place":"apc",null:""}
print(dict1)
#updating dictionary value
dict1["location"]="dmm"

#adding item to dictionary
dict1["specialization"]="heart"
print(dict1)

# get the value of key
print(dict1["location"])

#print keys and values
print(dict1.keys())
print(dict1.values())


#print the key value pairs
print(dict1.items())

# for each
print(len(dict1))
# it will print keys inside in dict1
for key in dict1.keys():
    print(key)
    #(or)
for key in dict1:
    print(key)

#it will print values from dict1
for value in dict1.values():
    print(value)

#get key value pairs
for k in dict1.keys():
    print(k,dict1[k])
    #(or)
for k in dict1.keys():
    print(k,dict1.get(k))
    #or
for k,v in dict1.items():
    print(k,v)

# to remove particular key from dict
#dict1.pop("location")
print(dict1)
del dict1["location"]
print(dict1)
# it will remove last item from the dict
dict1.popitem()
print(dict1)

#clear method clears all keys and values of dict
dict1.clear()
print(dict1)

#List             Tuple                 Set                      Dictionary
#Mutable           immmutable        mutable              mutable
#indexed           indexed         unindexed            unindexed
#preserved           preserved     unpreserved          preserved
#duplaites yes       yes             no                   keys no and values yes
