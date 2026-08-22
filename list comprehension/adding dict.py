# 8. GivenCreate a new dictionary where the value is "Expensive" if the price is greater than 10000, otherwise "Affordable".
products = {
    	    "Laptop": 65000,
    	    "Mouse": 500,
    	    "Keyboard": 1500,
    	    "Monitor": 12000
    	    }
p={i: "expensive" if products[i]>10000 else "affordable" for i in products
}
print(p)
