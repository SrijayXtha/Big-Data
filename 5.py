# Exercise 5: Remove the first duplicate element of a list

numbers = [1, 2, 3, 2, 4, 5, 3]
seen = set()
duplicate_index = -1

for index, value in enumerate(numbers):
    if value in seen:
        duplicate_index = index
        break
    seen.add(value)

if duplicate_index != -1:
    removed_value = numbers.pop(duplicate_index)
    print("Removed first duplicate:", removed_value)
else:
    print("No duplicate found")

print("Updated list:", numbers)