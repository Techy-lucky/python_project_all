nums = [1,2,3,1,3]
total = 0
arr = []
for i in nums:
    if nums.count(i) == 1:
        arr.append(i)
print(arr)
for j in arr:
    total = total + j
print(total)