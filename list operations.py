l=[]
l1=[1,2,3]
l2=[4,5,6]
l.append(l1)
l.append(l2)
print(l)
length=len(l)
print(length)
l3=l1+l2
print(l3)
if 2 in l1:
    print("present")
else:
    print("no")
for i in l1:
    print(i)
print(l1[2])
print(l1[:2])
