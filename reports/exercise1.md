# Bug reports for exercise1.py

Line: 3
Problem: is_even returns False for even numbers like 4 because it checks n % 2 == 1, which is true only for odd numbers.
Example: is_even(4) returns False, expected True.
Fix: return n % 2 == 0

Check rectangle_area: rectangle_area(5, 3) -> the code gives 8, the docstring wants the area of a rectangle.

Line: 8
Problem: rectangle_area returns width + height instead of width * height, which is incorrect for area.
Example: rectangle_area(5, 3) returns 8, expected 15.
Fix: return width * height

Check double: double(5) -> the code gives 7, the docstring wants twice the number.

Line: 13
Problem: double adds 2 instead of multiplying by 2.
Example: double(5) returns 7, expected 10.
Fix: return n * 2
