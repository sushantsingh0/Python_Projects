'''

This is just a simple calculator for 2 numbers

'''

print ("\n\n\n\nThis is a just simple calculator for 2 numbers") 
try:
    a= int (input("\nPlease type your first number:- "))
    b= int (input("\nPlease type your second number:- "))

    print ("\nWhat kind of operation do you want to perform? " \
    "\n1. Press + for addition \n2. Press - for subtraction\n3. Press * for multiplication\n4. Press / for division ")
    c = input ("Enter operation:- ")

    match c:
        case "+":
            print (f"Your result:- '{a+b}' ") 
        case "-": 
            print (f"Your result:- '{a-b}' ")
        case "*": 
            print (f"Your result:- '{a*b}' ")
        case "/": 
            print (f"Your result:- '{a/b}' ")
        case default:
            print ("We have found an error")

except Exception as e:
    print ("This is not a correct way to type the number")