"""
This section contains the python village solved problems from:
https://rosalind.info/problems/list-view/?location=python-village
To have context of the comments, see the functions from the utils package
"""

from utils.functions import *
from assets.variables import *

# INI 1: Installing Python
# This problem displays the zen of python by importing this

print("\nINI 1: Why Python?\n")

# INI 2: Variables and Some Arithmetic
# x ** y is used to raise x to a power of y. Also, you can use fractional powers to give the square root of a number.

print("\nINI 2: Variables and Some Arithmetic\n")
print(add_squares(3, 5))

# INI 3: Strings and lists
# The problem asks to split a string into two parts.
# The important thing to note is that the second slice operator isn't inclusive, and we need to add 1 to it to include the last char.

print("\nINI 3: Strings and lists\n")
split_str(text_1, 22, 27, 97, 102)

# INI 4: Conditions and loops
# The important thing to note is that when we use range function, the second parameter isn't inclusive, and we need to add 1 to it to include the last number.
add_odds(100, 200)

# INI 5: Reading and writing
# The problem could be solved with a for loop and the % operator to check if the number is odd or even.
# However, it could be solved without loops or checks by using the step operator with the readlines function.
# In this case, we use [1::2]
# 1 starts at the second line, 0 is the first one
# :: void second position means go to the end line,
# and 2 is the step jump, so starting at 1 we jump to every even line until the end.
print("\nINI 4: Reading and writing\n")
get_even_lines('assets/text_1.txt')

# INI 6: Intro to Python dictionary
# The problem asks to count the number of occurrences of each word in a string.
# We can solve this with a for loop or using the collections.Counter function to enjoy all the benefits of Python dictionaries.
# Furthermore, we can use the .items() method to get a list of tuples with the word and its count directly from the Counter object and print it.
print("\nINI 6: Intro to Python dictionary\n")
count_words_occurrence(text_2)

# And that's all folks!
# Thank you for reading!