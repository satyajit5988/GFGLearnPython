s1={10,20,30}
print(s1)


s2 = set([10,20,30])
print(s2)

s3={}
print(type(s3))
print(s3)

s4=set()
print(type(s4))
print(s4)

s={10,20}
print(s)
s.add(30)
print(s)
s.add(30)
print(s)
s.update([40,50])
print(s)
s.update({70,80},[60,90])
print(s)

s={10,20,30,40}
s.discard(50)
print(s)
s.discard(30)
print(s)
s.clear()
print(s)
del s


s={100,200,400,987,678}
print(len(s))
print(100 in s)
print(50 in s)

s1={2,4,6,8,10}
s2 ={3,6,9}

print(s1.union(s2))
print(s1|s2)
print(s1.intersection(s2))
print(s1&s2)
print(s1.difference(s2))
print(s1-s2)
print(s1.symmetric_difference(s2))
print(s1^s2)