#empty set
s = set()
print(type(s))
#adding elements to set
s.add(1)
s.add(2)
s.add(3)
s.add(2)  # duplicate, will not be added
print(s)
#set methods
s = {1, 2, 3, 4, 5}
print(len(s))  # length of set
s.remove(3)  # remove element
print(s)
s.discard(10)  # discard element (no error if not found)
print(s)
s.pop()  # remove and return an arbitrary element
print(s)
s.clear()  # clear the set
print(s)
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print(s1.union(s2))  # union of sets
print(s1.intersection(s2))  # intersection of sets
print(s1.difference(s2))  # difference of sets
print(s1.symmetric_difference(s2))  # symmetric difference of sets
print(s1.issubset(s2))  # check if s1 is subset of s2
print(s1.issuperset(s2))  # check if s1 is superset of s2
print(s1.isdisjoint(s2))  # check if s1 and s2 are
