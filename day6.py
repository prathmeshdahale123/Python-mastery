# # Q1 Sum and average
# li = list(map(int, input("Enter values: ").split()))

# total = 0

# for el in li:
#     total += el

# mean = total / len(li) if li else None

# print(f"Total: {total}")
# print(f"Mean: {mean}")

# # Q2 Find minimum and maximum
# li = list(map(int, input("Enter values: ").split()))
# if not li:
#     print("List is empty.")
# else:
#     largest = li[0]
#     smallest = li[0]
#     for el in li:
#         if el > largest:
#             largest = el
#         if el < smallest:
#             smallest = el
#     print(f"Largest: {largest}")
#     print(f"Smallest: {smallest}")

# # Q3 Count even and odd elements
# li = list(map(int, input("Enter values: ").split()))
# even = 0 
# odd = 0
# for el in li:
#     if el % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print(f"No. of Even numbers: {even}")
# print(f"No. of Odd numbers: {odd}")

# # Q4 Reverse a list
# li = list(map(int, input("Enter Values: ").split()))
# rev = []
# for i in range(len(li)-1, -1, -1):
#     rev.append(li[i])
# print(rev)

# # Q5 Second-largest distinct element
# li = list(map(int, input("Enter Values: ").split()))
# if not li:
#     print(None)
# else:
#     largest = li[0]
#     second_largest = None
#     for el in li:
#         if el > largest:
#             second_largest = largest
#             largest = el
#         elif el < largest:
#             if second_largest is None or el > second_largest:
#                 second_largest = el
# print(second_largest)

# # Q6 Remove duplicates in order
# li = list(map(int, input("Enter Values: ").split()))
# new_list = []
# for el in li:
#     if el not in new_list:
#         new_list.append(el)
# print(new_list)

# # Q7 Move zeros to the end
# li = list(map(int, input("Enter Values: ").split()))
# new_list = []
# zero_count = 0
# for el in li:
#     if el == 0:
#         zero_count += 1
#     else:
#         new_list.append(el)
# new_list.extend([0]*zero_count)
# print(new_list)

# # Q8 Rotate a list right
# li = list(map(int, input("Enter Values: ").split()))
# k = int(input("Enter steps: "))
# if not li:
#     print([])
# else:
#   k = k % len(li)
#   print(li[-k:] + li[:-k])

# # Q8 Rotate a list right -- manual approach
# li = list(map(int, input("Enter Values: ").split()))
# k = int(input("Enter steps: "))

# if not li:
#     print([])
# else:
#     n = len(li)
#     k = k % n
#     new_list = [0] * n

#     for i in range(n):
#         new_index = (i + k) % n
#         new_list[new_index] = li[i]

#     print(new_list)