# 1-mashq
nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: x**2, nums))
print(result)

# 2-mashq
a = [1, 2, 3]
b = [4, 5, 6]
result = list(map(lambda x, y: x + y, a, b))
print(result)


# 3-mashq
words = ["salom", "python", "map"]
result = list(map(lambda x: x.upper(), words))
print(result)

# 4-mashq
nums = [1, 2, 3, 4, 5, 6]
result = list(filter(lambda x: x % 2 == 0, nums))
print(result)



# 5-mashq
words = ["salom", "dasturlash", "map", "lambda", "talaba"]
result = list(filter(lambda x: len(x) > 5, words))
print(result)


# 6-mashq
nums = [1, 2, 4, 5, 7, 10, 13]
result = list(filter(lambda x: x % 3 == 1, nums))
print(result)


# 7-mashq
nums = [3, 5, 7, 10]
result = list(map(lambda x: (x*2 if x*2 <= 10 else (x*2) % 10), nums))
print(result)



# 8-mashq
words = ["salom", "python", "dunyo"]
result = list(map(lambda x: x.capitalize(), words))
print(result)


# 9-mashq
a = [2, 3, 4]
b = [1, 2, 3]
result = list(map(lambda x, y: x * y, a, b))
print(result)

