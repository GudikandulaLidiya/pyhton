#vowels count in a string
"""s=input("enter string:")
v="AEIOUaeiou"
count=0
for i in s:
    if i in v:
     count=count+1
print(count)"""

#Remove duplicate characters
s="programming"
s1=""
for i in s:
    if i not in s1:
        s1=s1+i
print(s1)
