# Write a program that:
    # Takes a sentence as input
    # Converts it to lowercase
    # Replaces all spaces " " with underscores "_"
    # Prints the new string

str = input("Enter a sentence : ")

print(str.lower())
newString = (str.replace(" ", "_"))
print("New string : ",newString)