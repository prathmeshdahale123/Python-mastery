# Day 4 — Strings: Indexing and Traversal

## 1. String Fundamentals

A string is a sequence of characters.

- Strings are ordered.
- Strings support indexing and slicing.
- Strings are immutable (cannot be modified in place).
- Indexing starts from 0.
- Negative indexing starts from -1.

```python
s = "Python"

s[0]   # P
s[1]   # y
s[-1]  # n
s[-2]  # o
len(s) # 6
```

## 2. String Traversal

### Character-based traversal

Use when only the character is required.

```python
for ch in s:
    print(ch)
```

### Index-based traversal

Use when the position of a character is required.

```python
for i in range(len(s)):
    print(i, s[i])
```

### Traversal using enumerate()

Provides both index and character automatically.

```python
for i, ch in enumerate(s):
    print(i, ch)
```

### Backward traversal

```python
for i in range(len(s) - 1, -1, -1):
    print(s[i])
```

All four traversal techniques take O(n) iterations.

Index-based traversal is particularly useful in DSA
when accessing multiple positions simultaneously.

## 3. String Classification Methods

| Method | Purpose |
|---|---|
| isupper() | Checks uppercase characters |
| islower() | Checks lowercase characters |
| isdigit() | Checks digit characters |
| isspace() | Checks whitespace characters |
| isalpha() | Checks alphabetic characters |
| isalnum() | Checks alphanumeric characters |

```python
"A".isupper()  # True
"a".islower()  # True
"5".isdigit()  # True
" ".isspace()  # True
"a".isalpha()  # True
"5".isalnum()  # True
```

Use an if-elif-else chain when every character
must belong to exactly one category.

## 4. Checking Character Ranges

Characters can be compared based on their Unicode values.

To check whether a character is an English letter:

```python
if "a" <= ch <= "z" or "A" <= ch <= "Z":
    print("English letter")
```

Alternatively:

```python
if ch.isalpha():
    print("Alphabetic character")
```

Note: isalpha() also accepts non-English letters.
Range comparisons restrict the check to English letters.

General comparison pattern:

```python
lower_bound <= value <= upper_bound
```

## 5. Case Conversion

```python
s.lower()  # Converts to lowercase
s.upper()  # Converts to uppercase
```

Strings are immutable, so these methods return
new strings instead of modifying the original.

```python
s = "HELLO"
s.lower()
print(s)  # HELLO

s = s.lower()
print(s)  # hello
```

For case-insensitive comparisons, convert both
values to the same case before comparing.

## 6. Membership Operators

The in operator checks whether a value exists
inside a sequence.

```python
"a" in "banana"      # True
"z" in "banana"      # False
"z" not in "banana"  # True
```

Instead of multiple OR conditions:

```python
if ch == "a" or ch == "e" or ch == "i":
    pass
```

Use membership checking:

```python
if ch in "aei":
    pass
```

Useful for checking vowels, allowed characters,
and whether elements exist in a collection.

## 7. String Concatenation

The + operator combines strings.

### Appending

Add a character at the end.

```python
result = result + ch

# Shorter syntax
result += ch
```

### Prepending

Add a character at the beginning.

```python
result = ch + result
```

Appending preserves the traversal order.
Prepending reverses the traversal order.

Example:

```python
result = "ab"
ch = "c"

result + ch  # abc
ch + result  # cab
```

## 8. String Immutability and Complexity

Python strings cannot be modified in place.

Repeated concatenation can require creating new
strings and copying existing characters.

```python
result = ""

for ch in s:
    result = ch + result
```

- Time complexity: O(n²)
- Space complexity: O(n)

Appending repeatedly can also have O(n²) worst-case
complexity, although Python may optimise some cases.

A more efficient technique is collecting characters
in a list and combining them using join().

```python
characters = ["a", "b", "c"]
result = "".join(characters)

print(result)  # abc
```

Focus on correctness first. Learn optimisation
gradually during DSA preparation.

## 9. String Equality

The == operator compares string contents.

```python
"hello" == "hello"  # True
"Hello" == "hello"  # False
```

For case-insensitive comparison:

```python
a.lower() == b.lower()
```

A palindrome is a string that equals its reverse
according to the given comparison rules.

Always check whether spaces and punctuation
should be preserved or ignored.

An empty string is considered a palindrome.

## 10. Empty Strings and Loops

A loop over an empty string executes zero times.

```python
count = 0

for ch in "":
    count += 1

print(count)  # 0
```

Initialised variables retain their values.

Therefore, separate empty-string conditions
are often unnecessary.

Examples of natural default results:

- Character count: 0
- Reversed string: ""
- Filtered string: ""
- Search result: -1

## 11. Exact-Length Validation

Translate input requirements directly into conditions.

| Requirement | Valid condition |
|---|---|
| Exactly one character | len(s) == 1 |
| At least one character | len(s) >= 1 |
| At most one character | len(s) <= 1 |
| Non-empty string | len(s) != 0 |
| Length between 3 and 10 | 3 <= len(s) <= 10 |

Reject a target that is not exactly one character:

```python
if len(target) != 1:
    print("Invalid target")
```

Avoid complicated range comparisons when only
one specific value is acceptable.

## 12. Filtering Characters

Filtering means keeping only characters that
satisfy a particular condition.

Using continue:

```python
for ch in s:
    if ch.isspace():
        continue

    result += ch
```

Using not:

```python
for ch in s:
    if not ch.isspace():
        result += ch
```

An else block is unnecessary after an
unconditional continue.

## 13. DRY Principle

DRY stands for Don't Repeat Yourself.

If every conditional branch executes the same
operation, move that operation outside the branches.

Instead of:

```python
if condition:
    # Modify value
    result += value
else:
    result += value
```

Use:

```python
if condition:
    # Modify value

result += value
```

This reduces redundant code and improves readability.

Pay attention to indentation when moving statements.

## 14. Linear Search

Linear search checks elements sequentially
until the required element is found.

### Using enumerate()

```python
for i, ch in enumerate(s):
    if ch == target:
        break
```

### Using indexing

```python
for i in range(len(s)):
    if s[i] == target:
        break
```

Use break when the first occurrence is found.

- Best case: O(1)
- Worst case: O(n)
- Auxiliary space: O(1)

## 15. Default Result / Sentinel Value

Initialise a result variable with a value that
represents an unsuccessful search.

```python
index = -1

for i in range(len(s)):
    if s[i] == target:
        index = i
        break

print(index)
```

If the target is found, the result is updated.
Otherwise, the default value is preserved.

This avoids searching the same string twice.

The pattern is similar to boolean flags used
during prime number checking.

## 16. Useful Indexing Patterns for DSA

```python
s[i]               # Current character
s[i + 1]           # Next character
s[i - 1]           # Previous character
s[len(s) - 1 - i]  # Corresponding character from end
```

Always check index boundaries before accessing
neighbouring elements.

These patterns are useful for:

- Two pointers
- Sliding window
- Palindrome checking
- Array manipulation
- Searching algorithms

## 17. Output Formatting

Only print what the question requires.

Remove unnecessary debugging statements
before submitting a solution.

Extra output can cause an otherwise correct
solution to fail automated coding test cases.

## 18. Time Complexity Summary

| Operation | Complexity |
|---|---|
| len(s) | O(1) |
| Access s[i] | O(1) |
| Traverse a string | O(n) |
| Count character occurrences | O(n) |
| Linear search | O(n) |
| Convert entire string to lowercase | O(n) |
| Compare two strings | O(n) worst case |
| Reverse using repeated prepending | O(n²) |
| Reverse using list and join | O(n) |

## Key Problem-Solving Takeaways

- Choose traversal according to the problem.
- Reuse previously solved algorithms.
- Translate requirements directly into conditions.
- Use membership instead of repetitive comparisons.
- Understand when variables retain their default values.
- Avoid repeating common operations.
- Stop searching when the required result is found.
- Avoid unnecessary traversals and debugging output.