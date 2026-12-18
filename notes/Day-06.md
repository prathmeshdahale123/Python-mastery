# Day 06 — Lists and Arrays

## 1. Taking List Input

```python
li = list(map(int, input().split()))
```

- `input()` accepts input as a string.
- `split()` separates values using whitespace.
- `map(int, ...)` converts each value into an integer.
- `list()` converts the map object into a list.

Example:

```text
Input: 10 20 30 40
Output: [10, 20, 30, 40]
```

For comma-separated input:

```python
li = list(map(int, input().split(",")))
```

---

## 2. Checking for an Empty List

```python
if not li:
    print("List is empty")
```

Equivalent to:

```python
if len(li) == 0:
    print("List is empty")
```

Empty lists evaluate to `False`, while non-empty lists evaluate to `True`.

Always check for an empty list before:
- Accessing `li[0]`.
- Dividing by `len(li)`.
- Performing modulo with `len(li)`.

---

## 3. Initializing Variables Correctly

Different problems require different initial values.

| Problem | Initial value |
|---|---|
| Sum | 0 |
| Product | 1 |
| Count | 0 |
| Largest | li[0] |
| Smallest | li[0] |
| Second largest distinct | None |
| New list | [] |

Avoid initializing largest and smallest with zero because the list may contain entirely positive or negative values.

Alternative initialization:

```python
largest = float("-inf")
smallest = float("inf")
```

---

## 4. List Traversal

### Forward traversal using elements

```python
for el in li:
    print(el)
```

### Forward traversal using indices

```python
for i in range(len(li)):
    print(li[i])
```

### Backward traversal using indices

```python
for i in range(len(li) - 1, -1, -1):
    print(li[i])
```

Remember:

```python
range(start, stop, step)
```

- Start is inclusive.
- Stop is exclusive.
- Positive step moves forward.
- Negative step moves backward.

Example:

```python
list(range(4, -1, -1))
```

Output:

```text
[4, 3, 2, 1, 0]
```

---

## 5. List Methods and Operations

### append()

Adds a single element to the end of a list.

```python
li = [1, 2]
li.append(3)
```

Output:

```text
[1, 2, 3]
```

### extend()

Adds individual elements from an iterable.

```python
li = [1, 2]
li.extend([3, 4])
```

Output:

```text
[1, 2, 3, 4]
```

### append() vs extend()

```python
li = [1, 2]
li.append([3, 4])
```

Output:

```text
[1, 2, [3, 4]]
```

```python
li = [1, 2]
li.extend([3, 4])
```

Output:

```text
[1, 2, 3, 4]
```

### List concatenation

```python
[1, 2] + [3, 4]
```

Output:

```text
[1, 2, 3, 4]
```

Concatenation creates a new list.

### List repetition

```python
[0] * 5
```

Output:

```text
[0, 0, 0, 0, 0]
```

Useful for:
- Initializing a fixed-size list.
- Adding a specific number of zeros.
- Creating placeholder elements.

```python
new_list.extend([0] * zero_count)
```

---

## 6. Membership Operators

### in

Checks whether an element exists in a collection.

```python
3 in [1, 2, 3]  # True
```

### not in

Checks whether an element does not exist in a collection.

```python
4 not in [1, 2, 3]  # True
```

Useful for removing duplicates while preserving order.

Important:
- List membership takes O(n) time in the worst case.
- Using membership inside a loop can result in O(n²) time complexity.

---

## 7. Understanding None

`None` represents the absence of a value.

```python
second_largest = None
```

Useful when a valid value may not exist yet.

Check using:

```python
if second_largest is None:
    ...
```

Avoid numeric comparisons directly with None.

```python
5 > None  # TypeError
```

---

## 8. Short-Circuit Evaluation

Python stops evaluating a logical expression when its result is already determined.

### OR operator

```python
True or expression
```

The second expression is not evaluated.

### AND operator

```python
False and expression
```

The second expression is not evaluated.

Example:

```python
second_largest is None or el > second_largest
```

If `second_largest` is None, Python skips the second comparison.

This prevents TypeError.

The order of conditions matters.

---

## 9. Second-Largest Distinct Element

Maintain two variables:

- largest
- second_largest

Three possible situations:

### Case 1: Current element is greater than largest

- Previous largest becomes second largest.
- Current element becomes largest.

### Case 2: Current element is smaller than largest

- Check whether second largest is None.
- Otherwise, check whether the current element improves second place.

### Case 3: Current element equals largest

- Ignore it because distinct values are required.

### Dry run

Input: [2, 5, 3, 10, 10, 7]

| Element | Largest | Second largest |
|---|---|---|
| 2 | 2 | None |
| 5 | 5 | 2 |
| 3 | 5 | 3 |
| 10 | 10 | 5 |
| 10 | 10 | 5 |
| 7 | 10 | 7 |

Time Complexity: O(n)

Auxiliary Space: O(1)

---

## 10. List Slicing

Syntax:

```python
li[start:stop:step]
```

- Start is inclusive.
- Stop is exclusive.
- Default step is 1.

Consider:

```python
li = [1, 2, 3, 4, 5]
```

```text
Positive index:   0   1   2   3   4
Elements:        [1,  2,  3,  4,  5]
Negative index:  -5  -4  -3  -2  -1
```

| Expression | Output |
|---|---|
| li[:2] | [1, 2] |
| li[2:] | [3, 4, 5] |
| li[1:4] | [2, 3, 4] |
| li[-2:] | [4, 5] |
| li[:-2] | [1, 2, 3] |
| li[::2] | [1, 3, 5] |
| li[::-1] | [5, 4, 3, 2, 1] |
| li[:] | [1, 2, 3, 4, 5] |

List slicing creates a new shallow list.

Time Complexity: O(k), where k is the number of elements copied.

---

## 11. Modulo Operator (%)

The modulo operator returns the remainder after division.

Mathematical formula:

```python
a % b == a - (a // b) * b
```

Example:

```python
7 % 5  # 2
3 % 5  # 3
5 % 5  # 0
0 % 5  # 0
```

When the dividend is smaller than the divisor:

```text
3 % 5

= 3 - (3 // 5) * 5
= 3 - 0 * 5
= 3
```

For non-negative integers and a positive divisor:

- If a < b, remainder is a.
- If a == b, remainder is 0.
- The remainder always lies between 0 and b - 1.

### Cyclic behaviour

```text
Number:  0 1 2 3 4 5 6 7 8 9 10 11
% 5:     0 1 2 3 4 0 1 2 3 4  0  1
```

Useful for:
- Array rotation.
- Circular queues.
- Cyclic indexing.
- Index wrapping.

---

## 12. Array Rotation

### Normalizing rotation steps

```python
k = k % n
```

Where n is the length of the list.

| Original k | Length | Effective k |
|---|---|---|
| 2 | 5 | 2 |
| 5 | 5 | 0 |
| 7 | 5 | 2 |
| 12 | 5 | 2 |
| 103 | 5 | 3 |

Every n rotations return the list to its original position.

Always handle empty lists before performing modulo.

### Method 1: Rotation using slicing

```text
Original: [1, 2, 3, 4, 5]
k = 2

Part A: [1, 2, 3]
Part B: [4, 5]

Result: [4, 5, 1, 2, 3]
```

Right rotation:

```python
li[-k:] + li[:-k]
```

Left rotation:

```python
li[k:] + li[:k]
```

Normalize k before using these expressions.

### Method 2: Manual index rotation

Create a separate list with predefined slots.

```python
new_list = [0] * n
```

Right rotation destination index:

```python
new_index = (i + k) % n
```

Left rotation destination index in Python:

```python
new_index = (i - k) % n
```

Assign the original element to its destination.

```python
new_list[new_index] = li[i]
```

### Dry run

Input: [10, 20, 30, 40, 50]

k = 2

| Element | Original index | i + k | New index |
|---|---|---|---|
| 10 | 0 | 2 | 2 |
| 20 | 1 | 3 | 3 |
| 30 | 2 | 4 | 4 |
| 40 | 3 | 5 | 0 |
| 50 | 4 | 6 | 1 |

Output: [40, 50, 10, 20, 30]

Modulo automatically wraps out-of-range indices back into valid positions.

---

## 13. Time and Space Complexity

| Operation | Time Complexity |
|---|---|
| Index access | O(1) |
| Index assignment | O(1) |
| len(li) | O(1) |
| append() | O(1) amortized |
| extend() with k elements | O(k) |
| List membership | O(n) |
| List traversal | O(n) |
| List slicing with k elements | O(k) |
| List concatenation | O(n + m) |

### Today's questions

| Question | Time | Extra Space |
|---|---|---|
| Q1 Sum and mean | O(n) | O(1) |
| Q2 Minimum and maximum | O(n) | O(1) |
| Q3 Count even and odd | O(n) | O(1) |
| Q4 Reverse a list | O(n) | O(n) |
| Q5 Second-largest distinct | O(n) | O(1) |
| Q6 Remove duplicates | O(n²) | O(n) |
| Q7 Move zeros to end | O(n) | O(n) |
| Q8 Rotate a list | O(n) | O(n) |

Extra space includes newly created result lists.

---

## Quick Revision Checklist

- [ ] List input and empty-list handling
- [ ] Correct variable initialization
- [ ] Forward and backward traversal
- [ ] append() vs extend()
- [ ] List concatenation and repetition
- [ ] Membership operators
- [ ] None and short-circuit evaluation
- [ ] Second-largest distinct element
- [ ] Positive and negative indexing
- [ ] List slicing
- [ ] Modulo and cyclic indexing
- [ ] Manual array rotation
- [ ] Time and space complexity