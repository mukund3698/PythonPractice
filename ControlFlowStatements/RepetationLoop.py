str="Hello I am suffering from fever"


for i in range(0,len(str)):
    print(i,"th","index of char is ",str[i])


numbers=[3,4,5,6,2,2]
for num in numbers:
    print(num)
k=1
while k<10:
    print(k)
    k+=1
else:
    print("k value come out of the loop if",k)

k=1
while k<10:
    print(k)
    k += 1
    if k==5:
     break
else:
    print("k value come out of the loop if",k)

j=1
while j<10:
    j += 1
    if j==5:
        continue
    print(j)


'''
for i in range(0,10):
    if i==5:
        continue
    print(i)
'''