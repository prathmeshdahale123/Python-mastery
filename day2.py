# Q1. Sum of Natural Numbers

# num = int(input("Enter a number:"))
# if num < 0:
#     print("Invalid Input")
# else:
#     total = 0
#     for i in range(1, num + 1):
#         total += i
#     print(total)

# Q2. Multiplication Table
# n = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{n}*{i} = {n*i}")

# Q3. Factorial of a Number
# n = int(input("Enter a Number: "))
# if n < 0:
#     print("Invalid Input!")
# else:
#     fact = 1
#     while n > 0:
#         fact *= n
#         n -= 1
#     print(fact)

# Q4. Count Digits in a Number
# n = int(input("Enter a number: "))
# count = 0
# if n < 0:
#     n *= -1
# elif n == 0:
#     count = 1
# while n > 0:
#     n = n // 10
#     count += 1
# print(count)

# Q5. Sum of Digits
# n = int(input("Enter a number: "))
# if n < 0:
#     print("Invalid Input!")
# else:
#     total = 0
#     while n > 0:
#         total += n % 10
#         n = n // 10
#     print(total)


# # Q6. Reverse a number
# n = int(input("Enter a number: "))
# if n < 0:
#     print("Invalid Input!")
# else:
#     rev = 0
#     while n > 0:
#         rev = rev*10 + n % 10
#         n = n // 10
#     print(rev)

# # Q7. Palindrome Number
# n = int(input("Enter a Number: "))
# og = n
# if n < 0:
#     print("Invalid input!")
# else:
#     rev = 0
#     while n > 0:
#         rev = rev*10 + n % 10
#         n = n // 10
#     if og == rev:
#         print("Palidrome")
#     else:
#         print("Not a Palindrome")

# Q8. Prime Number Checker
n = int(input("Enter a Number: "))
is_prime = True
if n < 2:
    is_prime = False

for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break
if is_prime:
    print("Prime")
else:
    print("not prime")