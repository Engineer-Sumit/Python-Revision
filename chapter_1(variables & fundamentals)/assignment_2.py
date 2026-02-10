# question - Take diameter as input and calculated the area of a circle.

diameter = int(input("Enter the diameter of the circle : "))

radius = diameter / 2

area = 3.14 * (radius ** 2)
print("The radius of the circle : ", radius)
print("The area of the circle : ", area)