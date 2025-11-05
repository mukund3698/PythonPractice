String1="Hello World My Name is Bhargav I am getting bored"
'''
splitString=String1.split()
reverseString=""
for i in range (0,len(splitString)):
    word=splitString[i]
    if i%2==0:
        reverseString=reverseString +" "+ word
    else:
        reverseword= word[::-1]
        reverseString=reverseString+ " "+reverseword
print(reverseString)
'''
'''

stringAfterSplit=String1.split()
reverseString=""
for i in range (0,len(stringAfterSplit)):
    if(i%2==0):
        reverseString=reverseString +" "+ stringAfterSplit[i]
    else:
        reverseword= stringAfterSplit[i][::-1]
        reverseString=reverseString+ " "+reverseword
print(reverseString)



#reverse=String1[::-1]
#print(reverse)
rev=""
for c in String1:
    rev=rev + c
print(rev)
'''



splitWords=String1.split()
reverseWords=""
for word in splitWords:
    reverseWords=reverseWords+" "+word[::-1]
print(reverseWords)

