#min and max and middle element of the list
lst=[77,88,22,44,999,333,666]

min=lst[0]
max=lst[0]
for num in lst:
    if num<min:
        min=num
    if num>max:
        max=num

print(min)
print(max)
'''
#fibnocci series
n1=0
n2=1
count=0
nterms=input("enter counter")
while count < int(nterms):
       print(n1)
       nth = n1 + n2
       # update values
       n1 = n2
       n2 = nth
       count += 1
'''
#fibnocci series
num1=0
num2=1
count=0
totalcounter=int(input("how many counts"))
while count<totalcounter:
    print(num1)
    sum=num1+num2
    num1=num2
    num2=sum
    count+=1






