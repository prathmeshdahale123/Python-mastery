# Day 3 — Nested Loops and Numerical Logic

## 1. Nested Loops

A loop inside another loop is called a nested loop.

- Outer loop: Selects the current item or row.
- Inner loop: Processes the selected item or row.
- The inner loop executes again for every outer-loop iteration.

```python
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()
```

Time complexity: O(n²) for this pattern.

## 2. Range and Output Formatting

```python
range(1, n + 1)  # Includes n
range(1, n)      # Excludes n
range(2, i)      # Depends on the current value of i

print(i, end=" ")  # Print on the same line
print()           # Move to the next line
```

Print inside the loop when multiple outputs are required.
Print outside the loop when only the final result is required.

## 3. Finding Divisors

A number is a divisor if division leaves no remainder.

```python
n % i == 0
```

- All positive divisors: Check from 1 to n.
- Proper divisors: Check from 1 to n-1.
- Proper divisors can also be checked up to n // 2.

## 4. Common Divisors and GCD

Check whether a number divides both given numbers.

```python
a % i == 0 and b % i == 0
```

For two positive numbers, a common divisor cannot
exceed the smaller number.

```python
range(1, min(a, b) + 1)
```

When iterating in ascending order, updating a variable
whenever a common divisor is found automatically stores
the greatest common divisor at the end.

Special cases:
- gcd(0, b) = b
- gcd(a, 0) = a
- gcd(0, 0) = 0

## 5. Simultaneous Assignment

Python allows multiple variables to be updated together.

```python
a, b = b, a + b
```

The right-hand side is evaluated before assigning
the new values.

Useful for Fibonacci sequences, swapping variables,
and maintaining previous values.

## 6. Preserving and Restoring Values

A loop may modify the original input.

```python
original = n

# Perform operations that modify n

n = original  # Restore original value if needed
```

Always consider whether the original input will be
needed after a loop.

## 7. Operator Precedence

Exponentiation (**) executes before modulo (%).

```python
153 % 10 ** 3    # 153
(153 % 10) ** 3  # 27
```

Use parentheses to explicitly control execution order.

## 8. Conditional Expression (Ternary)

Short form of an if-else expression.

```python
result = "Even" if n % 2 == 0 else "Odd"
print(result)
```

Useful for simple decisions. Prefer normal if-else
blocks when the logic becomes complicated.

## 9. Boolean Flags in Nested Loops

When checking multiple candidates independently,
reset the flag for each new candidate.

```python
for item in items:
    is_valid = True

    # Verify the current item

    if is_valid:
        # Process the verified item
```

Do not declare success before completing verification.

## 10. Collecting Results in a List

```python
results = []
results.append(value)
print(results)
```

- Initialise the list before the outer loop.
- Append only after verifying the current candidate.
- Print the list after all candidates are processed.
- An empty list automatically prints as [].

## 11. Break vs Continue

- break: Terminates the current loop.
- continue: Skips the remaining statements of the
  current iteration.

In nested loops, break terminates only the innermost
loop containing that statement.

## 12. Validation, Processing and Output

Keep these three responsibilities separate.

```python
if invalid_input:
    print("Invalid")
else:
    # Handle special cases
    # Perform calculations
    # Print final result
```

This prevents calculations or result printing for
invalid inputs.

## 13. Basic Time Complexity

| Operation | Complexity |
|---|---|
| Single loop up to n | O(n) |
| Two consecutive linear loops | O(n) |
| Two nested loops of size n | O(n²) |
| Repeated division by 10 | O(log n) |
| Testing divisors up to sqrt(n) | O(sqrt(n)) |

Reducing a loop from n iterations to n/2 iterations
improves performance but does not change O(n) complexity.

Focus on correctness before optimisation.

## 14. Mathematical Edge Cases

- Positive integer: n > 0
- Non-negative integer: n >= 0
- Zero contains one digit.
- Zero is an Armstrong number.
- Numbers below 2 are not prime.
- A loop can execute zero times.

## Key Problem-Solving Takeaways

- Reuse previously solved algorithms.
- Understand the responsibility of each variable.
- Track how variable values change during execution.
- Separate validation from processing.
- Verify a candidate before collecting its result.
- Dry-run unfamiliar logic using small inputs.