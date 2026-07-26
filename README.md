# PLP Python Week 3 Assignment

## Files

- **name_greeter.py** - Splits a user's full name and greets them using their first name.
- **bug_hunt.py** - Fixes three bugs in a broken Python program and explains each fix using `# BUG:` comments.
- **ticket_checker.py** - Checks whether a user is an adult using a Boolean and displays the correct ticket price.
- **screenshots/** - Contains screenshots showing the programs running successfully.

## Reflection

The bug that took me the longest to find was the age calculation because I had to understand why Python could not combine a string with an integer. The error message **"TypeError: can only concatenate str (not 'int') to str"** helped me realize that I needed to convert the user's age to an integer before adding 1.