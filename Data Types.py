# 1) Create variables
name = "Pranshi Chadha"
age = 13
is_student = True
weight = 38.5

# 2) Print values
print("Name :", name)
print("Age :", age)
print("is_student :", is_student)
print("Weight :", weight)

# 3) Print types
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of is_student:", type(is_student))
print("Type of weight:", type(weight))

print("\nAfter Type Casting....")

# 4) Type casting
age = str(age)
print("Age after casting:", age)
print("New type of age:", type(age))

weight = int(weight)
print("Weight after casting:", weight)
print("New type of weight:", type(weight))