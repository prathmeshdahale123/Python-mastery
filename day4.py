# # Q1 Character classification
# s = input("Enter string: ")
# upper = 0
# lower = 0
# space = 0
# digit = 0
# other = 0
# for ch in s:
#     if ch.isupper():
#         upper += 1
#     elif ch.islower():
#         lower += 1
#     elif ch.isspace():
#         space += 1
#     elif ch.isdigit():
#         digit += 1
#     else:
#         other += 1
# print(f"UpperCase: {upper}")
# print(f"lowerCase: {lower}")
# print(f"Whitespaces: {space}")
# print(f"Digits: {digit}")
# print(f"Other: {other}")

# # Q2 Count vowels and consonants
# s = input("Enter string: ")
# vowels = 0
# consonants = 0
# for ch in s:
#     if (ch>="a" and ch<="z") or (ch>="A" and ch<="Z"):
#         ch = ch.lower()
#         if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch =="u":
#             vowels += 1
#         else:
#             consonants += 1
# print(f"Vowels: {vowels}, Consonants: {consonants}")

# # Q3 Reverse a string
# s = input("Enter string: ")
# rev = ""
# for ch in s:
#     rev = ch + rev
# print(rev)

# # Q4 String palindrome
# s = input("Enter string: ")
# s = s.lower()
# rev = ""
# for ch in s:
#     rev = ch + rev
# if rev == s:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# # Q5 Count character occurrences
# s = input("Enter string: ")
# target = input("Enter Target charector: ")
# if len(target) != 1:
#     print("Invalid target")
# else:
#     count = 0
#     for ch in s:
#         if ch == target:
#             count += 1
#     print(count)

# # Q6 Remove whitespace
# s = input("Enter string: ")
# new_string = ""
# for ch in s:
#     if ch.isspace():
#         continue
#     new_string = new_string + ch
# print(new_string)

# # Q7 Toggle letter case
# s = input("Enter string: ")
# new_string = ""
# for ch in s:
#     if ch.isupper():
#         ch = ch.lower()
#     elif ch.islower():
#         ch = ch.upper()
#     new_string = new_string + ch
# print(new_string)

## Q8 First occurrence index
# s = input("Enter string: ")
# target = input("Enter Target charector: ")
# index = -1
# for i,ch in enumerate(s):
#     if ch == target:
#         index = i
#         break
# print(index)

# # Q8 First occurrence index(using indexing)
# s = input("Enter string: ")
# target = input("Enter Target charector: ")
# index = -1
# for i in range(len(s)):
#     if s[i] == target:
#         index = i
#         break
# print(index)