# Methods in list

# lists are mutable
marks = [99, 85, 70, 60]
print(marks)

# Modifying elements
marks[1] = 73 # list are changeable
print(marks)

#  strings are Immutable
# name = "sumit"
# name[1] = "s"
# print(name)

# slicing
print(marks[1:3])

# list functions
print(max(marks))
print(min(marks))

# common list methods
#.append(element)
marks.append(62)
print(marks)

#.insert(index, element)
marks.insert(4, 65)
print(marks)

#.remove(element)
marks.remove(65)
print(marks)

#.pop(index) remove element at index
marks.pop(3)
print(marks)

# .sort() sorts list in ascending order
marks.sort()
print(marks)

# .reverse() reverses the list
marks.reverse()
print(marks)