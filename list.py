l=[10,20,30,40,50]

print(l)
print(l[3])
print(l[-1])

l.append(30)
print(l)

l.insert(1,15)
print(l)

print(15 in l)

print(l.count(30))
print(l.index(30))
print(l.index(30,4,7))

l.remove(20)
print(l)
print(l.pop())
print(l)
print(l.pop(2))
print(l)

del(l[0])
print(l)

del(l[0:2])
print(l)

l = [111,222,333,888,444,555]

print(max(l))
print(min(l))
print(sum(l))

l.reverse()
print(l)

l.sort()
print(l)

l=[111,"wse"]
l.reverse()
print(l)


l = ["def","xyz", "gfg","abc"]

print(l)

print(max(l))
print(min(l))

l.reverse()
print(l)

l.sort()
print(l)

