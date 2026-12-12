# Day 5 — Strings: Words and Patterns

## 1. The split() Method

split() divides a string into a list of words.

```python
s = "  I   love Python  "
words = s.split()

print(words)
# ['I', 'love', 'Python']
```

When called without arguments, split():

- Removes leading and trailing whitespace.
- Handles multiple consecutive whitespace characters.
- Treats tabs and other whitespace as separators.
- Does not remove punctuation.
- Returns an empty list for empty or whitespace-only strings.

Counting words:

```python
count = len(s.split())
```

Time Complexity: O(n)
Auxiliary Space Complexity: O(n)

## 2. The join() Method

join() combines strings from an iterable using
a specified separator.

Syntax:

```python
separator.join(iterable)
```

Examples:

```python
words = ["I", "love", "Python"]

" ".join(words)  # "I love Python"
"-".join(words)  # "I-love-Python"
"".join(words)   # "IlovePython"
```

The separator is inserted between elements,
not before the first or after the last element.

Removing all whitespace:

```python
s = "  Hello   World  "
s = "".join(s.split())

print(s)  # HelloWorld
```

## 3. State Tracking

State tracking means maintaining information
from previous iterations and using it to make
decisions during the current iteration.

State variables can be:

- Boolean flags
- Counters
- Previous characters
- Currently constructed strings
- Best results found so far

Unlike simple traversal, decisions depend on
both the current element and previously stored
information.

Examples:

- Counting words manually
- Counting consecutive characters
- Finding the longest consecutive run
- Tracking whether a condition has been satisfied

## 4. Boolean Flags — Manual Word Counting

Instead of counting spaces, count the beginning
of each new word.

```python
s = input("Enter string: ")

inside_word = False
count = 0

for ch in s:
    if ch.isspace():
        inside_word = False
    elif not inside_word:
        inside_word = True
        count += 1

print(count)
```

Meaning of the flag:

- False: We are currently outside a word.
- True: We are inside a word that has already
  been counted.

Three possible scenarios:

| Current character | Current state | Action |
|---|---|---|
| Whitespace | Either | Reset flag to False |
| Non-whitespace | False | Count new word and set True |
| Non-whitespace | True | Do nothing |

### Dry Run

Input: "Hi  Bye"

| Character | Flag before | Flag after | Count |
|---|---|---|---|
| H | False | True | 1 |
| i | True | True | 1 |
| Space | True | False | 1 |
| Space | False | False | 1 |
| B | False | True | 2 |
| y | True | True | 2 |
| e | True | True | 2 |

Important:

Updating a state variable is not enough.
Its value must also influence the program's
decisions.

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)

## 5. Redundant Conditions

An elif block is evaluated only when the
preceding if condition is False.

```python
if ch.isspace():
    pass
elif not ch.isspace():
    pass
```

The second condition is unnecessary because
it is guaranteed to be True whenever evaluated.

This can be simplified to:

```python
if ch.isspace():
    pass
else:
    pass
```

However, when counting words manually:

```python
elif not inside_word:
```

is necessary because we must check the stored
state, not check whitespace again.

Always consider what previous conditions
have already established.

## 6. Lexicographical Comparison

Python compares strings character by character
according to their Unicode values.

```python
"z" > "elephant"    # True
"cat" > "apple"     # True
"dog" > "elephant"  # False
```

Direct string comparison does not compare
string lengths.

To compare lengths:

```python
len(word) > len(longest_word)
```

Always identify which property the question
requires you to compare.

| Requirement | Comparison |
|---|---|
| Largest number | num > largest |
| Smallest number | num < smallest |
| Longest word | len(word) > len(longest) |
| Shortest word | len(word) < len(shortest) |
| Lexicographically greatest word | word > greatest |

## 7. Maintaining the Best Result

Maintain a variable that stores the best
result encountered during traversal.

```python
longest_word = ""

for word in s.split():
    if len(word) > len(longest_word):
        longest_word = word
```

General approach:

1. Initialise the best result.
2. Traverse the elements.
3. Compare the current element with the best.
4. Update the best result when necessary.

This pattern applies to:

- Largest and smallest elements
- Longest and shortest words
- Maximum consecutive runs
- Maximum frequencies
- Maximum and minimum subarray problems

## 8. Tie-Breaking Requirements

The comparison operator determines which
result is preserved when values are equal.

```python
if current > best:
    best = current
```

Using > preserves the earliest result when
the compared values are equal.

```python
if current >= best:
    best = current
```

Using >= replaces the previous result and
preserves the latest tied result.

Example:

Input: "red sky"

Both words have length 3.

Using >  gives "red".
Using >= gives "sky".

Always read tie-breaking requirements
before choosing comparison operators.

## 9. Accumulate, Process, Reset Pattern

This pattern is useful when processing
groups of consecutive elements.

Example: Finding the longest word manually.

```python
s = input("Enter string: ")

current_word = ""
longest_word = ""

for ch in s:
    if not ch.isspace():
        current_word += ch
    else:
        if len(current_word) > len(longest_word):
            longest_word = current_word

        current_word = ""

if len(current_word) > len(longest_word):
    longest_word = current_word

print(longest_word)
```

Four stages:

1. Accumulate:
   Construct the current word.

2. Process:
   Compare the completed word with the best word.

3. Reset:
   Clear the current word for the next group.

4. Final processing:
   Process any remaining word after the loop.

The same pattern is used in run-length encoding
and longest consecutive run problems.

## 10. Processing Remaining Data After a Loop

A loop ending does not automatically trigger
an if or else block.

Consider:

```python
s = "hi dog"
```

When processing words upon encountering
whitespace, "dog" is never followed by a space.

Therefore, after the loop:

```python
current_word = "dog"
longest_word = "hi"
```

We must perform one final comparison.

```python
if len(current_word) > len(longest_word):
    longest_word = current_word
```

If the string ends with whitespace, the final
word has already been processed and current_word
will be empty.

The final comparison is still safe.

General rule:

If a group is processed only when a separator
or change is encountered, check whether the
final group needs processing after the loop.

## 11. Variable Assignment and Resetting Strings

```python
current_word = "dog"
longest_word = current_word

current_word = ""

print(longest_word)  # dog
```

Strings are immutable.

Assigning a new value to current_word does not
modify the string referenced by longest_word.

The assignment changes which object
current_word refers to.

Therefore, we can save a completed word
and safely reset the current word.

Note:

Mutable objects such as lists behave differently
when multiple variables reference the same object.

## 12. Managing Separators During Concatenation

When reversing word order:

```python
s = "I love Python".split()
rev = ""

for word in s:
    rev = word + " " + rev

print(rev.strip())
```

Output:

Python love I

Adding a separator during every iteration
can introduce unnecessary leading or trailing
whitespace.

### Alternative: Conditional Separator

```python
rev = ""

for word in s:
    if rev == "":
        rev = word
    else:
        rev = word + " " + rev
```

### Alternative: List and join()

```python
words = s
result = []

for i in range(len(words) - 1, -1, -1):
    result.append(words[i])

print(" ".join(result))
```

Repeated string prepending can take O(n²) time.
Using a list and join() can achieve O(n) time.

## 13. Removing Duplicates While Preserving Order

Maintain a result containing previously
encountered characters.

```python
result = ""

for ch in s:
    if ch not in result:
        result += ch
```

This preserves the first occurrence of
every character.

Example:

```python
s = "banana"

# Result: "ban"
```

The approach is case-sensitive.

```python
"AaA"  # Result: "Aa"
```

Repeated membership searches and concatenation
can result in O(n²) worst-case time complexity
when the number of distinct characters grows
with the input length.

Using sets for membership checking can improve
the time complexity to O(n) on average.

## 14. Anagrams

Two strings are anagrams when they contain
the same characters with identical frequencies,
regardless of their arrangement.

Examples:

- listen and silent
- earth and heart
- Dormitory and Dirty room (after normalisation)

Non-example:

- aab and abb

Having the same distinct characters is not
enough. Their frequencies must also match.

## 15. String Normalisation

Normalisation converts input into a consistent
format before processing or comparison.

Ignoring case:

```python
s = s.lower()
```

Removing whitespace:

```python
s = "".join(s.split())
```

Combining both operations:

```python
s = "".join(s.lower().split())
```

Only perform normalisation required by
the question.

Do not remove punctuation or change case
unless the requirements specify it.

## 16. The sorted() Function

sorted() accepts an iterable and returns
a new sorted list.

```python
s = "cab"

print(sorted(s))
# ['a', 'b', 'c']
```

The original string remains unchanged.

```python
sorted("listen") == sorted("silent")
# True
```

Anagram checking:

```python
s1 = "".join(s1.lower().split())
s2 = "".join(s2.lower().split())

if len(s1) != len(s2):
    print("Not Anagrams")
elif sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagrams")
```

Time Complexity: O(n log n) for equal-length inputs
Auxiliary Space Complexity: O(n)

A frequency-counting approach using dictionaries
can achieve O(n) average time complexity.

We will learn that approach while studying
dictionaries and hashing.

## 17. Early Rejection

Early rejection means checking simple conditions
before performing more expensive operations.

Example:

```python
if len(s1) != len(s2):
    print("Not Anagrams")
```

If the normalised lengths are different,
sorting is unnecessary.

Benefits:

- Avoids unnecessary computation.
- Handles invalid or impossible cases early.
- Can improve practical performance.

Equal lengths are necessary for anagrams,
but do not guarantee that strings are anagrams.

## 18. Dynamic String Slicing

Slicing extracts a portion of a string.

```python
s[start:end]
```

The starting index is inclusive.
The ending index is exclusive.

Example:

```python
s = "banana"

s[0:3]  # ban
s[1:4]  # ana
s[2:5]  # nan
s[3:6]  # ana
```

To extract a substring of length m starting
at index i:

```python
s[i:i + m]
```

The ending position changes dynamically
during traversal.

This technique is useful in substring
matching and fixed-size window problems.

## 19. Calculating Valid Loop Boundaries

Suppose:

```python
n = len(s)
m = len(pattern)
```

The last valid starting index for a
substring of length m is:

```python
n - m
```

Since range() excludes the ending value:

```python
for i in range(n - m + 1):
    pass
```

Example:

```python
s = "banana"
pattern = "ana"
```

n = 6
m = 3

Valid starting indices: 0, 1, 2, 3

```python
range(6 - 3 + 1)
# range(4)
```

The +1 accounts for the final valid index.

If the pattern is longer than the string,
the range is empty and no comparisons occur.

## 20. Overlapping Substring Matches

Overlapping matches share some characters.

Example:

```python
s = "aaaa"
pattern = "aa"
```

Matches:

- Index 0: s[0:2] = "aa"
- Index 1: s[1:3] = "aa"
- Index 2: s[2:4] = "aa"

Total matches: 3

Manual implementation:

```python
count = 0

if len(pattern) == 0:
    print("Invalid")
else:
    for i in range(len(s) - len(pattern) + 1):
        if s[i:i + len(pattern)] == pattern:
            count += 1

    print(count)
```

Move forward by one index even after
finding a match.

Time Complexity: O((n - m + 1) * m), when m <= n
Common upper bound: O(nm)
Auxiliary Space Complexity: O(m)

Slicing creates a temporary substring.

Note:

Python's count() method counts non-overlapping
substring occurrences.

```python
"aaaa".count("aa")  # 2
```

This is why count() would not solve
this particular question correctly.

## 21. Consecutive Runs

A consecutive run is a continuous sequence
of identical characters.

Example:

```python
s = "aabaa"
```

Runs:

- a, length 2
- b, length 1
- a, length 2

The total frequency of a is 4, but its
longest consecutive run has length 2.

Do not confuse frequency with consecutive
occurrences.

## 22. Initialising State Using the First Element

For consecutive run problems:

```python
current_char = s[0]
count = 1
```

We have already processed the first character.

Therefore, start traversal from the second
character:

```python
for ch in s[1:]:
    pass
```

Alternatively, use indexing:

```python
for i in range(1, len(s)):
    ch = s[i]
```

Always validate empty input before
accessing s[0].

Otherwise, Python raises IndexError.

## 23. Run-Length Encoding (RLE)

Run-length encoding represents each consecutive
run using its character and count.

Example:

```python
"aaabbc"  # "a3b2c1"
"abab"    # "a1b1a1b1"
"aabaa"   # "a2b1a2"
```

Implementation:

```python
s = input("Enter string: ")

if len(s) == 0:
    print("")
else:
    current_char = s[0]
    count = 1
    result = ""

    for ch in s[1:]:
        if ch == current_char:
            count += 1
        else:
            result += current_char + str(count)

            current_char = ch
            count = 1

    result += current_char + str(count)

    print(result)
```

Important operations:

- Same character: Increase count.
- Different character: Save completed run.
- Update current character.
- Reset count to 1.
- Process final run outside the loop.

Use str() to concatenate a number with a string.

```python
"a" + str(3)  # "a3"
```

Time Complexity: O(n²) worst case with
repeated string concatenation.

Using a list and join() can achieve O(n).

Space Complexity: O(n), including the
output string and the input slice.

## 24. Current State vs Best State

Some problems require two sets of variables.

Current state:

```python
current_char = s[0]
count = 1
```

Best state:

```python
longest_char = s[0]
longest_count = 1
```

Current state represents the group
currently being processed.

Best state represents the best result
recorded so far.

These two sets of variables serve
different responsibilities.

Do not reset the best result when
starting a new group.

## 25. Longest Consecutive Run

Combine consecutive run tracking with
the best-result pattern.

```python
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
```

Using > preserves the earliest run
when multiple runs have equal lengths.

Time Complexity: O(n)

Auxiliary Space Complexity:
- O(n) when using s[1:].
- O(1) when using index-based traversal.

## 26. Conditional vs Mandatory Operations

This was one of the most important
concepts learned today.

Incorrect:

```python
else:
    if count > longest_count:
        longest_char = current_char
        longest_count = count
        current_char = ch
        count = 1
```

Here, resetting the current run depends
on whether a longer run was found.

Correct:

```python
else:
    if count > longest_count:
        longest_char = current_char
        longest_count = count

    current_char = ch
    count = 1
```

Updating the best result is conditional.

Starting a new run is mandatory whenever
the character changes.

For every statement, ask:

- Should this execute only if a condition
  is satisfied?
- Or should this execute every time the
  surrounding block is entered?

Indentation controls execution flow,
not just code readability.

## 27. Save Before Resetting

When processing consecutive groups,
always preserve required information
before overwriting the current state.

Correct sequence:

```python
result += current_char + str(count)
current_char = ch
count = 1
```

If count is reset before saving the
previous run, its original length is lost.

This is similar to preserving the original
number during digit reversal and Armstrong
number problems.

## 28. Returning Multiple Values Using Tuples

A tuple can represent multiple related values.

```python
result = ("b", 3)

print(result)
# ('b', 3)
```

Inside a function:

```python
return longest_char, longest_count
```

Python returns both values as a tuple.

None can represent the absence of
a valid result.

```python
if len(s) == 0:
    print(None)
```

None is different from:

- 0
- False
- ""
- "None"

## 29. Built-in Functions in Interviews

Built-in functions are generally acceptable
unless the question or interviewer restricts them.

Examples:

| Function | Manual alternative |
|---|---|
| sorted() | Sorting algorithms |
| split() | Word-boundary detection |
| count() | Frequency counting |
| max() | Best-result tracking |
| find() | Linear search |
| reversed() | Backward traversal |
| sum() | Accumulation |

If the question asks to implement sorting,
using sorted() bypasses the required algorithm.

If the question asks to check anagrams,
using sorted() is generally acceptable.

Learn:

1. How to use built-in functions.
2. What they do internally at a conceptual level.
3. Their time and space complexities.
4. Manual alternatives where relevant.
5. When to choose each approach.

Manual sorting algorithms will be studied
separately during DSA preparation.

## 30. Time Complexity Summary

| Operation | Complexity |
|---|---|
| split() | O(n) |
| join() | O(n) for total output length |
| lower() | O(n) |
| len(string) | O(1) |
| sorted(string) | O(n log n) worst case |
| Membership search in string | O(n) worst case |
| Extract substring of length m | O(m) |
| Compare strings of length m | O(m) worst case |
| Manual word counting | O(n) |
| Remove duplicate characters | O(n²) general upper bound |
| Sorting-based anagram check | O(n log n) |
| Naive substring matching | O(nm) upper bound |
| Run-length encoding with concatenation | O(n²) worst case |
| Longest consecutive run | O(n) |

## Key Problem-Solving Patterns Learned

### Pattern 1: State Tracking

Maintain information from previous iterations.

### Pattern 2: Best-Result Tracking

Compare the current result with the best
result recorded so far.

### Pattern 3: Group Processing

Accumulate -> Process -> Reset -> Final processing

### Pattern 4: Dynamic Slicing

Extract a fixed-length portion of a string
at different starting positions.

### Pattern 5: Early Rejection

Check simple conditions before performing
expensive computations.

### Pattern 6: Conditional vs Mandatory Updates

Separate operations that depend on a condition
from operations that must always execute.

## Main Takeaways

- Understand the role of every state variable.
- Compare the correct property of an element.
- Read tie-breaking requirements carefully.
- Calculate loop boundaries before coding.
- Save information before resetting variables.
- Handle the final group after traversal.
- Distinguish consecutive runs from frequencies.
- Dry-run both True and False conditional branches.
- Focus on reusable patterns rather than
  memorising individual solutions.