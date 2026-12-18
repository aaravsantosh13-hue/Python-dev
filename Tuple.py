my_tuple = ("mango", 1, "apple", 2, "peach", 3)
print(my_tuple)
for i in my_tuple:
    print(i)

# indexing:

print(my_tuple[0])
print(my_tuple[1:6]) # slicing (slicing = extracting a portion of a tuple.)
print(my_tuple[-1])

# concatenation

t1 = ("hello", 1, 2)
t2 = ("bye", 3, 4)

t3 = t1+t2 
print(t3)

# repetation

print(t1*3)
print(len(t1))

# packing

student = ("Aarav", 13, "Python")
print(student) # packing
name,age,subject = student

print(name) # unpacking
print(age) # unpacking
print(subject) # unpacking