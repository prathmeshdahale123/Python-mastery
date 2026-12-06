# Even or odd
# a = int(input("Enter a Number: "))

# if a % 2 == 0 :
#     print("Even")
# else:
#     print("Odd")

# Q2 positive or negative 
# num = int(input("Enter a no.:"))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")


# Q3. Largest of Three Numbers
# a, b, c = map(int, input("Values:").split())
# if a>=b and a>=c:
#     print(a)
# elif b>=a and b>=c:
#     print(b)
# else:
#     print(c)

# Q4. Divisibility Check
# Take a number and determine whether it is divisible by both 5 and 11, only 5, only 11, or neither.
# num = int(input("Enter a number:"))

# if num % 5 == 0 and num % 11 == 0:
#     print("Divisible by both 5 and 11")
# elif num % 5 == 0:
#     print("Divisible by 5")
# elif num % 11 == 0:
#     print("Divisible by 11")
# else:
#     print("Niether divisible by 5 nor by 11")


# Q5. Student Grade Calculator
# marks = int(input("Enter marks:"))

# if 90 <= marks <= 100:
#     print("Grade A")
# elif 75 <= marks <= 89:
#     print("Grade B")
# elif marks>=60 and marks<=74:
#     print("Grade C")
# elif marks>=40 and marks<=59:
#     print("Grade D")
# elif marks>=0 and marks<=39:
#     print("Fail")
# else:
#     print("Invalid Marks")

# Q6. Leap Year Checker
# year = int(input("Enter year: "))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("Leap Year")
# elif year % 400 == 0:
#     print("Leap Year")
# else:
#     print("Not a Leap Year")

# Q7 second largest
# a,b,c = map(int, input("Enter 3 numbers:").split())
# if a == b == c:
#     print("No second largest")
# elif a == b and a > c:
#     print(c)
# elif b == c and b > a:
#     print(a)
# elif a == c and a > b:
#     print(b)

# elif a>= b and a>=c:
#     if b>c:
#         print(b)
#     else:
#         print(c)
# elif b>= c and b>=a:
#     if a>c:
#         print(a)
#     else:
#         print(c)
# else:
#     if a>b:
#         print(a)
#     else:
#         print(b)


# Q8. Electricity Bill Calculator
# units = int(input("Enter units consumed: "))
# if units < 0:
#     print("Invalid Input")
# elif units <= 100:
#     print(5*units)
# elif 100 < units <= 200:
#     print(500 + (units-100)*7)
# elif units > 200:
#     print(500 + 700 + (units-200)*10)

