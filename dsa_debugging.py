
array_1=[(1,2),(2,3),(4,1),(8,5)]
array_2=[]
array_3=[]
for i in array_1:
    array_2.append(i[1])
array_2.sort()
print(array_2)
left=0
for i in range(len(array_1)):
    for j in array_1:
        if array_2[left]==j[1]:
            array_3.append(j)
            left+=1