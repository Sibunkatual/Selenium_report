friends = ["Apple", "false", 42, "Banana", None, "Cherry"]
print(friends[0])
friends[1] = "Orange"
print(friends[1])
print(friends[-1])
print(friends[1:4]) 
print(friends[::2])
print(len(friends))

#list functions
friends = ["Apple", "false", 42, "Banana", None, "Cherry"]
print(len(friends))  # length of list
friends.append("Mango")  # add element to end
print(friends)
friends.insert(2, "Grapes")  # insert element at index 2
print(friends)
friends.remove("false")  # remove element by value
print(friends)
friends.pop()  # remove last element
print(friends)
friends.pop(1)  # remove element at index 1
print(friends)
friends.sort(key=str)  # sort list
print(friends)
friends.reverse()  # reverse list
print(friends)
friends.extend(["Pineapple", "Kiwi"])  # extend list
print(friends)
print(friends.index("Banana"))  # index of element
print(friends.count("Apple"))  # count of element
friends.clear()  # clear list
print(friends)