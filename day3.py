# # Q1 List all factors
# n = int(input("Enter a number: "))
# if n <= 0:
#     print("Invalid input")
# for i in range (1, n+1):
#     if n%i == 0: 
#         print(i, end=' ')

# # Q2 Right triangle
# n = int(input("Enter a number: "))
# for i in range(1, n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# # Q3 Number triangle
# n = int(input("Enter a number: "))
# for i in range(1, n+1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()

# # Q4 Fibonacci sequence
# n = int(input("Enter a number: "))
# a = 0
# b = 1
# if n<=0:
#     print("Invalid")
# elif n == 1:
#     print(a)
# else:
#     print(a, end=",")
#     print(b, end=",")
    
#     for i in range(3, n+1):
#         c = a + b
#         a, b = b, c
#         if i == n:
#             print(c)
#         else:
#             print(c, end=",")

# # Q5 Armstrong number
# n = int(input("Enter a number: "))
# og = n
# total = 0
# count = 0
# if n < 0:
#     print("Invalid")
# elif n == 0:
#     print("Armstrong")
# else:
#     while n>0:
#         n = n//10
#         count += 1
#     n = og
#     while n > 0:
#         total += (n % 10) ** count
#         n = n//10
#     print("Armstrong") if total == og else print("Not Armstrong")

## Q6 Perfect number
# Check whether a positive integer equals the sum of its positive proper divisors (excluding itself).
# n = int(input("Enter a number: "))
# if n <= 0:
#     print("Invalid")
# else:
#     total = 0
#     for i in range (1, n):
#         if n%i == 0:
#             total += i
#     if n == total:
#         print("Perfect")
#     else:
#         print("Not Perfect")

# # Q7 Primes in an interval
# # Read integers L and R; print all primes in the inclusive interval in ascending order.
# l = int(input("Enter L: "))
# r = int(input("Enter R: "))
# if l > r:
#     print("Invalid")
# else:
#     primes = []
#     for i in range(l, r+1):
#         is_prime = True
#         if i < 2:
#             continue
#         for j in range(2, i):
#             if i % j == 0:
#                 is_prime= False
#                 break
#         if is_prime:
#             primes.append(i)
#     print(primes) 

# # Q8 Greatest common divisor
# a, b = map(int, input("Enter values a & b: ").split())
# if a < 0 or b < 0:
#     print("Invalid")
# else:
#     gcd = 0
#     if a == 0:
#         gcd = b
#     elif b == 0:
#         gcd = a
#     else:
#         for i in range(1, min(a,b)+1):
#             if a % i == 0 and b % i == 0:
#                 gcd = i
#     print(gcd)
