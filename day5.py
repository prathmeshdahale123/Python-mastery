# # Q1 Count words
# s = input("Enter string: ")
# inside_word = False
# count = 0
# for ch in s:
#     if ch.isspace():
#         inside_word = False
#     elif not inside_word:
#         inside_word = True
#         count += 1
# print(count)

# # Q2 Longest word
# s = input("Enter string: ").split()
# longest_word = ""
# for word in s:
#     if len(word) > len(longest_word):
#         longest_word = word
# print(longest_word)

# # Q2 Longest word - without using split()
# s = input("Enter string: ")
# current_word = ""
# longest_word = ""
# for ch in s:
#     if not ch.isspace():
#         current_word += ch
#     else:
#         if len(current_word) > len(longest_word):
#             longest_word = current_word
#         current_word = ""
# if len(current_word) > len(longest_word):
#     longest_word = current_word

# print(longest_word)

# # Q3 Reverse word order
# s = input("Enter string: ").split()
# rev = ""
# for word in s:
#     rev = word + " " +  rev
# print(rev.strip())

# # Q4 Remove repeated characters
# s = input("Enter a String: ")
# new_string = ""
# for ch in s:
#     if ch not in new_string:
#         new_string += ch
# print(new_string)

# # Q5 Anagram check
# s1 = input("Enter first string: ").lower()
# s2 = input("Enter second string: ").lower()
# s1 = "".join(s1.split())
# s2 = "".join(s2.split())

# if len(s1) != len(s2):
#     print("Not Anagrams")
# elif sorted(s1) == sorted(s2):
#     print("Anagram")
# else:
#     print("Not Anagrams")

# # Q6 Count substring matches
# s = input("Enter string: ")
# pattern = input("Enter substring: ")

# count = 0

# if len(pattern) == 0:
#     print("Invalid")
# else: 
#     for i in range(len(s)-len(pattern)+1):
#         if s[i:len(pattern)+i] == pattern:
#             count += 1
#     print(count)


# # Q7 Run-length encoding
# s = input("Enter string: ")
# if len(s) == 0:
#     print("")
# else:
#     current_char = s[0]
#     count = 1
#     result = ""

#     for ch in s[1:]:
#         if ch == current_char:
#             count += 1
#         else:
#             result += current_char + str(count)
#             current_char = ch
#             count = 1
#     result += current_char + str(count)

#     print(result)


# Q8 Longest consecutive run
s = input("Enter string: ")
if len(s) == 0:
    print(None)
else:
    current_char = s[0]
    count = 1
    longest_char = s[0]
    longest_count = 1

    for ch in s[1:]:
        if ch == current_char:
            count += 1
        else:
            if count > longest_count:
                longest_char = current_char
                longest_count = count
            current_char = ch
            count = 1
    if count > longest_count:
        longest_char = current_char
        longest_count = count

    print((longest_char, longest_count))