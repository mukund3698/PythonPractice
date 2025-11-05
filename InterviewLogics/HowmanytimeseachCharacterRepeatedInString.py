str="Hello Sreenu,Sorry for the trouble and I love you"

dict={}

for c in str:
   if c not in dict:
       dict[c]=1
   else:
       dict[c]+=1

print(dict)

str1="Hello Sreenu Sorry for the trouble and I love you so much Sreenu"
dict1={}
list1=str1.split(' ')
for words in list1:
    if words not in dict1:
        dict1[words]=1
    else:
        dict1[words]+=1
print(dict1)
class Stringmethods:
    def diffoperationonstring(self,s):
        try:
            str2=s
            str3=str2.split(" ")
            print(type(str3))
            for word in str3:
                print(word)
            str3[1]="saarya"
            print(str3)

            str4=" ".join(str3)
            print(str4)
        except:
            print("spelling is not good")


obj=Stringmethods()
obj.diffoperationonstring("Hello sreenu poola how are you")




