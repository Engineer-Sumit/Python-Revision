# 1. Ask the user for their 3 favorite movies and store them in a list. 

movies1 = input("Enter favorite movie 1 : ")
movies2 = input("Enter favorite movie 2 : ")
movies3 = input("Enter favorite movie 3 : ")

favoritemovie = []
favoritemovie.append(movies1)
favoritemovie.append(movies2)
favoritemovie.append(movies3)

print(favoritemovie)

# 2. Create a tuple of marks (87, 64, 33, 95, 76) and print the highest and lowest marks using max() and min().

marks = (87, 64, 33, 95, 76)

print("Highest marks :",max(marks))
print("lowest marks :",min(marks))

# 3. Write a program to check grade based on marks (A/B/C/D) using if-elif-else.

marks = int(input("Enter your marks :"))

if(marks>=90):
    print("your grade is A")
elif(marks>=80):
    print("tour grade is B")
elif(marks>=70):
    print("your grade is C")
else:
    print("your grade is D")