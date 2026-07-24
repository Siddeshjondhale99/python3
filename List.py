
# l = [2,3,-1,5,-6,7]
# print the posiyive and the negative integer
# print("positive integer")
# for i in l:
#     if i >= 0:
#         print(i)
# print("negative integer")
# for i in l:
#     if i < 0:
#         print(i)

 # print the mean of the list
# l=[1,2,3,4,5,6,7,8,9,10]
#
# sum=0
# for i in l:
#     sum = sum+ i
# print(sum/len(l))

# find the greatest element from the lsit 
l = [20,15,36,40,9]

greatest = l[0]
index = 0

for i in range(len(l)):
    if l[i] > greatest:
        greatest = l[i]
        index = i
print(f"greatest element is {greatest} and the index is {index}")