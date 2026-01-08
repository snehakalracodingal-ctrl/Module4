nums = [1, 2, 3, 4, 5]
def sq(n):
    return n*n
square = list(map(sq, nums))
print("Square of numbers in list")
print(square)

#example 2
def myfunc(n):
  return len(n)

x = list(map(myfunc, ('apple', 'banana', 'cherry')))
print(x)