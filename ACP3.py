dictionary = {"I": 2, "am": 2, "a": 1, "dictionary":2, "with":2, "keys": 3, "and":2, "values":1}
str(dictionary)
frequency = 0
a = 2
for key in dictionary:
  if dictionary[key] == a:
    frequency+=1
print("The number of keys that have the value of 2 is", frequency)