
# 9. Given: Create a new dictionary containing only students who passed, using dictionary comprehension.
students = {"Rahul": 35,"Anil": 72,"Priya": 81,"Sneha": 29,"Kiran": 65}
d={i:students[i] for i in students  if students[i]>=35}
print(d)
