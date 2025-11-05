str="Hello World I am in difficult situation oh god please save me"
print(str)
print(len(str))
str2=str.split()
print(len(str2))
for string in str2:
    print(string)
for string in range(0,len(str2)):
    print(str2[string])
str3=str.upper()
print(str3)
str4=str.lower()
print(str4)

#it will convert only first letter of the sentence to upper case (hello how arre you ___ Hello how are you)
print(str.capitalize())

#it will convert only first letter of the each word to upper case (hello how are you ___ Hello How Are You)
print(str.title())

print(str.casefold())

#strip remove trailing and leading spaces of string
str5="    hey daarling     "
print(str5.strip())
str6="    hey hai hang over daarling     "
print(str6)  # normal string print will not remove spaces of string
# replace
str7=str6.replace("a","@")
print(str7)

name="Sreenu"
print(id(name))

name="saaryas"
print(id(name))
print(name.count("a"))
print(name.find("a"))
print(name.rfind("s"))
print(name.find("@"))

s10="hello saarya shree how are you maa"
for char in range (0,len(s10)):
    if s10[char]=='a':
       # print(s10[char])
       print(f"'a' found at index {char}")











