#
# a = {1:"siddesh",2:"aditya",3:"mangesh"}
#
#
# b = a
#
# b[2] = "maharaja"
#
# print(a)
# print(b)
#
# # able to perform the crud value

# d1 = {10:100,20:200,30:300,40:400}
#
# d2 = {40:600,50:600,70:500}
#
# for i in d2:
#     d1[i] = d2[i]
#
# print(d1.items())

# d1 = {10:100,20:200,30:300,40:400}
#
# sum = 0
# for i in d1:
#     sum  += d1[i]
#
# print(sum)

# a = [1,1,1,1,1,2,2,2,2,5,6,2,62,75,3,33,4]
#
# d1 = {}
# print(d1.type)
#
# for i in a:
#     if i in d1.keys():
#         d1[i] += 1
#     else:
#         d1[i] = 1
#
# print(d1)


d1 = {10:100,20:200,30:300,40:400}

d2 = {40:600,50:600,70:500}

for i in d2:
    if i in d1.keys():
        d1[i] += d2[i]
    else:
        d1[i] = d2[i]
print(d1)
