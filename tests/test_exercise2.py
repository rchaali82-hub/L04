import os
import sqlite3
import subprocess

import pytest

import exercise2
from exercise2 import *


# bug report 1
def test_r1_clamp_correct_range():
    assert clamp(10, 1, 5) == 5


# bug report 2
def test_r2_is_passing_at_five():
    assert is_passing(5) is True


# bug report 3
def test_r3_valid_password_eight_characters(): 
    assert is_valid_password("12345678") is True
