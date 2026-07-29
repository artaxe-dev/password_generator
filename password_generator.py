"""
This is a simple password generator I made.

It shows a menu with two options:
    1) Create a password - asks me how long I want it, then gives me
       a random password made of letters, numbers and symbols.
    2) Exit - just quits the program.

I combined letters, symbols and numbers into one big pool (ALL_CHARS)
and the password is just random characters picked from that pool.
"""

import random
import string

LETTERS = string.ascii_letters
SYMBOLS = '!@#$%^&*)(_-+=`~|][}{:;/?.><,'
NUMBERS = '0123456789'

ALL_CHARS = LETTERS + SYMBOLS +NUMBERS

def get_pass_len(prompt):
    """
        I ask the user for the password length here and make sure it's valid.
    
        It keeps asking until I get a positive number.
        (If the input isn't a number at all, it raises a ValueError,
        which I catch outside this function.)
    
        Args:
            prompt (str): The message I show to the user.
    
        Returns:
            int: A valid, positive password length.
        """
    while True:
        get_len = int(input(prompt))
        if get_len > 0:
            return get_len
        print('Please enter a positive number!')
def generate_pass(inp_len):
    """
        This is where I actually build the password.
    
        I used random.choices instead of random.sample so the length
        isn't limited and characters can repeat.
    
        Args:
            inp_len (int): How long I want the password to be.
    
        Returns:
            str: The random password I generated.
        """
    res = ''.join(random.choices(ALL_CHARS, k = inp_len))
    return res

# This is my main loop - it shows the menu and handles whatever I choose.
while True:
    choise = input('Choose an option:\n\t1)Create a password\n\t2)Exit\n => : ')
    if choise == '1':
        try:
            pass_len = get_pass_len('Enter the Length of Password : ')
        except ValueError:
            print("Please enter a valid number")
            continue
        print(f'Your Password : {generate_pass(pass_len)}')
    elif choise == '2':
        print('Good Bye')
        break
    else:
        print('incorect value')
