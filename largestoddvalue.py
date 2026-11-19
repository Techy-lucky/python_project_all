s = str(input("enter the value : "))
print(s)
data = int(s)
arr=[]
# list1 = list(s)
# print(list1)
# if data%2==0:
#    for i in data:
#     data1 = s[:-1]
#     conv = int(data1)
#     print(conv)
# else:
#     print(data)
for i in s[0:]:
    # print(i)
    if int(i)%2!=0:
        arr.append(i)

    

print(str(arr))