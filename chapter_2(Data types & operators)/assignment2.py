# 💻 Section B: Coding Questions
        # 1️⃣ Smart Temperature Converter
        # Take input in Celsius and print its equivalent in Fahrenheit and Kelvin.
        # (Use explicit type conversion and arithmetic operators.)
                #  Formula:
                # Fahrenheit = (C × 9/5) + 32

                # Kelvin = C + 273.15

celsius = int(input("Enter temperature in celsius : "))

# Fahrenheit 
Fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit : ",Fahrenheit)

# Kelvin
Kelvin = celsius + 273.15
print("Kalvin : ",Kelvin)

# 2️⃣ Bill Split Calculator
        # Write a program that takes total bill amount and number of friends as input.
            # Calculate how much each person will pay.
            # Also print the data type of each variable used.
            # (Hint: use float() and division operator)

bill = float(input("Total bill : "))
friends = float(input("Friends : "))

# calculated how much each person will pay
pay = bill/friends
print("Each will pay : ",pay)

# print the data type of each varaiable
print("data Type of bill : ",type(bill))
print("data type of friends : ",type(friends))

# 🧠 Section C: Application / Output-Based
        # Predict the output:
            # x = 5
            # y = 2.0
            # print(x // y)
            # print(x ** y)

        # Identify and correct the error:
            # if = 10
            # print(if)

# predict the output
x = 5
y = 2.0

print(x // y)
print(x **y)

# identify the correct error
# if = 10  (The correct error is that the variable is taken,these variables is reserved in python keywords.)
#     print(if)