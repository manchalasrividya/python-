# 5. Given a list of words, create a set containing the lengths of the words using set comprehension.
words = ["Python", "Java", "C", "Django", "Python"]
s={len(i) for i in words }
print(s)
