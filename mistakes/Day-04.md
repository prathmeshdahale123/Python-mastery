# Day 4 — Mistake Log

## Q1. Character Classification

### Mistake 1: Missing Requirement

- Mistake: Forgot to count digit characters separately.
- Result: Digits were counted as other characters.
- Fix: Include ch.isdigit() in the conditional chain.
- Learning: Identify every required output category
  before writing the algorithm.

### Mistake 2: Unnecessary Empty-String Condition

- Mistake: Printed "Empty String" instead of zero counts.
- Cause: Forgot that an empty iterable results in
  zero loop iterations.
- Fix: Initialise counters and execute the loop normally.
- Learning: Check whether the default values naturally
  handle an edge case.

## Q2. Count Vowels and Consonants

### Mistake: Reversed Comparison Operators

Incorrect:

```python
ch <= "a" and ch >= "z"
```

Correct:

```python
"a" <= ch <= "z"
```

- Cause: Incorrect direction of range comparisons.
- Result: The condition was always False.
- Learning: Use the pattern lower <= value <= upper.
- Prevention: Dry-run comparisons with a sample value.

Optional improvement:

```python
if ch in "aeiou":
```

Avoid multiple OR conditions for membership checks.

## Q3. Reverse a String

- Independently solved.
- No logical mistakes.

Important observation:
Repeated string prepending takes O(n²) time
because strings are immutable.

## Q4. String Palindrome

- Independently solved.
- No logical mistakes.

Minor issue:
Printed the reversed string unnecessarily.

Learning:
Remove debugging output before final submission.
Automated coding platforms may require exact output.

## Q5. Count Character Occurrences

### Mistake 1: Incomplete Validation

Incorrect:

```python
len(target) > 1
```

- Result: Accepted an empty target.
- Cause: Checked only the maximum length.

### Mistake 2: Overcomplicated Validation

Incorrect:

```python
0 <= len(target) > 1
```

The first comparison is always True because
a string cannot have a negative length.

Correct:

```python
len(target) != 1
```

Learning:
When exactly one value is acceptable, use
equality or inequality instead of range comparisons.

## Q6. Remove Whitespace

- Independently solved.
- No logical mistakes.

Optional improvement:
Remove the unnecessary else block after continue.

Alternatively:

```python
if not ch.isspace():
    result += ch
```

## Q7. Toggle Letter Case

- Independently solved.
- No logical mistakes.

Code readability issue:
Repeated string concatenation in all three branches.

Improvement:
Move the common concatenation statement outside
the conditional chain, but keep it inside the loop.

Learning:
Follow the DRY (Don't Repeat Yourself) principle.

## Q8. First Occurrence Index

- Independently solved using enumerate().
- No logical mistakes for single-character targets.

### Optimisation Opportunity

Used membership checking followed by another loop,
which may traverse the string twice.

Improvement:
Initialise index = -1 and perform a single search.

### Knowledge Gap: Index-Based Traversal

Could solve using enumerate() but initially could
not recall the equivalent indexing-based approach.

Reusable technique:

```python
for i in range(len(s)):
    print(i, s[i])
```

Learning:
Practise character-based, index-based, backward
and enumerate-based traversal.

## Recurring Weaknesses

- Occasionally missing specific requirements.
- Incorrect comparison operator directions.
- Overcomplicating simple validation conditions.
- Not always recognising naturally handled edge cases.
- Limited familiarity with index-based traversal.

## Improvements Observed

- Developed all eight core algorithms independently.
- No conceptual hints needed to develop the algorithms.
- No complete solutions required.
- Reused string reversal logic for palindrome checking.
- Independently recalled multiple string methods.
- Correctly used continue and break.
- Independently used enumerate() and membership operators.
- Handled most empty-string cases naturally.
- Improved confidence and independent problem-solving.

## Questions to Reattempt

| Question | Next Day | +3 Days | +7 Days |
|---|---|---|---|
| Character classification | [ ] | [ ] | [ ] |
| Count vowels and consonants | [ ] | [ ] | [ ] |
| Count character occurrences | [ ] | [ ] | [ ] |
| First occurrence using indexing | [ ] | [ ] | [ ] |
| First occurrence using one traversal | [ ] | [ ] | [ ] |

## Performance

- Questions completed: 8/8
- Core algorithms developed independently: 8/8
- Logically correct on first attempt: 5/8
- Required minor corrections: 3/8
- Required conceptual hints: 0/8
- Required complete solutions: 0/8

## Overall Progress

| Day | Logically correct on first attempt |
|---|---|
| Day 1 | 3/8 |
| Day 2 | 3/8 |
| Day 3 | 4/8 |
| Day 4 | 5/8 |

Total questions attempted: 32/120

## Main Focus for Improvement

- Read and understand all requirements before coding.
- Simplify conditional expressions.
- Practise index-based traversal.
- Test empty inputs and boundary cases.
- Gradually improve code readability and efficiency.

## Final Observation

Day 4 was the strongest practice session so far
in terms of independently developing algorithms.

Previous difficulties primarily involved finding
an approach to solve unfamiliar problems.

Today's difficulties primarily involved correcting
small implementation and validation mistakes.

Continue consistent practice before increasing
the difficulty significantly.