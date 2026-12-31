#occuring of a number count
"""l=[10,20,10,29,30,40,30,44,40,50]
l1=[]
for i in l:
    if i not in l1:
        count=0
        for j in l:
            if i==j:
                count=count+1
        print(i,"occurs",count,"times")
        l1.append(i)"""

#Find all leaders in a list
"""l=[23,12,21,22,11]
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]<l[j]:
              break
    else:
       print(l[i],end=" ")"""
         
        
