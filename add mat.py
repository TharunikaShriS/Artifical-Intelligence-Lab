r1=int(input(":"))
c1=int(input(":"))
r2=int(input(":"))
c2=int(input(":"))
mat1=[]
for i in range(0,r1):
    row=[]
    for j in range(0,c1):
        val=int(input("::"))
        row.append(val)
    mat1.append(row)
mat2=[]
for i in range(0,r2):
    row=[]
    for j in range(0,c2):
        val=int(input("::"))
        row.append(val)
    mat2.append(row)
mat=[]
for i in range(0,r1):
    row=[]
    for j in range(0,c2):
        row.append(0)
    mat.append(row)
for i in range(0,r1):
    for j in range(0,c2):

            mat[i][j]=mat1[i][j]+mat2[i][j]
for i in range(0,r1):
    for j in range(0,c2):
        print(mat[i][j],end=" ")