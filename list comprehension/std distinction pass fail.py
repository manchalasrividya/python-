# Student Result System Given: Using dictionary comprehension, create a new dictionary where each student's name is mapped to:

# "Distinction" if marks are >= 75
# "Pass" if marks are >= 40
# "Fail" otherwise

marks = {"Rahul": 85,"Anil": 32,"Priya": 76,"Sneha": 45,"Kiran": 28}
s={i: "Distinction" if marks[i]>=75
   else "pass" if marks[i]>=40
   else "Fail" for i in marks}
print(s)