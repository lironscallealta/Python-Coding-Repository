# Day 5 · Loops and Password Generator

## Recommended order

1. [Student scores](practice/student_scores.py): compare `sum()` and `max()` with your manual loops.
2. [Gauss and FizzBuzz](exercises/gauss_challenge_and_fizz_buzz.py): practice `range()`, accumulators, and conditions.
3. [Password generator](projects/password_generator/password_generator.py): combine lists, loops, and random selection.

## Folders

- `practice/`: score calculations and examples of for loops.
- `exercises/`: the Gauss and FizzBuzz challenges.
- `projects/password_generator/`: the password generator project.

These are standalone scripts. You do not need to install packages or create `__init__.py` files.

## Run from the repository root

```console
py -3 day5/practice/student_scores.py
py -3 day5/exercises/gauss_challenge_and_fizz_buzz.py
py -3 day5/projects/password_generator/password_generator.py
```

You can also use `python` instead of `py -3`.

## Reading the generator

The comments number its eight stages: tools, modulo experiment, inputs, easy version, manual shuffle, string conversion, hard version, and final shuffle.

The first prompt, `number:`, belongs to your `%` experiment; it does not set the password length. The program then asks for letters, symbols, and numbers. To walk through it, enter `27`, `4`, `2`, and `3`, respectively. You will see the remainder `7`, the easy password `abcd!#012`, and then the shuffled results and hard version.

## Notes on the current code

The organization preserves your operations, variables, and inputs. The comments explain these details of your implementation:

- The index-based maximum skips the last score because it uses `range(len(student_scores) - 1)`. With the current list, both methods find 199.
- The easy version takes consecutive characters from the lists. Requesting more characters than are available raises an index error.
- The manual shuffle requires distinct characters and a nonempty list.
- The hard version rejects characters from the easy version, but can repeat characters already added to `hard_password`. If the easy version uses an entire category, that category's loop never ends.
- The hard version's final output is a shuffled list.

[Back to the index](../README.md)
