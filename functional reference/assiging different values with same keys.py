def greet(name):
    return f"hello,{name}"
func = {"hello":greet,
        "hi":greet,"welcome":greet}
print(func["hello"]("vidya"))
print(func["hi"]("sri"))