a = int(input("Give the me number:- "))
b = int(input("Give the me number:- "))

try:
    c = b/a
    print(int(c))
except ZeroDivisionError:
    print("can not div by zero")
