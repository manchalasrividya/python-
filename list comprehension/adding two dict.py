# 7. Given two lists Create a dictionary where each username is mapped to its corresponding password using dictionary comprehension.

usernames = ["charan", "rahul", "priya", "sneha"]
passwords = ["abc123", "xyz456", "pqr789", "hello123"]
s={i:j for i,j in zip(usernames , passwords)}
print(s)


