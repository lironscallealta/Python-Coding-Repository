# Day 4 · Heads or Tails

A terminal game where you guess which side of a coin will land face up. The game shows your guess and animates the flip with text art.

## Run the game

From the repository root, run:

```console
python day4/projects/heads_or_tails/project_flipcoin.py
```

On Windows, you can also use `py -3 day4/projects/heads_or_tails/project_flipcoin.py`. The game uses the Python 3 standard library and the included `artcoin.py` module.

## How to play

1. Enter `heads` or `tails`.
2. A correct guess adds one life. An incorrect guess subtracts one.
3. You start with **0 lives** and can keep playing while your total is **0 or higher**. A loss when you have 0 lives ends the game.
4. At the replay prompt, enter `Y` to start again with 0 lives or `N` to quit.

## What this project practices

- Using `random.randint(0, 1)` to simulate a coin flip.
- Validating input and using a `while` loop to repeat rounds.
- Importing text art from a separate module and pacing the animation with `time.sleep()`.

## Practice files

- [ramdow_module.py](practice/modules/ramdow_module.py) compares `random.random()`, `random.uniform()`, and `random.randint()` and demonstrates two styles of imports.
- [my_module.py](practice/modules/my_module.py) and [my_another_module.py](practice/modules/my_another_module.py) provide values for the import examples.
- [artcoin.py](projects/heads_or_tails/artcoin.py) provides the terminal art for [the game](projects/heads_or_tails/project_flipcoin.py).

[Back to the repository index](../README.md)

## Other projects and examples

- [Who pays](projects/who_pays/excercise1.py).
- [Love calculator](projects/love_calculator/excercise2.py) and [teacher solution](projects/love_calculator/excercise2_teacher_solution.py).
- [Rock, paper, scissors](projects/rock_paper_scissors/final_project.py), with its artwork in the same folder.
- [List basics](practice/lists/lists.py) and [combining lists](practice/lists/list2.py).
- [Main guard example](practice/modules/main_guard_example.py).

For example, run rock, paper, scissors from the repository root:

```console
python day4/projects/rock_paper_scissors/final_project.py
```
