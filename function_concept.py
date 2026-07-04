'''Write
a
function
called
say_hello()
that
prints
'Welcome to Python!'
def say_hello():
    print("Welcome to python")
say_hello()'''
'''2  Write a function called add(a, b) that returns the sum of two numbers. 



  
def add(a,b):
    print(a+b)
add(5,9)'''
'''3What is the output of a function that has no return statement? Write a function to verify 
this.
def add(a,b):
    return(a+b)
add(2,4)'''


'''4.Write a function area_of_rectangle(length, width) that returns length * width. Call it with 
values 6 and 4. 
def area_of_rectangle(length,width):
    return(length*width)
print(area_of_rectangle(6,4))'''


'''parameters 1.  Write a function multiply(a, b, c) that returns the product of three numbers
def multiply(a,b,c):
    return(a*b*c)
print(multiply(3,4,5))'''

'''2.Create a function describe_pet(animal, name) that prints: 'My [animal] is named 
[name].' 
def describe_pet(animal,name):
    print(f"My {animal} is named {name}")
describe_pet("dog","puppy")'''

'''3.What happens if you call a function with fewer arguments than parameters? Try it and 
note the error. 
def describe_pet(animal,name):
    print(f"My {animal} is named {name}")
describe_pet("dog","kk","jj")'''

'''4.Write a function power(base, exponent) that returns base raised to exponent using the 
** operator.
def power(base,exponet):
    return(base**exponet)
print(power(3,4))'''

'''def full_name(first,middle,last):
    return(first + middle  + last)
print(full_name(f"manchala","sri","vidya"))'''

'''def intro(name,city,hobby):
    print(f"my name is {name}")
    print(f"i am from {city}")
    print(f"my hobby are {hobby}")
name = input()
city=input()
hobby=input()

intro(name,city,hobby)'''

'''def subract(a,b):
    return a-b
    
print(subract(10,3))
print(subract(3,10))'''

'''def bio(first_name , last_name , age):
    print(f"First name: {first_name} Last name: {last_name}")

    print(f"{age}")
bio("sri","vidya",21)'''

'''def bio(first_name , last_name , age):
    print(f"First name: {first_name} Last name: {last_name}")

    print(f"{age}")
bio("sri","vidya",21,77)'''

'''def send_email(to,subject,body):
    print(f"{to}")
    print(f"{subject}")
    print(f"{body}")
send_email("vidya","tcs joining date","ur joining date is on 5th july 2026")'''


'''def book_ticket(name,city_1,city_2, id):
    print(f"{name},{city_1},{city_2},{id}")
book_ticket(name = "Alice", city_1="delhi" ,city_2= "mumbai",id=2)'''

'''def power(base,exponent = 2):
    print(base ** exponent)
power(1)
power(4)'''

'''def connect(host,port = 3306 , protocol ='TCP'):
    print(f"host:{host},port : {port}, protocol :{protocol} ")
connect("vidya",3306,"TCP")
connect("sri" , 321,"udp")
connect("venni" , 454)
connect(4567)
connect("waste","dds")'''

'''def  func(age, name='guest'):
    print(f"{age},guest:{name}")
func(5,"vidya")'''

'''def discount_price(price,discount = 10):

    selling_price = int(input())
    discount = price - selling_price
    print(discount)
discount_price(100)'''

'''def multiply_all(*args):
    product = 1
    for i in args:
        product = i*product
    return product
print(multiply_all(2,3,4))'''

'''def display_tages(**kwargs):
    print(kwargs)
display_tages(name= "sri",age = 9,city = "knr")
'''

'''def describe_person(name,*hobbies):
    print(f"{name} my hobbies are {hobbies} ")
describe_person("vidya" , "chess","eatting","sleeping")'''

'''def f(*args):
    print(type(args))
f(1,2,3)'''

'''def describe_person(name,*hobbies):
    print(type(hobbies))
describe_person("vidya" , "chess","eatting","sleeping")
'''

'''def display_tages(**kwargs):
    print(type(kwargs))
display_tages(name= "sri",age = 9,city = "knr")'''

'''def create_html_tag(tag,**attributes):
    print(f"{tag}, href:{href} ,target:{target}")
create_html_tag("a",href = "https://google.com", target="_blank")'''

'''def mixed():
    a = input("enter ur name:")
    b = input("enter ur branch:")
    print(f"my name is {a} i am from {b}")
mixed()'''

'''def mixed(*args,**kwargs):

    a = input("enter ur name:")
    b = input("enter ur branch:")

    print(f"my name is {a} i am from {b}, {args},{kwargs} ")
args = input().split()

kwargs = input()
mixed("tt","yy","hh",hh = 6,yy=44),'''

'''def mixed(*args,**kwargs):

    a = input("enter ur name:")
    b = input("enter ur branch:")

    print(f"my name is {a} i am from {b}, {args},{kwargs} ")
args = input().split()

kwargs = input()
mixed(args,kwargs)'''
