# Day 3 — Mistake Log

## Q1. List All Factors

- Mistake: Checked n < 0 instead of n <= 0.
- Cause: Confused positive and non-negative integers.
- Learning: Read input constraints carefully.
- Fix: Reject both zero and negative numbers.
- Test case: 0 → Invalid
- Status: Validation correction pending.

## Q5. Armstrong Number

### Mistake 1: Exhausted Variable

- Mistake: Used n in the second loop after the first
  loop had reduced it to zero.
- Cause: Did not track the variable's updated state.
- Fix: Restore the original value before the second loop.

```python
n = original
```

### Mistake 2: Operator Precedence

- Mistake: Used n % 10 ** count.
- Cause: Exponentiation executes before modulo.
- Fix: Extract the digit before exponentiation.

```python
(n % 10) ** count
```

### Minor Observation

Zero was correctly classified as Armstrong, but the
digit-counting loop returned zero digits.

Ideally, handle zero explicitly when the algorithm
depends on its digit count.

## Q7. Primes in an Interval

### Mistake 1: Wrong Variable

- Mistake: Checked l < 2 instead of i < 2.
- Learning: Distinguish fixed boundaries from changing
  loop variables.

### Mistake 2: Incorrect Inner Loop Range

- Mistake: Used range(l, r).
- Fix: Use range(2, i).
- Learning: The inner loop must process the current
  candidate selected by the outer loop.

### Mistake 3: Premature Decision

- Mistake: Appended a result before checking all divisors.
- Fix: Append after the inner loop finishes.
- Learning: Complete verification before declaring success.

### Mistake 4: Appended the Wrong Variable

- Mistake: Used primes.append(j).
- Fix: Use primes.append(i).
- Learning: Append the candidate, not its potential divisor.

### Optional Improvement

Use break immediately after finding a divisor to avoid
unnecessary iterations.

## Q8. Greatest Common Divisor

### Mistake: Incorrect Output Placement

- Mistake: Placed print(gcd) outside the validation block.
- Result: Negative inputs printed both Invalid and 0.
- Fix: Print after calculations but inside the valid-input
  block.
- Learning: Indentation determines when a statement executes.

```python
if invalid_input:
    print("Invalid")
else:
    # Calculate result
    print(result)
```

## Recurring Weaknesses

- Losing track of variable values after loops.
- Confusing the responsibilities of nested loops.
- Incorrect placement of output statements.
- Making decisions before verification is complete.
- Missing input boundary conditions.

## Improvements Observed

- Preserved original input independently.
- Used nested loops independently.
- Solved Fibonacci without hints.
- Reused divisor logic to solve the perfect number problem.
- Handled GCD zero cases independently.
- Improved use of multiple variable assignment.

## Questions to Reattempt

| Question | Next Day | +3 Days | +7 Days |
|---|---|---|---|
| List all factors | [ ] | [ ] | [ ] |
| Armstrong number | [ ] | [ ] | [ ] |
| Primes in an interval | [ ] | [ ] | [ ] |
| Greatest common divisor | [ ] | [ ] | [ ] |

## Performance

- Questions attempted: 8/8
- Independently solved: 4/8
- Required assistance: 4/8

Independent solutions:
- Q2. Right triangle
- Q3. Number triangle
- Q4. Fibonacci sequence
- Q6. Perfect number

## Main Focus for Improvement

Understand control flow and variable state when combining
multiple programming concepts into a single solution.