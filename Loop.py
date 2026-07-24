# print the 5 table

# for i in range(1,11):
#     a = 5 * i
#     print(a)

# for i in range(5,51,5):
#     print(i)
#
# for i in range(2,21,2): # method second for printing the table
#     print(i)

# n = int(input("Enter the table :- "))
#
# for i in range(n , (n*10)+1 , n):
#     print(i)

# a = "siddesh jondhale good boy"
#
# for i in range(len(a)):
# #     print(a[i]) # by the index method
#
# b = "aditya is the bad boy"
#
# for i in b:
#     print(i) #by the direct method


# break , continue, else

for i in range(1,21):
    if i == 22:
        print("break is excuted")
        break
    print(i)
else:
    print("break is not excuted")