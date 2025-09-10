print("Using temp variable:")
x=100
y=200

print(x)
print(y)

temp = x
x=y
y=temp

print("Swapped variables:")
print(x)
print(y)

print("--------------------------------------------------------------------")

print("Comma Assignment:")

x=100
y=200

print(x)
print(y)

x,y=y,x

print("Swapped variables:")
print(x)
print(y)
