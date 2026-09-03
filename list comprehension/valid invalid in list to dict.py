usernames = ["admin", "charan", "root", "guest", "developer"]
d={i: "valid" if len(i)>5 else "invalid" for i in usernames}
print(d)