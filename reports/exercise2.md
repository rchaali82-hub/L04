# Bug reports for exercise2.py

Line: 13
Problem: clamp incorrectly limits x to low instead of to high. It computes max(low, min(x, low)), which always results in low or lower, but should clamp to the range [low, high].
Example: clamp(10, 1, 5) returns 1, expected 5.
Fix: return max(low, min(x, high))

Line: 3
Problem: is_passing returns False for grade 5, but the docstring says "True if the grade is 5 or more".
Example: is_passing(5) returns False, expected True.
Fix: return grade >= 5

Line: 8
Problem: is_valid_password requires at least 8 characters and at least one digit. The current code uses len(password) > 8, which means 9 or more, not 8 or more. So it fails for passwords of exactly 8 characters.
Example: is_valid_password("12345678") returns False, expected True.
Fix: return len(password) >= 8 and any(c.isdigit
