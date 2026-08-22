# 6. Given Create a new dictionary using dictionary comprehension where each student's name is mapped to "Pass" or "Fail".
students = {
    	    "Rahul": 75,
    	    "Anil": 32,
    	    "Priya": 56,
    	    "Sneha": 28
    	    }
d={ i:"pass" if students[i]>=40 else "fail" for i in students}
print(d)
