#Create a function called tree with parameters monkey_count,fruit_type,fruit_count.This function should calculate the time taken by total monkeys to completely at the fruits and print the details.
def tree(monkey_count, fruit_type,fruit_count):


    d = {"mangoes": 2 , "apple":3 ,"oranges" : 4}

    time= d[fruit_type.lower()]
    x = int(fruit_count / monkey_count)
    total_time = x * time
    print(total_time)
tree(3,"apple",5)

