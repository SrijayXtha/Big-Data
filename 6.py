# Exercise 6: Extract selected keys from dictionary

sample_dict = {"name": "Anderson", "age": 35, "salary": 5000, "city": "London"}
keys = ["name", "salary"]

new_dict = {}
for key in keys:
    if key in sample_dict:
        new_dict[key] = sample_dict[key]

print(new_dict)