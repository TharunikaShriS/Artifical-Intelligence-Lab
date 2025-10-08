r1=int(input(":"))
c1=int(input(":"))
mat1=[]
for i in range(0,r1):
    row=[]
    for j in range(0,c1):
        val=int(input("::"))
        row.append(val)
    mat1.append(row)
for i in range(r1):
    for j in range(c1):
        print(mat1[j][i])
