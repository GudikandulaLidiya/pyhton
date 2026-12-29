#strings
"""s="HELLO WORLD"
print(s[0])
print(s[-1])
s[2]=="k"
print(len(s))
s="k"+s
print(s)
print(s*2)"""


#Built-in functions:len(),min(),max(),ord(),chr(),sorted()"
"""s="Hello world"
print(len(s))
print(max(s))
print(min(s))
print(ord(s[2]))
print(chr(65))
print(sorted(s))"""

#string slicing
"syntax:string[start:stop:step]"
"""s="hello world"
#print(s[::1])
#print(s[0:5:1])
#print(s[:4:1])
print(s[::-1])
print(s[:-2])
print(s[5:1:-2])
print(s[::-2])
print(s[:-1])"""


#string formatting:
"""
1.f-string
2.format(variable1,variable2)
3.%formating=>%s,%d,%f"""
"""name="sandeep"
age=19
n="lidiya"
a=20
s="sameera"
s1=19
print(f"my frnd name is {name} and his age is {age}")
print("my name is {} and my age is {}".format(n,a))
print("my frnd name is %s and her age is %d"%(s,s1))"""



#string methods
"""s="Hello World"
print(s.upper())
print(s.lower())
print(s.isupper())
print(s.islower())
#print(s.find('z'))"it display -1 if any char is not present"
#print(s.index('H'))"it display an error if any char is not present"
print(s.startswith('h'))
print(s.endswith('d'))
print(s.count('H'))
#print(s.title())evry first char of word will bw upper
#print("hi i am lidiya and i am in chethha class now".capitalize()) it will convert only the first char in sentence
print("helloworld".swapcase())
print("123hello".isalpha())
print("1234".isdigit())
print("helloworl%$  ".isalnum())"""


#iteration in a string
"""s="sandeep"
for ch in range(len(s)):
    print(s[ch])

#for i in s:
 #   print(i)

i=0
while i<len(s):
    print(s[i],end=" ")
    i+=1"""

#reverse of a string
"""s=input("enter a string")
s1=""
for i in s:
    s1=i+s1
print(s1)"""

"""s=input("enter a string")
for i in range(len(s)-1,-1,-1,):
    print(s[i],end=" ")"""

"""s="saii"
i=len(s)-1
while i>=0:
    print(s[i],end=" ")
    i-=1"""

#count of upper and lower characters
"""s="This is Lidiya
From Computer Science engineering""
upper=0
lower=0
for i in s:
    if i.isupper():
        upper=upper+1
    if i.islower():
        lower=lower+1
print(lower)
print(upper)"""

"""s="Hello World"
u=0
l=0
for i in s:
    if i>='A' and i<='Z':
        u+=1
    elif i>='a' and i<='z':
        l+=1
print(u,l)   """

#first non repating character
"""s="success"
for i in s:
    if s.count(i)==1:
        print(i,end=" ")
        break"""

"""s="success"
for i in range(len(s)):
    count=0
    for j in range(len(s)):
        if s[i]==s[j]:
            count+=1
    if count==1:
        print(s[i])
        break"""
    
#first repeating character
"""s = "success"
for i in range(len(s)):
    count=0
    for j in range(len(s)):
        if s[i]==s[j]:
            count+= 1
    if count>1:
        print(s[i])
        break"""





s="saikumar"
print(s[::4])
























