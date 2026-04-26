# Exercise 7: Convert two lists into a dictionary

list_one = ["one", "two", "three"]
list_two = [1, 2, 3]

result = {}
for key, value in zip(list_one, list_two):
    result[key] = value

print(result)