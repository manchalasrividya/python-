# 4. Given a list containing duplicate numbers, create a set containing only the unique even numbers using set comprehension.
numbers = [10, 15, 10, 20, 25, 20, 30, 35, 30]
s={i for i in numbers if i%2==0}
print(s)