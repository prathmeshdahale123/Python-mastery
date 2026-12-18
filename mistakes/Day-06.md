# Day 06 — Mistake Log

## Q1 — Sum and Mean

Status: Solved independently.

No logical mistakes.

### Remember

- Always handle empty input before calculating mean.
- The sum of an empty list is zero.
- The mean of an empty list is undefined, represented by None.

---

## Q2 — Find Minimum and Maximum

### Mistake

Initialized largest and smallest with zero.

```python
largest = 0
smallest = 0
```

### Why it failed

For entirely positive numbers, smallest remains zero.

For entirely negative numbers, largest remains zero.

| Input | Wrong result | Expected result |
|---|---|---|
| [4, 8, 2, 9] | Smallest = 0 | Smallest = 2 |
| [-4, -8, -2] | Largest = 0 | Largest = -2 |

### Correction

Initialize using an actual element after checking for empty input.

```python
largest = li[0]
smallest = li[0]
```

### Rule to remember

Never initialize comparison variables with arbitrary values unless the problem constraints guarantee that they are safe.

---

## Q3 — Count Even and Odd Elements

Status: Solved independently.

No logical mistakes.

### Remember

- Zero is an even number.
- Modulo works with negative integers.
- Empty input is automatically handled when counters start at zero.

---

## Q4 — Reverse a List

### Mistake 1: Incorrect range arguments

```python
range(0, len(li), -1)
```

### Why it failed

The loop starts at zero and attempts to reach a larger number while moving backwards.

Therefore, the loop never executes.

### Correction

```python
range(len(li) - 1, -1, -1)
```

### Rule to remember

For reverse traversal:

- Start at the last valid index.
- Stop at -1 to include index zero.
- Use a step of -1.

### Mistake 2: Misunderstanding list concatenation

I assumed concatenation was unavailable for lists.

### Correction

```python
[1, 2] + [3, 4]
```

Output:

```text
[1, 2, 3, 4]
```

### Rule to remember

Lists support concatenation, but repeated concatenation inside a loop may result in O(n²) time complexity.

---

## Q5 — Second-Largest Distinct Element

Status: Requires independent reattempt.

### Mistake 1: Incorrect initialization

```python
second_largest = li[0]
largest = li[0]
```

### Why it failed

Both variables initially contain the same value.

When the first element is already the largest, smaller elements cannot replace second_largest.

Example:

```text
Input: [10, 5, 3]
My output: 10
Expected: 5
```

### Correction

```python
second_largest = None
```

### Rule to remember

Use None when a valid value may not exist yet.

---

### Mistake 2: Losing the previous largest

```python
if el > largest:
    largest = el
```

### Why it failed

I replaced the largest element without preserving its previous value.

Example:

```text
Input: [2, 5, 3, 10]
My output: 3
Expected: 5
```

### Correction

```python
second_largest = largest
largest = el
```

### Rule to remember

Preserve an important value before overwriting it.

The order of assignments matters.

---

### Mistake 3: Ignoring the distinct requirement

```python
elif second_largest is None or el > second_largest:
    second_largest = el
```

### Why it failed

The condition allowed the largest element itself to become the second largest.

Example:

```text
Input: [5, 1, 3]
My output: 5
Expected: 3
```

### Correction

Ensure the current element is strictly smaller than the largest before considering it for second place.

```python
el < largest
```

### Rule to remember

A duplicate maximum cannot be the second-largest distinct element.

---

### Mistake 4: Incorrect input format

```text
Enter Values: -8,-2,-4
```

Error:

```text
ValueError: invalid literal for int()
```

### Why it failed

The default split() method separates values using whitespace.

### Correction

```text
Enter Values: -8 -2 -4
```

Alternatively, use split(",") for comma-separated input.

---

### Mistake 5: Missing edge cases

| Input | Expected output |
|---|---|
| [] | None |
| [5] | None |
| [7, 7] | None |
| [5, 1, 5, 3] | 3 |
| [-8, -2, -4] | -4 |
| [10, 5, 3] | 5 |

### Rule to remember

Always check whether enough distinct elements exist to produce the required result.

---

## Q6 — Remove Duplicates in Order

Status: Solved independently.

No logical mistakes.

### New learning

```python
if el not in new_list:
    new_list.append(el)
```

Although there is only one explicit loop, membership checking performs an internal search.

Worst-case time complexity: O(n²).

### Rule to remember

Count the cost of operations inside loops when calculating time complexity.

---

## Q7 — Move Zeros to the End

Status: Solved with a syntax hint.

### Mistake

I correctly counted the zeros and collected non-zero elements but could not figure out how to add multiple zeros.

```python
new_list.extend()
```

### Why it failed

extend() requires an iterable as its argument.

### Correction

```python
new_list.extend([0] * zero_count)
```

### New concept learned

```python
[0] * 3
```

Output:

```text
[0, 0, 0]
```

### Rule to remember

Use list repetition when a specific number of identical values is required.

### Edge cases

| Input | Expected output |
|---|---|
| [0, 0, 0] | [0, 0, 0] |
| [1, 2, 3] | [1, 2, 3] |
| [0, -1, 0, 2] | [-1, 2, 0, 0] |
| [] | [] |

---

## Q8 — Rotate a List Right

Status: Slicing method completed with hints.
Manual method requires independent reattempt.

### Mistake 1: Overwriting original elements

```python
li[i] = li[i+k]
```

### Why it failed

I modified the original list while still reading values from it.

This caused previously stored elements to be lost.

Example:

```text
Original: [1, 2, 3, 4]
After first update: [2, 2, 3, 4]
```

The original value 1 was lost.

### Correction

Create a separate result list with predefined positions.

```python
new_list = [0] * len(li)
```

### Rule to remember

Before modifying a list during traversal, check whether the original values will be required later.

---

### Mistake 2: Incorrect rotation direction

I tried to determine which element should be fetched into the current position without correctly calculating its source.

### Correction

Think about the destination of each original element.

Right rotation:

```python
new_index = (i + k) % n
```

Left rotation:

```python
new_index = (i - k) % n
```

### Rule to remember

Separate the source index from the destination index.

---

### Mistake 3: Manually handling index boundaries

```python
if i + k >= len(li):
    li[i] = li[i-k]
```

### Why it failed

Subtracting k does not correctly wrap the destination index.

Large values of k can also cause IndexError.

### Correction

Use modulo to keep indices within valid boundaries.

```python
(i + k) % n
```

Example:

```text
5 % 5 = 0
6 % 5 = 1
7 % 5 = 2
```

### Rule to remember

Whenever a problem involves circular movement, consider the modulo operator.

---

### Mistake 4: Unnecessary condition

```python
if k >= len(li):
    k = k % len(li)
```

### Why it was unnecessary

Modulo already handles values smaller than the divisor.

```python
2 % 5  # 2
5 % 5  # 0
7 % 5  # 2
```

### Correction

After handling an empty list:

```python
k = k % len(li)
```

### Rule to remember

Avoid unnecessary conditions when the existing mathematical operation already handles all valid cases.

---

### Mistake 5: Overlooking allowed operations

I initially missed the requirement that slicing was allowed.

### New learning

```python
li[-k:]
```

Extracts the last k elements when k is positive and within the list length.

```python
li[:-k]
```

Extracts the remaining prefix.

### Rule to remember

Read all problem requirements before choosing an approach.

---

## Important Patterns Learned Today

1. Initialize comparison variables carefully.
2. Handle empty lists before accessing indices.
3. Preserve previous values before overwriting them.
4. Use None when a valid value may not exist.
5. Remember that range() excludes its stopping value.
6. Use list repetition for repeated elements.
7. Use modulo for cyclic movement.
8. Understand the difference between source and destination indices.
9. Consider hidden time complexity inside built-in operations.
10. Read constraints before deciding on an algorithm.

---

## Day 6 Progress

| Question | Status |
|---|---|
| Q1 Sum and mean | Independent |
| Q2 Minimum and maximum | With assistance |
| Q3 Count even and odd | Independent |
| Q4 Reverse a list | With hints |
| Q5 Second-largest distinct | Requires reattempt |
| Q6 Remove duplicates | Independent |
| Q7 Move zeros to end | Syntax hint |
| Q8 Rotate a list right | With hints |

## Reattempt Tracker

| Question | Next Day | After 3 Days | After 7 Days |
|---|---|---|---|
| Q2 Minimum and maximum | [ ] | [ ] | [ ] |
| Q4 Reverse a list | [ ] | [ ] | [ ] |
| Q5 Second-largest distinct | [ ] | [ ] | [ ] |
| Q7 Move zeros to end | [ ] | [ ] | [ ] |
| Q8 Rotation using slicing | [ ] | [ ] | [ ] |
| Q8 Rotation using indices | [ ] | [ ] | [ ] |

## Priority for Tomorrow

- [ ] Solve second-largest distinct independently.
- [ ] Solve move zeros to the end independently.
- [ ] Rotate a list using slicing.
- [ ] Rotate a list using manual indexing.
- [ ] Attempt left rotation without looking at previous code.
- [ ] Explain why modulo works in circular indexing.

Goal: Understand and reproduce the logic independently without referring to previous solutions.