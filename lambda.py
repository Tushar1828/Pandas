# Map, Filter and Reduce
# map() to square every element

# arr = [1, 2, 3, 4, 5]

# result = list(map(lambda x: x ** 2, arr))

# print(result)

# filter() to get even numbers

# arr = [10, 15, 20, 25, 30, 35]

# result = list(filter(lambda x: x % 2 == 0, arr))

# print(result)

# Convert all names into uppercase using map()

# names = ["amit", "rahul", "neha"]
# result = list(map(lambda x: x.upper(), names))

# print(result)

# Filter numbers greater than 50

# arr = [10, 60, 30, 80, 90, 20]
# result = list(filter(lambda x: x > 50, arr))

# print(result)

# the maximum number using reduce()
# from functools import reduce

# arr = [10, 50, 20, 90, 30]

# result = reduce(lambda a, b: a if a > b else b, arr)

# print(result)

# the sum of two numbers using lambda
# add = lambda a,b: a + b
# print(add(1099, 2099))

# Filter names starting with A
# names = ["Amit", "Rahul", "Ankit", "Neha", "Arjun"]
# result = list(filter(lambda x: x.startswith("A"), names))

# print(result)

# names = ["Amit", "Rahul", "Ankit", "Neha", "Arjun"]
# result = list(filter(lambda x: x.startswith("A"), names))

# print(result)
# names = ["Tushar", "Rahul", "Tanush", "Neha", "Arjun"]
# result = list(filter(lambda x: x.startswith("T"), names))

# print(result)

# word lengths using map()
# words = ["Python", "Java", "C++", "Django"]
# result = list(map(lambda x: len(x), words))

# print(result)

# total marks using reduce()

from functools import reduce

marks = [80, 75, 90, 85]
total = reduce(lambda a, b: a + b, marks)

print(total)