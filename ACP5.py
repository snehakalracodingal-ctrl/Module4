numbers = int(input("Input a number: "))
list_1 = [i for i in range(numbers) if i % 2 == 1]
print(list_1)


#without list comprehension
numbers = int(input("Input a number: "))
list_1 = []
for i in range(0,numbers):
  if i%2 == 1:
    list_1.append(i)
  else:
    continue
print(list_1)

#without list comprehension
fruits = ["apple","banana","orange","kiwi","mango","pineapple","pomegranate"]
new_fruits = []

for fruit in fruits:
    new_fruits.append(fruit.capitalize())

print(new_fruits)

#with list comprehension
fruits = ["apple","banana","orange","kiwi","mango","pineapple","pomegranate"]

new_fruits = [fruit.capitalize() for fruit in fruits]

print(new_fruits)
