"PRIME NUMBER=THE FACTORS OF A NUMBER ONE AND IT SELF"
"""n=int(input("enter n value"))
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count==2:
    print("prime number")
else:
    print("not a prime number")"""


"prime numbers in between starting and end number"
"""s=int(input("enter starting number:"))
e=int(input("enter ending number:"))
for i in range(s,e+1):
    count=0
    for j in range(1,i+1):
            if i%j==0:
                count+=1
    if count==2:
         print(i,end=",")"""




"SQUARES OF A DIGIT IN A NUMBER"

"""n=int(input("enter a number:"))
res=""
while n>0:
    last=n%10
    s=last*last
    res=str(s)+res
    n=n//10
print(res)"""



"even digits convert to squares and the odd digits reamin same in a number"

"""n=int(input("enter a number:"))
res=""
while n>0:
    last=n%10
    if last%2==0:
        s=last*last
    else:
        s=last
    res=str(s)+res
    n=n//10
print(res)"""


"if the square of a digit is single digit then 0 will be addinfront of number"
"""n=int(input("enter a number:"))
res=""
while n>0:
    last=n%10
    s=last*last
    if s<10:
        s="0"+str(s)
    res=str(s)+res
    n=n//10
print(res)"""

"""n=int(input("enter n value:"))
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()"""



"""n=int(input("enter n value:"))
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()"""


"loop contro statements: break continue"
"""for i in range(1,4):
    for j in range(1,6):
        if j==5:
           continue
        print(j,end=" ")    
    print()
    if i%2==0:
        break
    print(i,end=" ") """

"""for i in range(1,8):
    print(i)
else:
    print(i)
    print("done")"""


"""i=1
while i<=5:
    if i==3:
        continue
    print(i)
    i+=1
else:
    print(i)
    print("done")"""
    
    

"if user enters truck=t bus=b cars=c up to user enter stop the count of vehicle is countable and the charge id for each vehicle is different"

truck=0
bus=0
car=0
total=0
while True:
    v=input("Enter vehicle (t/b/c) or stop: ")
    if v=="t":
        truck=truck+1
        total=total+100
    elif v=="b":
        bus=bus+1
        total=total+80
    elif v=="c":
        car=car+1
        total=total+50
    elif v=="stop":
        break
    else:
        print("Invalid vehicle")
print("Total trucks:",truck)
print("Total buses:",bus)
print("Total cars:",car)
print("Total vehicles:",truck+bus+car)
print("Total collection:",total)
if car>=bus and car>=truck:
    print("most common vehicle is car")
elif bus>=car and bus>=truck:
    print("bus is the most common vehicle")
else:
    print("truck is the most common vehicle")
    
















    
