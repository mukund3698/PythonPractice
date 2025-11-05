set1={13,5,7,9,11,16,37,22}
print(set1)
print(type(set1))
set2={2,44,6,8,10,12,10,555}
print("length of set2:",len(set2))
set2.add(888) #insertion, it will add some where in set
set2.update([222,333,444]) #add multiple elems in to the set
print(set2)
set2.remove(2) # delete given element from set
print(set2)
#set2.remove(555) # if given element not present in the set it will throw key error
set2.discard(555)  # if given element not present in the set it will not throw any error
print(set2)

set3={79,59,39,19,109,999}
set3.pop() # it will remove randomly any number from the set
print(set3)

#clear,del same as like list and tuple
# for loop not possible in set b/s in for loop "in range(....)" we need to pass index from 0 to len(set)
#but set not working on indexing concept right.so not poosible for loop. But we can use foreach loop

for i in set3:
    print(i)

#nested list,nested set is not poosible in set. if we try to nested will get unhashable type
#set4={33,44,[55,66],77}
#set5={33,44,{55,66},77}
#print(set4)
#print(set5)
#nested tuple is poosible
set5={112,(222,332),442}
print(set5)

# union prints all elements from both the sets set6&set 7
# intersection dipsplayes common elements from the both sets
#difference will delete common elements and print both the sets
set6={100,200,300,400,500}
set7={500,600,700,800,100}
print(set6.union(set7))
print(set6.intersection(set7))
print(set6.symmetric_difference(set7))




