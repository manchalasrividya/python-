methods = {"upper":str.upper,"lower":str.lower,"title":str.title}
text = input("enter a string:")
choice = input("choose upper,lower,or title:")
result = methods[choice](text)
print(result)