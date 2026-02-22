marks = {
    "sibun": 85,
    "anirudh": 92,
    "priya": 78,
    "rahul": 95,
    "sneha": 88,
    "vivek": 90,
    "deepa": 82

}
print(marks, type(marks))
print(marks["anirudh"])  # Accessing value by key
marks["priya"] = 80  # Modifying value
print(marks)
marks["arjun"] = 75  # Adding new key-value pair
print(marks)
del marks["deepa"]  # Deleting key-value pair
print(marks)
print(marks.keys())  # Getting all keys
print(marks.values())  # Getting all values
print(marks.items())  # Getting all key-value pairs

#dictionary methods
marks = {
    "sibun": 85,
    "anirudh": 92,
    "priya": 78,
    "rahul": 95,
    "sneha": 88,
    "vivek": 90,
    "deepa": 82
}
print(len(marks))  # length of dictionary
print(marks.get("rahul"))  # get value by key
print(marks.get("arjun", "Not Found"))  # get value with default
marks.update({"sneha": 90, "arjun": 75})  # update existing and add new
print(marks)
marks.pop("vivek")  # remove key-value pair
print(marks)
marks.popitem()  # remove last inserted key-value pair
print(marks)
marks.clear()  # clear dictionary
print(marks)
