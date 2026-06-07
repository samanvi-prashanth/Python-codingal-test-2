def add(x,y) :
    return x + y
def sub(x,y) :
    return x - y
def mul(x,y) :
    return x * y
def div(x,y) :
    return x / y

try :
    operation = int(input("Choose your operation \n1.addition\n2.subtraction\n3.multiplication\n4.division\nEnter your choice(1,2,3,4) : " ))
    x = float(input("Enter your first number : "))
    y = float(input("Enter your second number : "))
    if operation == 1 :
       print(add(x,y))
    elif operation == 2 :
        print(sub(x,y)) 
    elif operation == 3 :
        print(mul(x,y))
    elif operation == 4 :
        print(div(x,y))
    else :
        raise ValueError
except ValueError :
    print("Input is invalid !")
except ZeroDivisionError :
    print("Division by zero is impossible !")