# Bug reports for exercise3.py

Line: 3
Problem: average raises a ZeroDivisionError for an empty list, but the docstring states that an empty list has average 0.
Example: average([]) returns ZeroDivisionError, expected 0.
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 13
Problem: percent raises a ZeroDivisionError when total is 0, but the docstring specifies the result should be 0 in that case.
Example: percent(0, 0) returns ZeroDivisionError, expected 0.
Fix: return part / total * 100 if total != 0 else 0
