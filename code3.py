num = [1,2,3,4,5,6]
even = lambda x :x % 2 == 0
square = [x**2 for x in num if even(x)]
print(square)