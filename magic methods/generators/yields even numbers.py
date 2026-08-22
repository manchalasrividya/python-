def even(N):
    for i in range(1,N+1):
        if i%2==0:
            yield i
e=even(25)
for i in e:
    print(i)
