# Day 5 — Mistake Log

## Q1. Count Words

### Original Approach Using split()

- Independently solved.
- No logical mistakes.

```python
s = input("Enter string: ").split()
print(len(s))
```

### Manual Traversal — Mistake 1

Incorrect initialisation:

```python
inside_word = True
```

Correct:

```python
inside_word = False
```

Learning:
Before traversal begins, no word has been
encountered.

Initialise state according to the actual
starting situation.

### Manual Traversal — Mistake 2

Compared a string with a boolean.

Incorrect:

```python
elif ch != ch.isspace():
```

ch is a string.
ch.isspace() returns a boolean.

Learning:
Understand the return type of methods
before comparing their results.

### Manual Traversal — Mistake 3

Incorrect:

```python
elif not ch.isspace():
    inside_word = True
    count += 1
```

Result:
Counted every non-whitespace character
instead of counting words.

Correct:

```python
elif not inside_word:
    inside_word = True
    count += 1
```

Root cause:
Updated the state variable but never
used it in a condition.

Learning:
State variables must influence future
decisions, not merely store information.

### Knowledge Gap

Had difficulty understanding how information
from previous iterations affects the current
iteration.

Required complete explanation and multiple
dry runs for the manual approach.

Priority: High

Reattempt manual word counting independently.

## Q2. Longest Word

### Mistake 1: Comparing Incorrect Properties

Incorrect:

```python
if word >= longest_word:
```

Correct:

```python
if len(word) > len(longest_word):
```

Cause:
Confused string comparison with
string-length comparison.

Learning:
Identify exactly what property must
be compared.

### Mistake 2: Incorrect Tie-Breaking Operator

Using >= would replace an earlier word
with a later word of equal length.

The requirement was to preserve the
earliest word.

Fix:
Use strict greater-than comparison.

### Manual Traversal — Mistake 3

Accidentally retained split() while
implementing character-based traversal.

Incorrect:

```python
s = input("Enter string: ").split()
```

Correct:

```python
s = input("Enter string: ")
```

Learning:
Check whether the loop is traversing
characters or complete words.

### Knowledge Gap 1: Final Processing

Was initially confused about why the last
word must be compared outside the loop.

Learning:
The end of a string does not automatically
trigger a separator-based condition.

Any remaining group must be processed.

### Knowledge Gap 2: Variable Resetting

Was concerned that resetting current_word
would affect the comparison after the loop.

Learning:

- Reset occurs only when whitespace is found.
- A word without trailing whitespace remains
  in current_word after the loop.
- Assigning an empty string to current_word
  does not erase longest_word.

Priority: High

Reattempt both the split-based and manual
approaches.

## Q3. Reverse Word Order

### Mistake 1: Missing Separators

Incorrect:

```python
rev = word + rev
```

Input:

"I love Python"

Output:

"PythonloveI"

Cause:
Forgot that split() removes separators.

Fix:
Insert a space between words.

### Mistake 2: Unnecessary Trailing Space

```python
rev = word + " " + rev
```

Produces:

"Python love I "

Suggested correction:

```python
print(rev.strip())
```

Alternative:
Add the separator only when rev is non-empty.

Learning:
When constructing strings with separators,
consider the first and last elements.

Core reversal logic was developed
independently.

Priority: Medium

Reattempt without using strip().

## Q4. Remove Repeated Characters

- Independently solved.
- Correct on first attempt.
- No logical mistakes.

```python
if ch not in new_string:
    new_string += ch
```

Learning:
The result itself can be used to track
previously encountered elements.

Optimisation opportunity:
Use sets for faster membership checking
when permitted.

Priority: Low

## Q5. Anagram Check

### Knowledge Gap: Developing the Approach

Initially did not know how to determine
whether two strings were anagrams.

Learned the sorting-based approach:

1. Normalise both strings.
2. Compare their lengths.
3. Sort both strings.
4. Compare sorted characters.

### Mistake: Missing Execution Path

Initial solution:

```python
if len(s1) != len(s2):
    print("Not Anagrams")
elif sorted(s1) == sorted(s2):
    print("Anagram")
```

Missing scenario:
Strings have equal lengths but different
character frequencies.

Example:

"aab", "abb"

Neither condition executes.

Result:
No output.

Fix:
Add an else block.

```python
else:
    print("Not Anagrams")
```

Learning:
Every possible input scenario should
produce the required result.

Test all execution paths.

### Additional Concept Discussed

Was unsure whether using sorted() is
acceptable during interviews.

Learning:
Built-in functions are generally allowed
unless explicitly restricted or unless
they bypass the algorithm being tested.

Priority: Medium-High

Reattempt sorting-based anagram checking
without looking at the solution.

## Q6. Count Substring Matches

- Required conceptual hints.
- Correct implementation after receiving hints.
- No implementation mistakes.

Successfully implemented:

```python
for i in range(len(s) - len(pattern) + 1):
    if s[i:i + len(pattern)] == pattern:
        count += 1
```

### Knowledge Gap

Initially did not recognise that dynamic
slicing and indexing could solve
overlapping substring matching.

Important concepts learned:

- Valid starting indices.
- Exclusive ending index of range().
- Dynamic substring boundaries.
- Overlapping matches.
- Empty-pattern validation.

Learning:
When comparing a fixed-length portion
of a sequence, think about moving a
window through valid starting positions.

Priority: High

Reattempt independently and derive the
loop boundary without memorising it.

## Q7. Run-Length Encoding

- Required conceptual hints.
- Correct implementation on first attempt
  after receiving hints.
- No implementation mistakes.

Successfully handled:

- Empty input.
- Initialising from the first character.
- Starting traversal from the second character.
- Counting consecutive characters.
- Saving a completed run.
- Resetting state.
- Processing the final run.

### Knowledge Gap

Initially did not independently recognise
the group-processing approach.

Learning:
Run-length encoding uses the same
accumulate-process-reset-final processing
pattern as manual longest-word traversal.

Priority: Very High

Reattempt without looking at the code.

## Q8. Longest Consecutive Run

### Mistake 1: Repeated Condition

Incorrect:

```python
if ch == current_char:
    count += 1
else:
    if ch == current_char:
        count += 1
```

The inner condition can never be True.

The outer else executes only when
ch != current_char.

Learning:
Avoid checking conditions whose results
are already established.

### Mistake 2: Conditional Resetting

Incorrect:

```python
if count > longest_count:
    longest_char = current_char
    longest_count = count
    current_char = ch
    count = 1
```

Cause:
Combined two separate responsibilities
inside the same condition.

Result:
A new run begins only when the previous
run is longer than the best run.

Failing test case:

```python
s = "abbb"
```

Incorrect output:

('a', 1)

Expected output:

('b', 3)

### Mistake 3: Incorrect Indentation

After removing the repeated condition,
the resetting statements remained inside
the nested if block.

Correct structure:

```python
else:
    if count > longest_count:
        longest_char = current_char
        longest_count = count

    current_char = ch
    count = 1
```

Learning:

Updating the best result is conditional.

Starting a new run is mandatory whenever
the character changes.

### What Was Implemented Correctly

- Empty-string handling.
- Initialisation of all four state variables.
- Counting consecutive characters.
- Strict comparison for earliest tie.
- Final comparison outside the loop.
- Tuple output.

Priority: Very High

Reattempt until the responsibilities of
current state and best state are clear.

## Recurring Mistakes

### 1. Redundant Conditions

Checking the same condition or its opposite
inside a block where the outcome is
already known.

Prevention:
Mentally state what must be True or False
before entering each block.

### 2. Incorrect Comparison Properties

Comparing words instead of their lengths.

Prevention:
Identify the required comparison property
before writing the condition.

### 3. Missing Conditional Branches

Failing to account for every possible
input scenario.

Prevention:
List the possible outcomes before coding.

### 4. Incorrect Indentation

Placing mandatory operations inside
conditional blocks.

Prevention:
Ask whether each operation should run
conditionally or unconditionally.

### 5. Difficulty Tracking Multiple States

Struggled to distinguish current state,
previous state and best result.

Prevention:
Write down each variable's responsibility
before implementing the algorithm.

### 6. Difficulty Recognising Familiar Patterns

Needed hints for problems that combined
previously learned techniques.

Prevention:
Before developing a new algorithm, ask:

- Have I solved a similar problem?
- What information needs to be retained?
- What determines the end of a group?
- When should variables be updated?
- When should variables be reset?

## Important Dry-Run Technique

When dry-running code, track:

| Iteration | Current element | State before | Condition | State after |
|---|---|---|---|---|

For nested conditions, test both cases:

- Inner condition is True.
- Inner condition is False.

Check whether all mandatory operations
execute in both cases.

This would have helped identify
the indentation issue in Q8.

## Questions to Reattempt

| Question | Next Revision | +3 Days | +7 Days |
|---|---|---|---|
| Q1 Manual word counting | [ ] | [ ] | [ ] |
| Q2 Longest word using split() | [ ] | [ ] | [ ] |
| Q2 Manual longest word | [ ] | [ ] | [ ] |
| Q3 Reverse words without strip() | [ ] | [ ] | [ ] |
| Q5 Anagram check | [ ] | [ ] | [ ] |
| Q6 Substring matching | [ ] | [ ] | [ ] |
| Q7 Run-length encoding | [ ] | [ ] | [ ] |
| Q8 Longest consecutive run | [ ] | [ ] | [ ] |

## Day 5 Performance

| Question | Performance |
|---|---|
| Q1 Count words | Independent using split() |
| Q1 Manual approach | Required detailed guidance |
| Q2 Longest word | Required hints and corrections |
| Q3 Reverse word order | Independent logic, separator correction |
| Q4 Remove repeated characters | Independent |
| Q5 Anagram check | Required guidance and correction |
| Q6 Substring matching | Required hints |
| Q7 Run-length encoding | Required hints |
| Q8 Longest consecutive run | Required hints and corrections |

### Statistics

- Questions covered: 8/8
- Correct independently on first attempt: 2/8
- Independent core logic with formatting correction: 1/8
- Required conceptual guidance: 5/8

The additional manual approach for Q1
required substantial guidance.

Q3's formatting correction was explained,
but a corrected submission was not provided.

Manual Q1 and Q2 require independent
reattempts to verify understanding.

## Overall Progress

| Day | Correct independently on first attempt |
|---|---|
| Day 1 | 3/8 |
| Day 2 | 3/8 |
| Day 3 | 4/8 |
| Day 4 | 5/8 |
| Day 5 | 2/8 |

Total questions covered: 40/120
Plan completion: 33.33%

Note:
The difficulty of questions varies by day.
First-attempt statistics alone do not
measure overall improvement.

## Main Focus for Improvement

1. Recognising reusable problem-solving patterns.
2. Maintaining multiple state variables.
3. Understanding conditional execution.
4. Separating mandatory and conditional operations.
5. Deriving loop boundaries independently.
6. Testing cases where conditions are False.
7. Transferring previously learned techniques
   to unfamiliar questions.

## Final Observation

Day 5 was significantly more challenging
than Day 4.

The main difficulty was not remembering
Python syntax, but combining familiar concepts
to design algorithms for unfamiliar problems.

Several important problem-solving patterns
were introduced today.

The next objective is to reproduce these
algorithms independently without relying
on previously provided code or hints.

Completion with guidance is the first step.
Independent reattempt is the next step.