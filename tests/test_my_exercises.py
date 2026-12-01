import os
import sqlite3
import subprocess

import pytest

import my_exercises
from my_exercises import *


# bug report 1
def test_r1_triple():
    assert triple(5) == 15


# bug report 2
def test_r2_can_vote_at_18():
    assert can_vote(18) is True
