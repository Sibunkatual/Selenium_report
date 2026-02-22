a = (1,2,3342,False,"Sibun",3.14)
print(type(a))
print(a[0])
print(a[-1])
print(a[1:4])
print(a[::2])
print(len(a))
# tuple functions
b = (5,6,7,8,9)
print(len(b))  # length of tuple
print(b.count(7))  # count of element
print(b.index(8))  # index of element
# tuples are immutable
# b[0] = 10  # this will raise an error
print(b)
c = a + b  # concatenation
print(c)
d = b * 3  # repetition
print(d)
print(3 in b)  # check element in tuple
print(10 not in b)  # check element not in tuple
print(min(b))  # minimum element
print(max(b))  # maximum element
print(sum(b))  # sum of elements
print(sorted(b))  # sorted tuple

# unpacking
x, y, z, w, v, u = a
print(x)
print(y)

print(z)
print(w)
print(v)
print(u)
# nested tuples
nested = (1, 2, (3, 4), (5, 6))
print(nested[2][0])  # access nested tuple
print(nested[3][1])  # access nested tuple
# converting list to tuple
list1 = [10, 20, 30, 40]
tuple1 = tuple(list1)
print(tuple1)
# converting tuple to list
tuple2 = (50, 60, 70, 80)
list2 = list(tuple2)
print(list2)
# iteration
for item in a:
    print(item)
# tuple with single element
single_element = (100,)
print(type(single_element))
empty_tuple = ()
print(type(empty_tuple))
print(empty_tuple)
# slicing
print(a[1:5])
print(a[::-1])
print(a[::3])
print(a[-3:-1])
# tuple methods demonstration
tuple3 = (1, 2, 2, 3, 4, 4, 4)
print(tuple3.count(4))  # count occurrences of 4
print(tuple3.index(3))  # find index of 3
# nested tuple unpacking
nested_tuple = (1, (2, 3), 4)
a, (b, c), d = nested_tuple
print(a)
print(b)
print(c)
print(d)


# enter 7 students marks and print them sorted
marks = []
M1 = int(input("Enter marks of student 1: "))
marks.append(M1)
M2 = int(input("Enter marks of student 2: "))
marks.append(M2)
M3 = int(input("Enter marks of student 3: "))
marks.append(M3)
M4 = int(input("Enter marks of student 4: "))
marks.append(M4)
M5 = int(input("Enter marks of student 5: "))
marks.append(M5)
M6 = int(input("Enter marks of student 6: "))
marks.append(M6)
M7 = int(input("Enter marks of student 7: "))
marks.append(M7)
sorted_marks = sorted(marks)
print("Sorted marks: ", sorted_marks)

# enter 7 students marks and print them sorted using for loop
marks = []
for i in range(7):
    M = int(input(f"Enter marks of student {i+1}: "))
    marks.append(M)
sorted_marks = sorted(marks)
print("Sorted marks: ", sorted_marks)


