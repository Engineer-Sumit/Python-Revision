#Write a program that takes a sentence and prints:
    #Total characters (len())
    #Uppercase version
    #Lowercase version

sentence = input("Enter a sentence : ")

print("Total character :",len(sentence))
print("Uppercase :",sentence.upper())
print("Lowercase :",sentence.lower())

#Write a Python program that takes any word or sentence as input and prints:
    #The first character
    #The last character
    #The total number of characters

word = input("Enter a word :")

print("First character :",word[0])
print("Last character :",word[-1])
print("Total character :",len(word))