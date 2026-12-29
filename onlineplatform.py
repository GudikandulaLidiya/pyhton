"""n=int(input("enter n value"))
for i in range(n):
    name=input("enter platform name")
    price=int(input("enter original price"))
    discount=int(input("enter discount"))
    delivery=int(input("enter delivery charges"))
    finalprice=price-discount+delivery
print(name)
print(price)
print(discount)
print(delivery)
print(finalprice)"""


"""n=int(input("enetr n value"))
largest=float('-inf')
smallest=float('inf')
best=""
worst=""
for i in range(n):
    p=input("enter platform name")
    op=int(input("enter original price"))
    d=int(input("enter discount"))
    dc=int(input("enter delivery charges"))
    d1=(d*op)/100
    final=op-d1+dc
    if final<smallest:
        smallest=final
        best=p
    if final>largest:
        largest=final
        worst=p
print("Best platform is:",best,"cost",smallest)
print("worst platform is:",worst,"cost",largest)
print("customer can save RS/-",largest-smallest) """



"no on digits occurence in num"
"""n=1292875274272
digit=2
count=0
while n>0:
    rem=n%10
    if rem==digit:
        count+=1
    n=n//10
print("no of digits repated",count)"""
    

"""n=int(input("Enter a number:"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if sum == n:
    print("Perfect number")
else:
    print("Not a Perfect number")"""



"""n=int(input("Enter a number:"))
count=0
temp=n
temp1=n
while n>0:
    rem=n%10
    count+=1
    n//=10
while temp>0:
    rem=temp%10
    sum=(rem**count)
    temp//=10
if sum==temp1:
    print("Amstrong Number")
else:
    print("not a Astrong Number")"""


"""n=int(input("enter n value"))
for i in range(1,n+1):
        print(n*"*")
for i in range(1,n+1):
    for j in range(1,n+1):
        print("|","_*",end="")
    print("|")  """ 
  
"""n=int(input("enter n value"))
for i in range(1,n):
    for j in range(1,i+1):
        print(i,end="")
    print()"""

"""n=int(input("Enter n value: "))
for i in range(1,n+1):
    for j in range(1,11):
        print(i*j,end=" ")
    print()"""




    
    
