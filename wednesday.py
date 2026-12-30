#Sub string:continuois sequence of characters
#extracted from existing string
"""s="siri" #s,si,sir,siri,i,r,ir,ri
for i in range(0,len(s)):
    for j in range(i,len(s)):
        sub=s[i:j+1]
        print(sub,end=" ")"""

#a,ab,abb,abbc,abbca,abbcacb,
#b,bb,bbc,bbca,bbcac,bbcacb,
#b,bc,bca,bcac,bcacb,
#c,ca,cac,cacb,
#a,ac,acb,
#c,cb,
#b
"""s="abbcacb"
for i in range(0,len(s)):
    for j in range(i,len(s)):
        sub=s[i:j+1]
        print(sub,end=" ")"""

#longest palindrome in a substring
"""s="abcd"
l=""
for i in range(len(s)):
    for j in range(i, len(s)):
        sub=s[i:j+1]
        print(sub,end=" ")
        if sub==sub[::-1]:
            if len(sub)>len(l):
                l=sub
print()
print("longest palindrome:",l)"""

#palindrome
"""s="madam"
s1=""
for i in s:
    s1=i+s1
    if s==s1:
        print("palindrome")
        break
print("not palindrome")"""


#Longest substring without repeating char   
"""s="abbcacb"
s1=""
for i in range(0,len(s)):
    temp=""
    for j in range(i, len(s)):
        if s[j] in temp:
            break
        temp+=s[j]
    if len(temp)>len(s1):
        s1=temp
print(s1) """

#LIST
#list is mutable,order,index,duplicates
"""a=[10,20,30,40,"hi"]
a[0]=100
print(a[-1])
print(a)"""

#list slicing
"""l=[1,2,3]
l1=[1,2,3]
print(l*4)
print(l+l1)
print(l!=l1)
print(2 in l)
print(l is l1)"""

#list methods
"""l=[1,2,3,4]
print(len(l))
print(max(l))
print(min(l))
l.append(5)
print(l)
l.insert(0,20)
print(l)
l.extend([12,13,14])
print(l)
l.copy()
print(l)
l.sort()
print(l)
l.reverse()
print(l)
i=l.index(20)
print(i)
c=l.count(2)
print("count:",c)
l.remove(20)
print(l)
l.pop(0)
print(l)

li=list(map(int,input().split(" ")))
print(li)
n=5"""


"""row=3
col=3
l=[]
for i in range(row):
    l1=[]
    for j in range(col):
        k=int(input("enter input"))
        l1.append(k)
    l.append(l1)
print(l) """

#Reverse of a list
"""l=[1,2,3,4,5]
l1=[]
for i in range(len(l)-1,-1,-1):
    l1.append(l[i])
print(l1)  """

"""l=[1,2,3,4,5]
l1=[]
for i in l:
    l1=[i]+l1
print(l1)  """  















        
