import os
import sqlite3
import subprocess

import pytest

import exercise1
from exercise1 import *


# bug report 1
def test_r1_is_even_for_even_number():
    assert is_even(4) is True

def test_r1_rectangle_area_correct():
    assert rectangle_area(5, 3) == 15


# bug report 2
def test_r2_rectangle_area():
    assert rectangle_area(5, 3) == 15


# bug report 3
def test_r3_double():
    assert double(5) == 10
