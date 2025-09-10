print(id(5))

a=10

print(id(a))

b=a

print(id(b))

c = 20

print(a is b)  ### Gives true output as identity of both variables is same ####
print(c is b)  ### Gives false output as identity of both variables is different ####
