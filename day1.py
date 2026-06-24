print ( "Hello World!")
print ( "Welcome to Python programming!")

print ( "This is my first Python program.")

2 + 3 
print ( 2 + 3 )



name1 = "Jordan"
age1 = "29"
print (age1,name1)
print ("Hello, welcome " + name1 + "!" + " Please confirm that you are " + age1 + " years old.")

nameoutput = "Hello, welcome " + name1 + "!" + " Please confirm that you are " + age1 + " years old."
print (nameoutput)

name2 = "Becca"
age2 = "25"
print (age2,name2)
print ("Hello, welcome " + name2 + "!" + " Please confirm that you are " + age2 + " years old.")
print (nameoutput)


print (nameoutput)

print(name1,age1)
print(name2,age2)


#name = input("what is your name, Sir?")
#print('Hi',name)
 
#Above is illustrating input function, where the user can input their name and it will be printed out. Relying on the user to input something in the console(or app) so that python can output result

#color = input("what is your favorite color, Sir?")
#print("your favorite color is", color,"I like your choice!")

#just cleaning up the code above. 

#name = input("What is your name, Sir?")
#print(f"Hi. {name}!")

#color = input("What is your favorite color, Sir?")
#print(f"Your favorite color is {color}. I like your choice!")

#f-strings are a way to format strings in Python. They allow you to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and then formatted using the format() protocol.
#curly braces {} are used to indicate where the expressions should be inserted into the string. The f before the string indicates that it is an f-string.

#a = int(input("Enter first number:"))
#b = int(input("Enter second number:"))
#print("Sum:", a + b)
#print("Difference:", a - b)
#print("Product:", a * b)
#print("Division:", a / b)   

#Above is a simple calculator program that takes two numbers as input from the user and performs basic arithmetic operations (addition, subtraction, multiplication, and division) on them. The results are then printed to the console.

#age = int(input("Enter your age: "))

#if age >= 18:
    #print("Congratulations! You are eligible to vote.")
#else:
    #print("Sorry, you are not eligible to vote yet. You must be at least 18 years old.")

#Above is a simple program that checks if the user is eligible to vote based on their age. It prompts the user to enter their age, and then uses an if-else statement to determine if they are 18 or older. If they are, it prints a message saying they are eligible to vote; otherwise, it informs them that they are not eligible yet.

#gender = input("Are you a boy or a girl? ")
#
#if gender == "Girl" or gender == "girl":
#    print("You are not allowed into the Boys Club.")
#if gender == "Boy" or gender == "boy":
#    print("Welcome to the boys club! You are allowed to enter.")
#else:
#    print("INVALID INPUT. Please enter either 'Boy' or 'Girl'.")

#gender = input("Are you a boy or a girl? ").lower()
#
#if gender == "girl":
#    print("You are not allowed into the Boys Club.")
#elif gender == "boy":
#    print("Welcome to the boys club! You are allowed to enter.")
#else:
#    print("INVALID INPUT. Please enter either 'Boy' or 'Girl'.")

#above cleans up the code by using the .lower() method to convert the input to lowercase, making the comparison case-insensitive. It also uses an elif statement for better readability and structure.

for i in range(8):
    print("Interation:", i)