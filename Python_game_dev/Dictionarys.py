d={"name":"Aarav","age":"13","food":"ice cream"}
print(d)
for i in d:
    print(d[i])

print(d.keys())
print(d.values())

print(d["name"])

d["food"] = "burger"
print(d["food"])    

# Adding new element ---------

d["city"] = "Amsterdam"
print(d)

del(d["age"])
print(d)

