string_1='abcabcdaabbabcdea'
string_list=[i for i in string_1]
print(string_list)

hold=[]
main_hold=[]
counts=0
left,right=0,0

while left+right<=len(string_list)-1:
    if string_list[left+right] not in hold:
        hold.append(string_list[left+right])
        right+=1
    else:
        if counts<right:
            main_hold.append(string_list[left:left+right])
            counts=right
        left+=1
        hold=[]
        right=0
print(main_hold[-1])
        