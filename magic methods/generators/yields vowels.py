def vowels(x):
    for i in x:
        if i in "aeiouAEIOU":
            yield i
v=vowels("vidya")
for i in v:
    print(i)