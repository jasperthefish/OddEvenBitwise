# Write a program to check if the user entered number is odd or even using only a bit-wise operator.

num = int(input("Enter a positive integer: "))
if num^1 == num+1:
    print("The number is even")
else:
    print("The number is odd")



print(6^1)
print((6^1)^7)
print((9^1)^10)