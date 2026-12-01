# Bug reports for my_exercises.py

Line: 3
Problem: triple adds 3 instead of multiplying by 3.
Example: triple(5) returns 8, expected 15.
Fix: return n * 3

Line: 8
Problem: can_vote returns False for age 18, but the docstring says "18 or older".
Example: can_vote(18) returns False, expected True.
Fix: return age >= 18
