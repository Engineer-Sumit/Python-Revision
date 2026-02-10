# Write a program that takes your favorite food name as input and prints:
    # The middle 3 character
    # The last 2 character

str = input("Enter your favorite food name : ")
mid = len(str)//2
last = str[-2:]

middle3character = str[mid-1:mid+2]
print(middle3character)

print(last)