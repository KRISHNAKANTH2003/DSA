ip=[100, 4, 200, 1, 3, 2,300]
ip.sort()
cons=[]
left,right=0,1
while right<(len(ip)-1):
    if ip[right]-ip[left]!=ip[right+1]-ip[right]:
        print(right)
        cons.extend(ip[left:right+1])
        left = right+1
        right+=2

    right+=1


print(cons)