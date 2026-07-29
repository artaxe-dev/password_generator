# Password Generator

A simple command-line password generator I made in Python.

## What it does

It shows a menu with two options:

1. **Create a password** — asks how long I want the password to be, then
   generates a random one made of letters, numbers, and symbols.
2. **Exit** — quits the program.

## How it works

- All possible characters (letters, numbers, symbols) are combined into
  one pool called `ALL_CHARS`.
- `random.choices()` picks random characters from that pool to build the
  password (characters can repeat, so there's no limit on length).
- If I type something invalid (not a number, or a number ≤ 0), it just
  asks me again instead of crashing.

## How to run it

```bash
python password_generator.py
```

## Example

```
Choose an option:
    1)Create a password
    2)Exit
 => : 1
Enter the Length of Password : 12
Your Password : xT9!kLp2@qRz
```

## Possible improvements (for later)

- Let me choose which character types to include (letters/numbers/symbols)
- Save generated passwords to a file
- Add a password strength checker