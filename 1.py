# Exercise 1: Fibonacci series up to 10 terms

a = 0
b = 1

for _ in range(10):
    print(a, end=" ")
    a, b = b, a + b

print()