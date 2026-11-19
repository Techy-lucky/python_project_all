# # numbers = [4, 5, 2, 4, 5, 2, 1, 3, 6, 7]

# # # 1. Create 8 empty boxes
# # boxes = [0, 0, 0, 0, 0, 0, 0, 0]

# # # 2. Drop a tally mark in the right box
# # for num in numbers:
# #     boxes[num] += 1

# # # 3. Show all occurrences at once
# # print("Here are the final counts:")
# # for i in range(len(boxes)):
# #     if boxes[i] > 0:  # Only print if the box actually has something in it
# #         print("Number", i, "appears", boxes[i], "times")

# # array = [1,2,5,3,2,3,6,7,1,4,7]
# # hashing = [0] * 11

# # for i in array:
# #     hashing[i] += 1

# # for j in range(len(array)):
# #     if hashing[j]>0:
# #         print(j,"->",hashing[j])

# # word1 = "listen"
# # word2 = "silent"

# # # Create 26 boxes for the alphabet (a to z)
# # boxes = [0] * 26

# # # Add tally marks for the first word
# # for letter in word1:
# #     box_number = ord(letter) - ord('a')
# #     boxes[box_number] += 1

# # # Remove tally marks for the second word
# # for letter in word2:
# #     box_number = ord(letter) - ord('a')
# #     boxes[box_number] -= 1

# # # Check if all boxes went back to exactly 0
# # is_anagram = True
# # for count in boxes:
# #     if count != 0:
# #         is_anagram = False

# # if is_anagram:
# #     print("Yes, they are anagrams!")
# # else:
# #     print("No, they are not anagrams.")

# # def anagram(n1,n2):
# #     freq = [0] * 10

# #     while(n1 != 0):
# #         last_digit = n1 % 10
# #         freq[last_digit] += 1
# #         n1 //=10

# #     while(n2 != 0):
# #         last_digit = n2 % 10
# #         freq[last_digit] -= 1
# #         n2 //=10

# #     for i in freq:
# #         if(i != 0):
# #             return False

# #     return True

# # n1 = 1221
# # n2 = 1212

# # res = anagram(n1,n2)

# # print(f"{n1} and {n2} are anagram : {res}")

# # def anagram(n1,n2):
# #     freq = [0] * 10

# #     while(n1 != 0):
# #         last_digit = n1 % 10
# #         freq[last_digit] += 1
# #         n1 //= 10  

# #     while(n2 != 0):
# #         last_digit = n2 % 10
# #         freq[last_digit] -= 1
# #         n2 //= 10

# #     for i in freq:
# #         if(i != 0):
# #             return False

# #     return True

# # n1 = 1221
# # n2 = 1212

# # res = anagram(n1,n2)

# # print(f"{n1} and {n2} are anagram : {res}")

# # n = [1,2,1,3,5,2,1,3,3,3,2,1,5]
# # feq = []

# # def countfreq(n,k):
# #     freq = [0] * 10

# #     while(n!=0):
# #         last_digit = n%10
# #         freq[last_digit] += 1
# #         n //=10

# #     res = []

# #     for i in freq:
# #         if i >= k:
# #             res.append

# #     return res

# # n =1346477867

# # res = countfreq(n,4)
# # print(res)

# def countfreq(n, k):
#     freq = [0] * 10

#     while n != 0:
#         last_digit = n % 10
#         freq[last_digit] += 1
#         n //= 10

#     res = []

#     # Loop through numbers 0 to 9 (the buckets)
#     for i in range(len(freq)):
#         # Check if the tally marks in bucket 'i' are at least k
#         if freq[i] >= k:
#             res.append(i)  # Add the digit 'i' to our result list

#     return res

# n = 1346477867

# # Checking for digits that appear at least 2 times
# res = countfreq(n, 2)
# print("Digits appearing at least twice:", res)

# # indesx shifting

# # ASCII table


n = [1,3,4,6,4,9,8,7,1,3,9]
freq = [0] * 10

for i in n:
    freq[i]+= 1

print(freq)