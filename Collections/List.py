list=[9,1,3,3,5,7,2,5,7,8]
print(list.count(5))

"""
print(list)
print(list[0])
print(list[2])
print(list[9])
'''
for li in list:
    print(li)
'''
print(len(list))
list.insert(10,"a")
print(list)
list.append('b')
print(list)
list[10]='B'
print(list)
list.remove(9) # it will remove given element (not indexed element) from th list
print(list)
list.pop() # it will delete last element from th list
print(list)
print(list.pop(0)) # it will delete indexed element from th list and it will return that elemnt

list2=[1,2,3,4,5]
list4=list+list2
print(list4)

list2.reverse()
print(list2)

list2.sort()
print(list2)
list2.clear()
print(list2)

del list2

#Nested list

list3=[1,2,[9,8],[7,6],3]
print(list3[2][0])
for li3 in list3:
    print(li3)
# forward and backward index

print(list3[-3]) # -3+5(number of elements in the list)=2 index[9,8]
print(list3[-2]) # -2+5(number of elements in the list)=3 index [7,6]

list6=['a','b','c','d']
list7=[100,99,88]
list6.extend(list7)

print(list6)
print(list7)

list6=['a','b','c','d',(77,88,99)]
list7=(100,99,88)
list6.extend(list7)
print(list6)
print(list7)

"""

#slicing

print(list[1:7]) #1 is starting index and 5 is number of elements you want
print(list[:5])
print(list[0:])
print(list[:])

print(5 in list)
print(4 not in list)



