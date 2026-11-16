# Day 4 · Heads or Tails

A terminal game where you guess which side of a coin will land face up. The game shows your guess and animates the flip with text art.

## Run the game

From the repository root, run:

```console
python day4/project_flipcoin.py
```

On Windows, you can also use `py -3 day4/project_flipcoin.py`. The game uses the Python 3 standard library and the included `artcoin.py` module.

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

- [ramdow_module.py](ramdow_module.py) compares `random.random()`, `random.uniform()`, and `random.randint()` and demonstrates two styles of imports.
- [my_module.py](my_module.py) and [my_another_module.py](my_another_module.py) provide values for the import examples.
- [artcoin.py](artcoin.py) provides the terminal art for [the game](project_flipcoin.py).

[Back to the repository index](../README.md)
